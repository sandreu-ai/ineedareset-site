# RESET first bounded website batch — 2026-11-27

## Baseline and live evidence

- Fetched origin/main: `5854a9798c1e529de432ec6d817a6eb4081f106a` (one analytics commit ahead of the original worktree). Isolated branch `seo/reset-first-batch`; original worktree and untracked job photos untouched.
- Live GET `/`, `/robots.txt`, `/sitemap.xml`, `/garage-reset-pricing`, `/garage-cleanout-vs-garage-reset`, `/gallery`: HTTP 200. `/garage-reset-pricing.html`: HTTP 308 to `/garage-reset-pricing`.
- Those six live documents match the fetched source after newline normalization. Pricing canonical/OG/schema and sitemap still used `.html`, contradicting `cleanUrls: true`. The homepage contained “AI search” and “Why answer engines can trust RESET”; comparison repeated the hero answer; gallery linked both “Manage gallery” and “Admin”. Robots disallowed only the `.html` admin route.
- Host DNS failed. A TLS-verified Cloudflare DNS-over-HTTPS lookup returned `76.76.21.21`; curl `--resolve` preserved hostname/SNI/certificate verification. No TLS bypass.
- Raw response bodies/headers and local screenshots: `C:/Users/TORO/AppData/Local/hermes/cache/scratch/reset-precheck/` (not deployed or committed).

## Changes

- Align all public HTML canonical, OG, JSON-LD URLs and internal links, sitemap URLs, and existing llms.txt references with extensionless public routes. Keep actual HTML filenames and Vercel cleanUrls configuration unchanged. Remove llms.txt from the search sitemap, not from the site.
- Replace internal search/AI/entity-strategy copy with homeowner questions and next steps. Keep the truthful AI-assisted mockup description, since it is an existing plan deliverable, not SEO strategy copy.
- Replace the duplicated comparison introduction with cleanout vs reset vs storage decision guidance. Preserve the storage-unit scope limitation.
- Explain quote requests versus optional $99 virtual / $199 in-person plans on pricing, using existing live terms. Preserve full plan credit for a booked Reset project within 30 days. Do NOT label quotes “free”: the inspected live copy establishes optional plans but does not explicitly promise a free quote.
- Remove both public gallery-admin links. Disallow `/admin` as well as legacy `/admin.html`; do not change authentication or APIs.
- Update existing test route expectations and add dependency-free `scripts/check-seo.py`.

## Verification

- `npm run check`: passed. No build script exists; this is a static site.
- `python scripts/check-seo.py`: 26 canonical public pages, 26 unique sitemap URLs, 24 parsed JSON-LD blocks, 11 marked-up FAQ answers matched to visible text, 694 internal links/assets including fragments. Config JSON and sitemap XML parse. Canonical/OG/schema links, analytics presence, no public admin links, and removed strategy wording checked.
- `git diff --check`: passed.
- Protected paths unchanged from baseline: styles.css, vercel.json, admin.html, assets/, api/, lib/, package.json, package-lock.json. Homepage iframe, non-JSON-LD scripts, and entire paid-plan section compared exactly: unchanged. No quote submissions.
- Headless Chrome via temporary Playwright dependency: homepage, pricing, comparison and gallery at 1440×1000 and 390×844, eight HTTP 200 renders, no document horizontal overflow or broken images; quote CTAs retain original destinations. Captures inspected. Existing wide desktop hero spacing, horizontally scrolling mobile navigation, and mobile sticky quote CTA are preserved.
- Local QA used an extensionless static handler, not Vercel deployment emulation. Third-party requests were blocked to avoid analytics/intake effects; gallery used its existing static fallback. Third-party widget behavior and live gallery API are not re-certified by this local test. Browser tool failed due to unsupported default real-profile browser; independent headless Chrome worked.

## Owner-dependent facts / next approval

- Confirm explicit free-quote wording before publishing a “free” promise.
- Confirm any changed plan prices, credit eligibility/timing, removal/disposal scope, or storage-unit scope before changing existing terms.
- Real case studies require owner-confirmed job location, scope, dates, permission and outcomes. No new reviews, jobs, photos, guarantees or results added.
- Review existing page/service claims and dates separately; this batch is not a fresh verification of every existing claim.
- GBP remains paused. No push, deployment, remote edit, form submission, or backend change. Publishing and post-deploy redirect/widget checks require separate approval.
