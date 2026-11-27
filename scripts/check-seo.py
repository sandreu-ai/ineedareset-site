"""Dependency-free checks for the static site's clean public URL contract."""
import json
import re
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://ineedareset.co'

class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.ids, self.canonical, self.og, self.schema = [], set(), [], [], []
        self.json_buffer = None
        self.feed(text)
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'id' in a: self.ids.add(a['id'])
        if tag in ('a', 'img', 'script', 'link'):
            url = a.get('href') or a.get('src')
            if url: self.links.append(url)
        if tag == 'link' and a.get('rel') == 'canonical': self.canonical.append(a['href'])
        if tag == 'meta' and a.get('property') == 'og:url': self.og.append(a['content'])
        if tag == 'script' and a.get('type') == 'application/ld+json': self.json_buffer = ''
    def handle_data(self, text):
        if self.json_buffer is not None: self.json_buffer += text
    def handle_endtag(self, tag):
        if tag == 'script' and self.json_buffer is not None:
            self.schema.append(json.loads(self.json_buffer))
            self.json_buffer = None

def route(p): return '/' if p.name == 'index.html' else '/' + p.stem

def normalized(text):
    return ' '.join(unescape(re.sub(r'<[^>]*>', '', text)).split())

pages = {route(p): (p, Page(p.read_text(encoding='utf-8'))) for p in ROOT.glob('*.html')}
public = {url: value for url, value in pages.items() if url != '/admin'}
config = json.loads((ROOT / 'vercel.json').read_text())
assert config['cleanUrls'] is True and config['trailingSlash'] is False
sitemap = ET.parse(ROOT / 'sitemap.xml')
locs = [e.text for e in sitemap.findall('.//{*}loc')]
assert len(locs) == len(set(locs))
assert set(locs) == {ORIGIN + url for url in public}, 'Sitemap must match canonical public HTML pages'
link_count = schema_count = faq_count = 0
for url, (path, page) in public.items():
    text = path.read_text(encoding='utf-8')
    assert page.canonical == [ORIGIN + url], (path.name, page.canonical)
    assert not page.og or page.og == [ORIGIN + url], (path.name, page.og)
    assert text.count('src="/_vercel/insights/script.js"') == 1
    visible = re.sub(r'<script\b[^>]*>.*?</script>', '', text, flags=re.S)
    assert not re.search(r'AI search|answer engines|AI assistants|search/AI|search engines|local entity', visible, re.I), path.name
    assert 'Manage gallery' not in visible
    for link in page.links:
        target = urlsplit(urljoin(ORIGIN + url, link))
        if target.netloc != 'ineedareset.co' or target.scheme not in ('http', 'https'): continue
        if target.path.startswith(('/api/', '/_vercel/')): continue
        assert not target.path.endswith('.html'), (path.name, link)
        assert target.path != '/admin', (path.name, link)
        if target.path in pages:
            if target.fragment: assert target.fragment in pages[target.path][1].ids, (path.name, link)
        else:
            assert (ROOT / target.path.lstrip('/')).is_file(), (path.name, link)
        link_count += 1
    def inspect(value):
        global faq_count
        if isinstance(value, dict):
            if value.get('@type') == 'Question':
                assert normalized(value['name']) in normalized(visible), (path.name, value['name'])
                assert normalized(value['acceptedAnswer']['text']) in normalized(visible), (path.name, value['name'], 'answer differs')
                faq_count += 1
            for v in value.values(): inspect(v)
        elif isinstance(value, list):
            for v in value: inspect(v)
        elif isinstance(value, str) and value.startswith(ORIGIN):
            assert '.html' not in value, (path.name, value)
    for schema in page.schema:
        inspect(schema)
        schema_count += 1
robots = (ROOT / 'robots.txt').read_text()
assert 'Disallow: /admin\n' in robots and 'Disallow: /admin.html' in robots
assert 'Sitemap: ' + ORIGIN + '/sitemap.xml' in robots
comparison = (ROOT / 'garage-cleanout-vs-garage-reset.html').read_text()
assert comparison.count('A garage cleanout usually focuses on removing unwanted items.') == 1
assert all(s in comparison for s in ('Choose a cleanout', 'Choose a garage reset', 'Review storage first'))
print(f'SEO checks passed: {len(public)} canonical pages, {len(locs)} sitemap URLs, {schema_count} JSON-LD blocks, {faq_count} visible FAQ answers, {link_count} local links/assets.')
