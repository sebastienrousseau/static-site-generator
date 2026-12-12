Implementation Plan · ssg

# static-site-generator - Plan

Compile-time security and accessibility are ssg's own ground, but raw output still needs site-side repairs and the pipeline is unmeasured since v0.0.58: measure first, fix the cheap hot spots, then make raw output pass the external audit tools.

This plan carries over plan 8 of 2026-12-07, which audited `sebastienrousseau/static-site-generator` at `d80b173` (release v0.0.77) with its satellite crates, the theme gallery and the ssg website, and then folded in output defects found building bankingonquantum.com, sebastienrousseau.com, draftlib.com, pain001.com and oxmllib.com. Its twelve categories averaged 6.75; mapped onto the five engineering categories they average 6.4 and the repository standard 7.1, carried over and not re-scored. The gap to 10 is measured performance (the published figures date from v0.0.58), output that passes Search Console, Bing, Ahrefs, WAVE and Lighthouse without post-processing, and family releases that keep up with merged work.

**Status** Draft · **As of** 2026-12-12 · **Baseline** v0.0.77 at `d80b173` · **Owner** Sebastien Rousseau · **Next review** 2027-01-08 · **Plan version** 10

**6.4** engineering average, mapped from the 12-category 6.75 of 2026-12-02; not re-scored

**74** findings, F1 to F74; F46 to F74 from building real sites on ssg 0.0.77

**42,892** crates.io downloads of ssg, 2026-11-29

## Engineering Scorecard, Today Against 10

Architecture and Features

6

Performance and Resources

4

Security and Supply Chain

7

Verification and Reliability

8

Product, DX and Observability

7

Average

6.4

Solid: score today. *Hatched*: the gap this plan closes. Carried over from the plan of 2026-12-07, mapped onto these categories; not re-scored. Scored by Claude on 2026-11-29 (C9 lowered on 2026-12-02); not re-scored by the maintainer.

1. Status 2. Decisions 3. Snapshot 4. Commercial Lens 5. Scored Audit 6. Findings 7. The Plan 8. Risks 9. Not to Build 10. Definition of Done 11. Method 12. Family 13. Sources 14. History

## 1. Status

### Status on 2026-12-12

kyberlib.com (kyberlib.github.io, ssg 0.0.77) turned up F74 while its layouts were brought into the Enclave theme. axe-core still reports one problem on its For banks, Security and Benchmarks pages: every Markdown table is wrapped in a scrollable region with the same label, "Table, scrollable horizontally", so a page with two or more tables has several landmarks that cannot be told apart. The label is written by ssg's HTML fix-up pass, not by the theme or the site, so the fix belongs in ssg. The site carries no workaround. Plan 10 added finding F74 and assigned it to P1.14 (WP-N14).

### Status on 2026-12-07

oxmllib.com (oxmllib.github.io, ssg 0.0.77) reproduced F12 and F56 and turned up a new defect, F73. The site moved its logo and favicon to cloudcdn.pro, and ssg gave it no way to stop serving its own copies.

- **F56 holds where the site opts in.** oxmllib.com sets `ai_plugin = true` and `[agents.mcp] enabled = true`. `ai-plugin.json` names `/openapi.yaml`, `/legal` and `support@oxmllib.com`; none exists, and the domain has a null MX, so it takes no mail. `mcp.json` advertises an HTTP MCP endpoint at `/.well-known/mcp` that does not exist, lists no tools, and gives ssg's version (0.0.77) as the server's. WP-N12's "only when configured" would not have helped, so its URL check is the part that matters.
- **F12 hid F56.** `upload-pages-artifact` skips dot-paths by default, so neither manifest had ever been deployed. Turning on hidden files to publish `.well-known` would also have published `.meta/`, `.ssg/`, `.ssg-cache/` and `.ssg-plugin-cache.json`.
- **F73:** `logo_url` is hard-coded to `<base_url>/favicon.ico`, and `_layouts/favicon.ico` is always copied into the output.

The site switched both generators off and deletes the copied favicon in its Makefile (oxmllib.github.io PR #8, `f82d008`): two new rows in the workaround table. Plan 8 added finding F73, F73's fixes in P0.4 (WP-N12) and the oxmllib.com rows in the workaround table.

The last full measurement of the family dates from 2026-11-29: ssg ships fixes on a steady cadence (11 releases from v0.0.67 on 2026-10-08 to v0.0.77 on 2026-11-26) and every defect the October audits found in shipped output is closed, but none of the October target architecture has started: there is still no `Page` record, no single pass, no nightly site-corpus job, and the published performance figures were last measured at v0.0.58. The theme gallery grew from 3 to 26 themes behind real gates, but its tags stop at v0.0.4 while its CHANGELOG reaches 0.0.9. Five satellites have merged release branches that were never released.

| Measure | Value | How It Was Measured |
| --- | --- | --- |
| ssg release | v0.0.77 (2026-11-26) | `gh release list -R sebastienrousseau/static-site-generator -L 3`, 2026-11-29 |
| crates.io ssg | 0.0.77, 42,892 downloads | crates.io API `/api/v1/crates/ssg`, 2026-11-29 |
| Category average | 6.8 / 10 (12 categories); 6.75 after C9 fell on 2026-12-02 | section 5, scored 2026-11-29 |
| OpenSSF Scorecard (ssg) | 8.3 | api.securityscorecards.dev, run dated 2026-11-25 |
| Scorecard checks under 10 (ssg) | Code-Review 0, Contributors 0, Branch-Protection 4, CII-Best-Practices 5, Vulnerabilities 8, Pinned-Dependencies 9 | same call, 2026-11-29 |
| Open alerts (ssg) | 0 Dependabot, 0 code scanning, 0 secret scanning | `gh api repos/.../{dependabot,code-scanning,secret-scanning}/alerts?state=open`, 2026-11-29 |
| Open Dependabot PRs (ssg) | 3 (#840, #849, #850) | `gh pr list --state open`, 2026-11-29 |
| cargo-vet exemptions | 309 (380 on 2026-10-06) | `grep -c '^\[\[exemptions' supply-chain/config.toml` at `d80b173` |
| osv-scanner ignores | 3 (RUSTSEC-2024-0436 paste, RUSTSEC-2025-0119 number_prefix, RUSTSEC-2025-0141 bincode) | `osv-scanner.toml` at `d80b173` |
| Default branch CI (ssg) | Green: CI, CodeQL, Determinism, Scorecard, Document, WASM on the 2026-11-25 push; nightly Benchmarks red on 2026-11-28, green 2026-11-27 and 2026-11-29 | `gh run list -b main`, 2026-11-29 |
| Site-corpus build time | 66.4 s, 1.37 GB peak on 3,704 pages (ssg 0.0.66) | audit L63yxRm, measured 2026-10-06, one run, one machine; not re-measured |
| Themes in the gallery | 26 | `ls themes` in ssg-themes.github.io at `f71097b`, 2026-11-29 |

| Item | State | Evidence | What Is Left |
| --- | --- | --- | --- |
| Phase 0 of the October audit (stabilise, baseline) | Done | PR #794 merged 2026-10-09 as v0.0.67: benchmark publishing, `Scheduled` dead-code fix, comment-aware JSON-LD audit, SRI only on `link` and `script`, JS literals kept | Nothing |
| #789 JS minifier collapses whitespace in literals | Done | Closed 2026-10-23; CHANGELOG 0.0.67 | Nothing |
| #790 pages link `/highlight.css` but only the hashed file exists | Done | Closed 2026-10-23; CHANGELOG 0.0.69 moved the link out of `transform_html` | The phase-order cause remains: P1.6 (WP-G1.2) |
| #798, #799, #822, #823 (SRI text replace, minifier, highlight colours, untagged `<pre>`) | Done | Closed 2026-10-23 and 2026-11-07; CHANGELOG 0.0.73 | Nothing |
| `ssg-a11y` drops rules inside `@layer`; `minify_css` breaks `calc` after a whitespace run | Done | CHANGELOG 0.0.73 (both found from the site's design system v2) | Nothing |
| Theme generator defects G-1 to G-4 (sidecar dir, raw content, schema file staged as a page, `_csp/` prefix on sub-paths) | Done | Remediation report HHixByh, 2026-08-11, ssg 0.0.49 with 5 regression tests | Nothing |
| Theme blockers B-01 to B-07 (mobile nav, search, Atlas identity, CDN Bootstrap, SRI stripping, dead data files) | Done | Remediation report HHixByh, 2026-08-11 | Nothing |
| P2.24 (WP-T6) Gallery site tier (`tier = "site"` budgets) | Done | `themes/sebastienrousseau/theme.toml:26`, `scripts/lighthouse_tiers.py`; #27 merged 2026-11-01 | Nothing |
| Gallery 404 page | Done | `scripts/publish_404.py` publishes `404.html`, sets `noindex`, strips it from feeds | The generator should do this itself: P1.9 (WP-N4) |
| Polling dev watcher replaced with file events | Done | `src/server/event_watch.rs` uses `notify` | Nothing |
| P1.19 (WP-G1.1) Single-pass `Page` pipeline | Open | No `Page` type or `transform_page` in `src/` or `crates/` at `d80b173` | Whole item; blocked on D1 |
| Satellite releases | Partial | Five repositories merged `feat/v*` branches after their last release | P0.12 (WP-F1) |
| Themes releases | Partial | Tags stop at v0.0.4 (2026-09-27); CHANGELOG 0.0.9 Unreleased | P0.18 (WP-T2) |

**Next:** ssg 0.0.78 (phase P0). First task: P0.5 (WP-G2.2), the `--timings` stage report, so every later performance item starts from a number taken on the current release.

### Earlier Status

- 2026-12-05 (plan 7): moving pain001.com's layouts into the theme gallery on ssg 0.0.77 turned up a defect in the Quality Gate's SRI check. One comment in `base.html`, "PRISM's shared shell", produced 260 false "SRI mismatch" issues and a gate of 9/10; the site reworded the comment to get back to 10/10. The cause is `AuditPlugin::opening_tags` in `src/plugins/audit.rs`: it treats `<!--` as a tag and tracks quotes, so an apostrophe in a comment runs on to the next `'` on the page, and `tag_attr` then pairs one element's `integrity` with another's `src`. Two tests reproduce it on `main` at `56081ea8`, after the 0.0.78 merge (#854): correct hashes are reported as a mismatch, and a wrong hash after the comment is not reported. The HTML minifier is not affected, because it skips comments before it scans a tag. Plan 7 added finding F72, WP-N25 (comments and raw text skipped by the SRI check) in ssg 0.0.78, and an issue written for the owner to file at `/tmp/static-site-generator/sri-comment-issue.md`, not yet filed.
- 2026-12-05 (plan 6): draftlib.com moved from GitHub Pages to Cloudflare Workers, built with ssg 0.0.77. Workers apply ssg's `_headers`, and Pages ignored it. Every page now answers with two `Content-Security-Policy` headers, one from the `/*` rule and one from the page's own rule. Nothing breaks today, because no page runs an inline script, but the per-page rule's hashes have no effect, since the `/*` policy carries none and browsers enforce both. Plan 6 added finding F71 and WP-N24 (one CSP header per path) in ssg 0.0.78 beside WP-N10, which changes the same file.
- 2026-12-02 (plan 5): Ahrefs Site Audit re-crawled bankingonquantum.com after v0.0.3 went live: health rose from 19% to 97%. Of the 13 issues left, the ones in ssg's output are structured data and dates: 5 long-form pages without Article schema or machine-readable dates; the FAQ page without FAQPage schema; 22 pages whose modified date never moves when their content changes; the homepage without an `x-default` alternate, because its layout hard-codes the `en` one the post-build fix looks for; 2 pages with a single incoming internal link. The site fixes them in post-build (PR #25, v0.0.4), which grows the workaround table by three rows. Plan 5 added F69 (JSON-LD and dates) and F70 (no internal-link check), WP-N22 (structured data from front matter) and WP-N23 (internal-link graph check), both in ssg 0.0.79, and a structured-data row in the external audit bar.
- 2026-12-02 (plan 4): articles are syndicated to Medium (news.bankingonquantum.com), and the Medium copies carry ssg's metadata into Google and Bing. The SEO fields of 14 copies were corrected by hand: 8 descriptions were outside 110 to 160 characters (54 to 330), most scraped from the body with the TL;DR run into the title, and 2 titles went over 60 characters once Medium appended " | Banking On Quantum". A remaining defect: 8 of the 14 copies name an `/index.html` URL on sebastienrousseau.com as their canonical. Plan 4 turned those fixes into rules ssg enforces: F67 and F68; WP-N9 counts the site suffix in the title budget and takes `seo_title` and `seo_description` from front matter; a new WP-N21 writes the metadata a syndicated copy needs and checks it; a row for syndicated copies in the external audit bar.
- 2026-12-02 (plan 3): the owner set the bar for output: a site published as raw ssg output must score 10/10 on Google Search Console, Bing Webmaster Tools, Ahrefs Site Audit, WAVE, Lighthouse and PageSpeed Insights, with no post-processing. Two sources were added. sebastienrousseau.com's Python, inventoried function by function at `6defb0ee4`: 37,033 lines run on the build path, 20,540 of them (55 %) exist because ssg's output is missing a feature or is wrong, 12,174 are site-specific editorial generators and 2,373 are site data; this replaced F44's earlier claim of about 41,000 lines. The live reports for bankingonquantum.com: Ahrefs' crawl of 30 November, which predates the 2 December fixes, scored the site's health at 19 % across eleven issue types; Bing lists nine issue types, two of them on the main site. Plan 3 added findings F57 to F66, the external audit bar, a second workaround table mapping every generator-gap stage to its package, and eight packages, WP-N13 to WP-N20 (WP-N17 deferred because it lifts none of the six tools; WP-N18 waits on D14). The additions cost about 32 engineer-days (Inferred, not a measurement). Not measured: PageSpeed Insights (the API's daily quota was exhausted on 2026-12-02) and raw ssg 0.0.77 on the sebastienrousseau.com corpus, so some of that site's passes may already be no-ops; each item's test-first step confirms the defect before work starts.
- 2026-12-02 (plan 2): moving bankingonquantum.com to Cloudflare and making it clean in Google Search Console, Bing and Ahrefs meant building it with ssg 0.0.77 and checking every output file. The output fails the website standard (standards `WEBSITE-STANDARD.md`, PR #25) in eleven places that the site now repairs in `scripts/post-build.py` plus a Worker script: findings F46 to F56. Search Console showed the effect: three soft 404s for the 404 page, a feed with an unescaped `&`, and old `index.html` URLs indexed as alternates. Every repair is a workaround for a generator defect, and every site built with ssg needs the same ones. Plan 2 added the findings, mapped each workaround to the item that retires it, added WP-N7 to WP-N12, and corrected WP-N4 and WP-G1.8, whose earlier designs would have recreated the soft 404 and the meta-refresh stubs. C9 dropped from 7 to 6. WP-N10 (no `_headers` by default) joined ssg 0.0.78, because it is a half-day change that stops ssg from breaking any site that publishes its output as is.
- 2026-11-29 (plan 1): the family status above; next was ssg 0.0.78, which measures before it optimises (WP-G2.2), fixes the cheap hot spots, clears the family hygiene and brings the README claims in line with what is measured.
- 2026-10-08: Phase 0 on PR #794 green with 42 checks; ssg about 6.5 against the site's 7 on the eight-category scale (Path to 10/10, RX5PetmQ).
- 2026-10-06: ssg 0.0.66 measured on the site corpus at 66.4 s and 1.37 GB; Scorecard 8.3; 380 vet exemptions (Next-Generation Audit, L63yxRm).
- 2026-09-17: the gallery scorecard rated 22 of 22 themes at 10 in every gate (SSG Theme Scorecard, 5xsTEAY).
- 2026-08-11: three themes remediated from a 3.5 to a 9.2 mean; 2026 feature parity left at 6 (Remediation Report HHixByh, Technical Audit VRrNBZB).

## 2. Decisions

### Open

| ID | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| D1 | Build the single-pass `Page` pipeline (about 12 days for the record, about 95 for the whole ssg track) or keep the plugin pipeline and fix hot spots only? | A: full G1.1 behind `--pipeline=v2`; B: hot spots only (G2.3, G2.4, G2.6, G1.3); C: B first, then decide A on measured numbers | C: the hot spots are 5 days, G2.2 shows how much of the 60 s they remove, and the long pole is only worth starting if they leave the site build above 25 s | P1.19 (WP-G1.1), P1.20 (WP-G2.5), P1.21 (WP-G2.7), P1.22 (WP-G2.9); G4.2 and G4.3 (folded into P1.19) |
| D2 | Vendor staticdatagen, staticweaver and html-generator into `crates/ssg-compile`, or keep them as published crates? | A: vendor (one release train, shims become fixes); B: keep separate and fix upstream; C: decide after D1 | C, leaning B: each satellite has 20,000 to 30,000 crates.io downloads of its own (2026-11-29), so vendoring orphans users; the 2,036-line `content_stager.rs` is the cost of B | P1.25 (WP-G1.4) |
| D3 | Issues #559 (benchmark rebaseline) and #567 (populate DepGraph) were closed NOT_PLANNED on 2026-10-23, but the README still claims incremental rebuilds and 10K pages in 12 s at 512 MB | A: reopen both and measure; B: remove the claims; C: B now, A as WP-G2.8 and WP-G4.1 land | C: a claim nothing measures is the defect the theme audit was written about | P0.6 (WP-N1), P1.24 (WP-G2.8) |
| D4 | Ship a CMS editing path (Keystatic or Decap) for themes? | A: one reference integration in one theme; B: documented recipe only; C: not now | A if D8 picks a paid theme tier, else B: it is the clearest paid-versus-free line in the 2026 theme market (Cosmic, Lexington at $79 to $99) | P2.21 (WP-T3) |
| D5 | Recruit a second maintainer for ssg? | A: named co-maintainer who cuts one release a quarter; B: stay single | A: it is the only route to Scorecard Code-Review and Contributors above 0 and to OpenSSF Best Practices Silver | P2.25 (WP-G8.1) |
| D6 | How to repair the themes release history? | A: tag v0.0.5 to v0.0.9 retroactively at their merge commits; B: cut v0.0.9 now and record 0.0.5 to 0.0.8 as unreleased in the CHANGELOG | B: retroactive tags would claim releases nobody could download at the time | P0.18 (WP-T2) |
| D7 | Pin the Rust toolchain in `rust-toolchain.toml` (today `channel = "stable"`)? | A: exact pin bumped by PR; B: keep floating | A: floating stable is what made the October `Scheduled` failure hard to attribute, and reproducible binaries need it | P0.11 (WP-G6.2), P1.30 (WP-G6.1) |
| D8 | What is the commercial model for ssg and the themes, if any? | A: none (pure open source, adoption only); B: paid site themes and support; C: managed compliance-grade publishing for regulated institutions (the ROADMAP thesis) | Owner's call; no source defines it (section 4). Until it is set, the plan funds only work that is right under A | P2.21 (WP-T3), P2.26 (WP-G8.2) |
| D14 | Should ssg render pages from `_data` collections (WP-N18), retiring most of the site's 12,174 lines of editorial generators? | A: build it after the P2 feature work lands; B: keep the generators in the site | B until that work lands, then A only if the site's regressions still trace to the fork-and-patch path: no audit tool depends on it | P2.11 (WP-N18) |
| D15 | How is WAVE measured? | A: WAVE API (paid credits) on every page per release; B: axe-core and pa11y in CI, with WAVE run by hand on one page per layout per release | B: axe-core and pa11y cover WAVE's automated rules in CI at no cost; the manual run catches what they miss | P1.16 (WP-N20) |

### Made

| ID | Decision | Date | Effect on the Plan |
| --- | --- | --- | --- |
| D9 | Close as NOT_PLANNED: WASI plugin runtime (#574), io_uring IoPool (#569), PQC dual-signing (#579), eBPF probes (#582), edge ISR worker (#581), `no_std` core (#577) | 2026-10-23 | P2.28 (WP-G3.9) and P2.29 (WP-G6.6) Dropped; the plugin sandbox stays a design-only ADR (P2.12 (WP-G3.8)) |
| D10 | Gallery has a site tier: a live site's theme declares its own origins and budgets in `theme.toml`; archetypes cannot | 2026-11-01 | P2.24 (WP-T6) Done (#27) |
| D11 | MSRV 1.89.0 as the family floor (ADR-0010) | 2026-10-15 | MSRV leg stays in CI; P0.11 (WP-G6.2) pins the build toolchain above it |
| D12 | Versioning stays on 0.0.x until 0.0.999 (ADR-0009) | before 2026-10-06 | The release map uses 0.0.x increments |
| D13 | Keep the StaticWeaver syntax (`{{#extends}}`, `{{#block}}`, `{{!raw}}`) as the theme contract; no MiniJinja layer for themes | 2026-08-11 | P2.19 (WP-G5.3) documents StaticWeaver, not MiniJinja |

## 3. Snapshot

**What it does.** ssg is a Rust static site generator whose distinguishing features are compile-time security and accessibility: CSP extraction, SRI, a WCAG audit, an SBOM and agent endpoints on every build. Its compiler is fast (2.6 s for 3,704 pages), but its plugin pipeline then reads each page about 14 times and writes it 8 or 9 times, and the theme gallery and satellites release less reliably than ssg itself.

**Stack.** Rust, MSRV 1.89.0 (ADR-0010), toolchain floating on `stable` (F19); versioning on 0.0.x (ADR-0009); about 4,970 tests, fuzz, Miri, determinism, feature powerset and cargo-semver-checks, with 24 required checks on `main`; nine ADRs (0008 reserved); 32 direct dependencies; compile stage from the satellite crates staticdatagen 0.0.32, staticweaver and html-generator, with 2,036 lines of shims in `content_stager.rs`. Line counts were not recorded in the previous plan.

**Family.** In scope, per the previous plan: ssg (static-site-generator) and its crates; the satellite crates it builds on (staticdatagen, staticweaver, html-generator, mdx-gen, frontmatter-gen, metadata-gen, rss-gen, sitemap-gen, langweave, http-handle); the theme gallery ssg-themes.github.io; and the ssg website shokunin.github.io. Releases per member are in section 12.

**Where it stands.** 6.8 against a target of 10 on the twelve-category scale, held back most by performance (4: the published figures are from v0.0.58 and the one real measurement is 4x off the claim) and community and governance (5: one maintainer, Code-Review 0). Mapped onto this standard: 6.4 engineering, 7.1 repository standard.

**What changes.** Measure first (P0.5, P1.5), then the cheap hot spots and the phase order (P1.3, P1.2, P1.6, P1.4), then per-page CSP from one policy (P1.7), which lets the site delete its CSP and SRI passes. In parallel: README claims match measurements (P0.6), satellites release what they merged (P0.12), themes tag what they ship (P0.18).

**Cost.** The first two releases (ssg 0.0.78 and 0.0.79) are about 20 engineer-days; the full ssg track including the single pass is about 95 engineer-days (Inferred, from RX5PetmQ, 2026-10-08), and D1 decides whether that is spent.

**The plan.** Plan 8 of 2026-12-07 merged five source artifacts (section 13) into one plan on 2026-11-29, checked against ssg `d80b173` (v0.0.77), ssg-themes `f71097b` and ten satellites, then added website output findings in plans 2 to 8. Its work packages (WP-G, WP-N, WP-F, WP-T) were grouped in milestones M1 to M7; this version regroups them as P0, P1 and P2 and keeps every WP ID in brackets. Phase 0 of the October audit is shipped; M1 to M7 are open, with the gallery site tier (WP-T6) done.

### Drift Between the Plan and the Code

Not covered by the previous plan; to be filled in the accuracy pass.

## 4. Commercial Lens

| Pillar | Answer |
| --- | --- |
| What | A static site generator that makes security and accessibility build failures instead of audits: hash-based CSP, SRI, a WCAG 2.2 audit, an SBOM and agent-facing files on every build. The open core is the generator, the satellites and the archetype themes. A paid tier, if D8 wants one, would sit in site-tier themes, a CMS editing path (D4) and support; nothing in the generator itself should be gated. |
| Why us | The owner runs regulated payments technology and builds the site that is ssg's hardest corpus (3,704 pages, 11 kept locales, 37 in-build gates); the site's gates are the acceptance suite no competitor has. The family's supply-chain posture (cargo-vet, SLSA, signed tags, SBOM) is already in place. |
| Why now | EAA enforcement since 2025-06-28; EN 301 549 adopting WCAG 2.2 in 2026; Google confirmed in June 2026 that `llms.txt` has no ranking effect, so agent-facing value moves to clean HTML, structured data and MCP endpoints (spec revision 2026-07-28), which ssg can emit. Competitors set the speed bar now: Hugo 10,000 pages under 10 s, Zola 0.23.4 (2026-08), Astro 6 (2026). Astro 6 and Hugo already rebuild incrementally, which ssg claims but does not do (F10). |
| Why this investment | The cheapest work moves the lowest scores: measurement and hot spots (ssg 0.0.78 and 0.0.79) cost about 20 days and decide whether the 95-day single pass is needed (D1). Work that buys no adoption, de-risking or revenue (a fourth CMS, new locales, WASM plugin sandbox) stays out (section 9). The site's Python retirement is the visible return: each ssg item lets the site delete a stage. |
| Expected returns | Not defined by any source; D8 asks. Measurable today: crates.io downloads (ssg 42,892 on 2026-11-29), external sites built with ssg (target one outside the owner's properties, P2.26), theme installs once `ssg theme install` verifies packages (P2.13). |

**Not in scope commercially:** telemetry in the generator or the themes; any feature that phones home from a build; gating security or accessibility checks behind a paid tier, because they are the trust the product sells.

### The 2027 Horizon

Not covered by the previous plan as a separate list; the dated shifts it cites are in the Why now row above. To be filled in the accuracy pass.

### Competitors

Figures are as the previous plan published them, from the named sources (2026); vendor claims are their own. None was re-checked.

| Tool | Adoption | Best At | Where static-site-generator Stands |
| --- | --- | --- | --- |
| Hugo | 300+ registry themes; 10,000 pages under 10 s, under 1 ms per page (talos.tools, 2026) | Throughput, one binary, taxonomies and image pipeline in core | ssg is about 6x slower per page on its own corpus and has a fraction of the themes; Hugo has no compile-time CSP, SRI, a11y audit or SBOM |
| Zola 0.23.4 (2026-08) | 50 pages in 36 ms (dasroot.net, 2026) | Rust single binary, Tera, Sass, search and shortcodes built in | Same language and shape; thin theme catalogue like ssg; no security or accessibility output |
| Astro 6 (2026) | 100-post rebuild about 200 ms; 10,000 pages in 2 to 5 min; 40 % less memory than Astro 5 (southwellmedia.com, talos.tools) | Content Layer with typed collections, islands, incremental static builds (7.2) | ssg has typed schemas and islands too but no working incremental (F10); Astro's paid theme market (Cosmic, Lexington, $79 to $99) ships i18n and CMS paths ssg themes lack |
| Eleventy | 1,000 pages about 30 s; 10,000 in 1 to 3 min (talos.tools) | Template-language freedom | ssg is faster and safer by default; Eleventy has the larger community |

**Table stakes static-site-generator lacks:**

- incremental rebuilds that fire (F10), which Astro and Hugo ship;
- a large theme catalogue (Hugo lists 300+ registry themes), and theme i18n and CMS editing paths, which Astro's paid themes ship (F35);
- throughput near Hugo's on a real corpus (F2).

**Advantages static-site-generator can own:**

- security and accessibility as build output (hash CSP, SRI, WCAG audit, SBOM, agent endpoints and a deployable MCP server) in one binary, proved on a real 3,704-page regulated-industry site. Nobody else ships these in core; speed only needs to be good enough not to disqualify it.

### Research Baseline

Not covered by the previous plan; to be filled in the accuracy pass.

## 5. Scored Audit

Scores are carried over from the plan of 2026-12-07, mapped onto these categories; not re-scored. That plan scored twelve categories (C1 to C8 from REPO-STANDARD.md plus C9 Correctness of output, C10 Performance and resources, C11 Output security, C12 Themes) on 2026-11-29 and lowered C9 on 2026-12-02. A 10 is a state a gate proves on every change, not a feature that exists; anything a reader must take on trust caps at 8 (rule carried from Path to 10/10, 2026-10-08). Scores are for the family; where ssg and a satellite differ, the lower counts unless the note says otherwise.

### Engineering Scorecard

| Category | Current | Primary Bottleneck | Key Unlock to 10 |
| --- | --- | --- | --- |
| Architecture and Features | 6/10 | Output fails search engines and hosts without site-side repair: phase order, JSON-LD, feeds, canonical URLs, 404 handling, determinism (old C9, 6) | One valid feed and sitemap, canonical URLs, native 404 and structured data (P1.9 to P1.11, P1.17); phase order (P1.6) |
| Performance and Resources | 4/10 | 60 s of plugins and 1.37 GB on the real corpus; quadratic hot spots; no incremental build; figures from v0.0.58 (old C10, 4) | Stage timer and nightly corpus job (P0.5, P1.5), hot spots (P1.2, P1.3, P1.4), then the single pass if D1 chooses it (P1.19) |
| Security and Supply Chain | 7/10 | 309 vet exemptions, three ignored advisories, rssgen alerts, nine repositories unscored; no per-page CSP from one policy and two CSP headers per page (old C7 7, C11 7; mean 7) | Vet ratchet and transitive swaps (P1.27, P1.28), Scorecard everywhere (P0.14), one CSP header per path then one policy (P0.2, P1.7) |
| Verification and Reliability | 8/10 | No site-corpus job; benchmark flake; metadata-gen red; the SRI check misread by an apostrophe in a comment (old C6, 8) | Nightly site-corpus job (P1.5), audit-parity suite (P1.16), the SRI fix (P0.3) |
| Product, DX and Observability | 7/10 | Unmeasured README claims, stale ROADMAP, no theme guide or generated config reference, themes README AAA claim (old C1 7, C2 7, C3 8, C12 7; mean 7.25) | Claims match measurements (P0.6), theme guide and config reference (P2.19), gallery claims only what gates measure (P0.17) |

### Architecture and Features 6 → 10

**Strong.** Every defect reported from the site or themes since August closed with a test seen to fail first; golden tests and `tests/element_presence.rs` hold output shape (old C9).

**Blockers.**

- Phase order (F4), JSON-LD coverage (F9), determinism (F11), published internals (F12), 404 and robots (F33), arrays (F34).
- Found on bankingonquantum.com on 2026-12-02: invalid or misplaced feeds and sitemaps (F47 to F50), non-canonical URLs (F51, F52), no SEO checks (F53), escaped raw HTML (F54), a 200 answer for the 404 page (F55), agent files that point nowhere (F56); later F57 to F70 and F73.

**Plan blind spots.** Not covered by the previous plan; to be filled in the accuracy pass.

**The 10/10 bar.** (Old C9, Correctness of output.) (1) The site's `test_csp_strict`, `test_sri_integrity` and `validate_jsonld.py` pass on raw ssg output. (2) Two builds minutes apart are byte-identical including every feed and sitemap. (3) No internal artefact in the output tree. (4) The gallery deletes `publish_404.py` and still passes. (5) bankingonquantum.com publishes raw ssg output: its `scripts/post-build.py` keeps only site content (deadline data, `security.txt`, `CNAME`) and the Search Console, Bing and Ahrefs reports show no issue caused by generated markup. (6) Exactly one `sitemap.xml`, `rss.xml`, `atom.xml` and `feed.json` per site, each valid against its schema or validator, listing only indexable pages with their front-matter dates. **Gate:** `determinism.yml`, the site-corpus job, golden tests.

### Performance and Resources 4 → 10

**Strong.** The compiler at 2.6 s is fast; `perf_budgets` and `perf_regression` hold budgets (old C10).

**Blockers.**

- 60 s of plugins and 1.37 GB on the real corpus (F2), quadratic hot spots (F5, F6, F7), no incremental build (F10), figures from v0.0.58 (F3).
- The gate holds budgets only, with no corpus figure.

**Plan blind spots.** Not covered by the previous plan; to be filled in the accuracy pass.

**The 10/10 bar.** (Old C10.) (1) Site corpus (3,704 pages) under 15 s and under 300 MB, measured nightly and published. (2) 10K synthetic pages under 12 s and under 512 MB, measured nightly, or the claim is removed. (3) One changed article rebuilds in under 5 s. **Gate:** `benchmarks.yml` on the site corpus with thresholds that fail the job.

### Security and Supply Chain 7 → 10

**Strong.** Scorecard 8.3, cargo-vet ratchet at 309, cargo-deny, osv-scanner, zero open alerts (old C7). Compile-time inline-block extraction to `_csp/` with SRI, SRI only where it applies (0.0.67), ammonia sanitising current (0.0.77) (old C11). Signed tags, SLSA 3 and SBOM on ssg releases (old C4).

**Blockers.**

- F20, F21, F22, rssgen alerts (F27), nine repositories unscored (F30); install smoke does not verify provenance (F41).
- No per-page CSP meta or `_headers` from one policy (F8); `_headers` with a CSP that blocks the page's own hosts (F46); two CSP headers on every page, so per-page hashes have no effect (F71); placeholder and duplicate SRI attributes (F65).
- The site's `test_csp_strict` lives in the site, not in ssg.

**Plan blind spots.** Not covered by the previous plan; to be filled in the accuracy pass.

**The 10/10 bar.** Supply chain (old C7): (1) Scorecard 10 on every check except Code-Review and Contributors until D5 lands, on every repository in scope. (2) cargo-vet exemptions below the committed baseline, falling by at least 20 per release. (3) `osv-scanner.toml` has no `IgnoredVulns`. Output security (old C11): (4) One `[security.csp]` policy writes per-page meta and `_headers`, with no `unsafe-inline`. (5) CSP hasher, JSON-LD merger and StaticWeaver block resolver are fuzzed per push. Releases and provenance (old C4): (6) Toolchain pinned; a tag rebuilt on two runners gives the published sha256 per target. (7) Every repository in scope has a release (GitHub and crates.io, same version) for every merged `feat/v*` branch within 7 days, titled `<project> <version>`. (8) The themes repository tags every CHANGELOG version it dates. **Gate:** `scorecard.yml` weekly per repository; cargo-vet in CI; `test_csp_strict` ported into ssg's tests plus the fuzz job; `release.yml` double-build job and a weekly family job comparing merged release branches, tags and crates.io versions.

### Verification and Reliability 8 → 10

**Strong.** About 4,970 tests, fuzz, Miri, determinism, feature powerset, cargo-semver-checks, 24 required checks (old C6).

**Blockers.**

- No site-corpus job (F38), benchmark flake (F39), metadata-gen red (F26), the Quality Gate's SRI check misread by an apostrophe in a comment (F72).

**Plan blind spots.** Not covered by the previous plan; to be filled in the accuracy pass.

**The 10/10 bar.** (Old C6.) (1) A nightly job builds the site corpus with the candidate binary and runs the site's validation suite; red on any site gate. (2) No nightly workflow fails twice in 30 days without an issue. (3) Every satellite's default branch is green. **Gate:** `site-corpus.yml` (new) and the family status job; branch protection on `main` (24 contexts).

### Product, DX and Observability 7 → 10

**Strong.** ssg README, badges and honesty sections exist and `readme_sync` gates counts (old C1). mdBook in `docs/`, DEVELOPMENT.md, ARCHITECTURE.md, nine ADRs (0008 reserved), 22 guide pages (old C2). Makefile and GNUmakefile, `flake.nix`, Dockerfile, cargo-binstall path (old C3, capped at 8 because not installed in review). 26 themes behind pa11y AAA, contrast (1,045 pairs), layout across 13 viewports, Lighthouse and metadata gates (old C12, scorecard 2026-09-17). Packaging and community feed the Repository Standard below.

**Blockers.**

- Performance claims not measured since 0.0.58 (F3), stale ROADMAP (F24), ssg website not checked (F43).
- No theme guide, no generated config reference (F42); the architecture doc predates the target design.
- Themes: README AAA claim (F31), no current per-theme figures (F45), no CMS path (F35); scores rest on a September report, so capped.
- No structured logs, no crash context (F40), no report schema.

**Plan blind spots.** Not covered by the previous plan; to be filled in the accuracy pass.

**The 10/10 bar.** Identity (old C1): (1) Every number in the ssg README and on shokunin.github.io comes from a file a job writes (BENCHMARKS.md results block, `build-report.json`), and `docs_accuracy` fails on a literal. (2) `ROADMAP.md` points to `docs/IMPLEMENTATION-PLAN.md` and holds no dated snapshot older than 30 days. (3) The site's version table and install snippets match v-current (`verify-release-versions`). Documentation (old C2): (4) `docs/guide/themes.md` documents the StaticWeaver contract with a worked `base.html`. (5) `docs/reference/config.md` is generated from `ssg.schema.json`; a test fails when a key lacks a description. (6) `docs/ARCHITECTURE.md` stage diagram is generated from `--timings` output. (7) Every ADR number is present or marked withdrawn with the reason. Build and install (old C3): (8) `make DESTDIR=/tmp/stage install` produces bin, manpage and completions on a clean runner. (9) `ssg new` then `ssg build` succeeds on the scaffold (the #752 regression stays tested). Themes (old C12): (10) README claims only what a gate measures ("WCAG 2.2 AA verified in CI, AAA colour contrast"), and the matrix page is generated from the last gate run. (11) Every theme passes every gate on the current ssg pin; the matrix lists all themes in the repository. (12) A non-technical editing path exists for at least one theme, or the README says there is none. **Gate:** `tests/docs_accuracy.rs` plus a weekly link and facts check on shokunin.github.io; `📚 Document` workflow with link check and the schema-render test; install smoke job in `ci.yml`; `quality-gate.yml` writing the matrix as an artifact and a test that the README theme count equals `ls themes`.

### Repository Standard

| # | Category | Score | Evidence | Gate That Holds It |
| --- | --- | --- | --- | --- |
| C1 | Identity and README | 7 | ssg README, badges, honesty sections exist and `readme_sync` gates counts. Costs: performance claims not measured since 0.0.58 (F3), stale ROADMAP (F24), ssg website not checked (F43) | `tests/docs_accuracy.rs`, `readme_sync` |
| C2 | Documentation | 7 | mdBook in `docs/`, DEVELOPMENT.md, ARCHITECTURE.md, nine ADRs (0008 reserved), 22 guide pages. Costs: no theme guide, no generated config reference (F42), architecture doc predates the target design | `📚 Document` workflow |
| C3 | Build and Install UX | 8 | Makefile and GNUmakefile, `flake.nix`, Dockerfile, cargo-binstall path; not installed or re-checked in that review, so capped | `ci.yml` install smoke |
| C4 | Releases and Pre-built Binaries | 7 | ssg: signed tags, SLSA 3, SBOM, release pages in the shared format. Costs: floating toolchain (F19), no reproducible-binary proof, satellites and themes behind on releases (F25, F32) | `release.yml`, `determinism.yml` |
| C5 | Packaging and Distribution | 8 | deb, AUR, Homebrew, Scoop, winget, container (CHANGELOG 0.0.70); not installed in that review, so capped. Bar: every channel (curl installer, Homebrew, deb, Scoop, winget, container) installs and verifies provenance in CI; `docs/packaging.md` addresses distro maintainers, and one distro submission is filed | `install-smoke.sh` across channels |
| C6 | Quality Gates in CI | 8 | About 4,970 tests, fuzz, Miri, determinism, feature powerset, cargo-semver-checks, 24 required checks. Costs: no site-corpus job (F38), benchmark flake (F39), metadata-gen red (F26), SRI check misread (F72) | branch protection on `main` (24 contexts) |
| C7 | Supply Chain and Security | 7 | Scorecard 8.3, cargo-vet ratchet at 309, cargo-deny, osv-scanner, zero open alerts. Costs: F20, F21, F22, rssgen alerts (F27), nine repositories unscored (F30) | `scorecard.yml`, cargo-vet in CI |
| C8 | Community and Governance | 5 | CODE_OF_CONDUCT, CONTRIBUTING, GOVERNANCE, CODEOWNERS, CITATION.cff, templates. Costs: one maintainer (F23), no external site in the showcase. Bar: `MAINTAINERS.md` names two people with required reviews on; one external site in the showcase; OpenSSF Best Practices Silver | none yet; the bar's gate is the branch protection API and the showcase page linking the external site |
|  | **Average** | **7.1** |  |  |

### External Audit Tools: the 10/10 Bar

This is the owner's bar for output (2026-12-02): a site published as raw ssg output scores the maximum on every tool that search engines and auditors use, with no post-processing. Each tool has two checks: a gate that ssg runs in CI on `examples/reference` (P1.16, WP-N20), and a weekly check of the live sites, bankingonquantum.com and sebastienrousseau.com. A tool's 10 is claimed only when both pass. A live check that fails for a reason markup cannot change goes in Ceilings Code Cannot Lift below; it is never waived.

| Tool | 10/10 Means | CI Gate in ssg | Live Check | Items |
| --- | --- | --- | --- | --- |
| Google Search Console | Page indexing shows no Soft 404, no "Alternate page with proper canonical tag", no "Duplicate without user-selected canonical" and no redirect error caused by generated pages; Enhancements (breadcrumbs, FAQ, articles) show 0 invalid items | URL, canonical and sitemap consistency in `ssg check`; schema.org validation of every layout's JSON-LD | Search Console API (sitemaps, URL Inspection on a sample), weekly | P1.9 (WP-N4), P1.10 (WP-N7), P1.11 (WP-N8), P2.2 (WP-G1.6), P2.4 (WP-G1.8), P1.8 (WP-G1.10) |
| Bing Webmaster Tools | Recommendations show 0 errors that markup causes: multiple titles, missing H1, identical titles or descriptions, short titles, important pages missing from the sitemap. IndexNow is submitted on every deploy | N9 lint plus the site-level checks in `ssg check` | Bing Webmaster API, weekly | P1.11 (WP-N8), P1.12 (WP-N9), P2.8 (WP-N15), P1.15 (WP-N16) |
| Ahrefs Site Audit | Health 100 % and AI score 100 % on a full crawl, with none of these: canonical without incoming internal links, non-canonical page in the sitemap, orphan page, multiple H1, missing x-default, incomplete Organization schema, redirect chain | `ssg check` reproduces every Ahrefs check that markup controls | The scheduled Ahrefs crawl (already weekly) | P1.11 (WP-N8), P1.12 (WP-N9), P1.4 (WP-G1.3), P2.2 (WP-G1.6), P2.3 (WP-G1.7), P2.4 (WP-G1.8) |
| WAVE | 0 errors, 0 contrast errors and 0 markup-caused alerts on every layout | axe-core and pa11y (WCAG2AAA runner) on every page, which cover WAVE's automated rules; WAVE itself on one page per layout per release (D15) | WAVE on the homepage and one article, monthly | P1.14 (WP-N14), P2.9 (WP-N13), P2.3 (WP-G1.7), P2.5 (WP-G1.9) |
| Lighthouse | 100 in performance, accessibility, best practices and SEO, on mobile and desktop, for every layout | Lighthouse CI asserting a score of 1 per category, median of 3 runs | PageSpeed Insights lab run, weekly | P2.7 (WP-N19), P1.6 (WP-G1.2), P1.7 (WP-G1.5), P1.12 (WP-N9), P1.14 (WP-N14), P1.15 (WP-N16) |
| PageSpeed Insights | Lab scores as Lighthouse. Field Core Web Vitals good at p75: LCP under 2.5 s, INP under 200 ms, CLS under 0.1 | Lab only (Lighthouse CI) | CrUX API monthly, where the site has field data (see Ceilings) | P2.7 (WP-N19), P1.6 (WP-G1.2) |
| Feed and sitemap validators | W3C Feed Validator and the sitemap XSD pass with 0 warnings | `xmllint --schema` and the feed validators in N7's test | With the Search Console check | P1.10 (WP-N7) |
| Structured data (Schema.org validator, Rich Results Test) | Every indexable page has one page node with its canonical URL, both dates and the right type (Article, FAQPage or WebPage), and breadcrumbs to canonical URLs. The validators report no errors, and Ahrefs reports no schema or date issues | WP-N22's tests | The Rich Results Test on the article, FAQ and home pages after each release | P1.17 (WP-N22) |
| Syndicated copies (Medium and similar) | Every copy names the original's canonical URL in its current form. Its title with the platform suffix is 60 characters or fewer, and its description is 110 to 160 characters. No copy outranks or duplicates the original in Search Console | WP-N21's export test | A monthly read of each copy's `rel=canonical`, `<title>` and description, compared with the export | P1.11 (WP-N8), P1.12 (WP-N9), P2.1 (WP-N21) |
| Mozilla HTTP Observatory | A+ wherever the host applies ssg's `_headers` | N10 and G1.5 tests | Observatory API, monthly | P0.1 (WP-N10), P1.7 (WP-G1.5) |

**Gate:** `audit-parity.yml` (WP-N20), required for release PRs, plus a weekly `live-audit.yml` in each site's repository that writes the six readings to the job summary.

### Score History

| Date | Engineering | Repository | Change and Reason |
| --- | --- | --- | --- |
| 2026-12-09 | 6.4 | 7.1 | Reformatted, not re-scored. Mapping: Architecture and Features from old C9 (6); Performance and Resources from C10 (4); Security and Supply Chain from the mean of C7 and C11 (7); Verification and Reliability from C6 (8); Product, DX and Observability from the mean of C1, C2, C3 and C12 (7.25, rounded 7); C1 to C8 carried straight into the Repository Standard; old C4, C5 and C8 feed only that table |
| 2026-12-02 | n/a | n/a | 12-category average 6.75: C9 7 to 6, eleven output defects found building bankingonquantum.com (F46 to F56) |
| 2026-11-29 | n/a | n/a | 12-category average 6.8: first scoring on the 12-category scale (eight REPO-STANDARD categories plus correctness, performance, output security, themes) |
| 2026-10-08 | n/a | n/a | ssg about 6.5 on the earlier eight-category scale (RX5PetmQ); not comparable one to one |

### Ceilings Code Cannot Lift

| Item | Today | Ceiling Now | What Lifts It |
| --- | --- | --- | --- |
| Scorecard Code-Review | 0 | 0 with one maintainer | A second maintainer reviewing merges (D5) |
| Scorecard Contributors | 0 | 0 while every commit comes from one organisation | Outside contributors |
| OpenSSF Best Practices Silver | Passing (CII 5) | Passing | A second reviewer, which Silver requires |
| External adoption (C8) | No external site in the showcase | 0 | Someone else choosing ssg |
| Competitor comparison on the real corpus | Published figures only | None: Hugo, Zola, Astro and Eleventy cannot consume these layouts | A neutral corpus all four can build (`benches/corpus/small` already exists) |
| Backlinks (Ahrefs Domain Rating, Bing's "lacks inbound links from high-quality domains") | Flagged by Bing for bankingonquantum.com, 2026-12-02 | Not set by markup | Other sites linking to the content |
| PageSpeed field data (CrUX) | Not measured (PageSpeed Insights API quota exhausted, 2026-12-02) | No field data below CrUX's traffic threshold | Traffic; until then the lab score stands in, labelled as lab |
| Other apps under the same domain property (news.bankingonquantum.com) | Most of the Bing and Search Console issues for the bankingonquantum.com property | Not ssg output | That app's owner, or a URL-prefix property for the ssg site alone |

## 6. Findings

Carried over from the plan of 2026-12-07 with their evidence and provenance as recorded; not re-verified. The category is the engineering category, with the previous plan's category code in brackets. Line numbers are at `d80b173` unless marked.

| ID | Severity | Category | Finding | Evidence | Provenance | Fixed By |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | High | Performance and Resources (C10) | The plugin pipeline reads each page about 14 times and writes it 8 or 9 times; eleven `after_compile` passes read-modify-write every page and only the fused transform reads once | audit L63yxRm, `src/core/pipeline.rs` (2,282 lines) at 0.0.66; no `Page` type at `d80b173` | Claimed (count); Read (no record type) | P1.19 (WP-G1.1) |
| F2 | High | Performance and Resources (C10) | ssg 0.0.66 spends 60 of 66.4 s and 1.37 GB on the site's 3,704 pages after a 2.6 s compile; the README claims 10K pages in about 12 s at 512 MB | audit L63yxRm, `/usr/bin/time -l`, 2026-10-06 | Claimed | P0.5 (WP-G2.2) |
| F3 | High | Product, DX and Observability (C1) | `BENCHMARKS.md` says its figures were last measured at v0.0.58 and that re-measuring is tracked in #559, which was closed NOT_PLANNED | `BENCHMARKS.md:7-15` at `d80b173`; `gh issue view 559` | Verified | P0.6 (WP-N1) |
| F4 | Medium | Architecture and Features (C9) | Every `after_compile` hook runs before any `transform_html`, so minify and fingerprint finish before SEO, JSON-LD, CSP and highlight inject markup; #790 was fixed by moving one link, not by reordering, and `_csp/*` files are not fingerprinted or minified | CHANGELOG 0.0.69 entry; audit L63yxRm | Read (fix); Claimed (`_csp/`) | P1.6 (WP-G1.2) |
| F5 | Medium | Performance and Resources (C10) | Edge headers take a global `Mutex` per page and rewrite every `_headers` and `vercel-headers.json` each time: O(pages squared) writes that serialise the parallel pass | `src/plugins/postprocess/edge_headers/mod.rs:96-110` | Read | P1.2 (WP-G2.4) |
| F6 | Medium | Performance and Resources (C10) | Related posts compare every page with every other, sequentially | `src/plugins/template_plugin.rs:319` (`enrich_with_related_posts`) | Read | P1.4 (WP-G1.3) |
| F7 | Medium | Performance and Resources (C10) | Fingerprinting runs three full-document `String::replace` calls per asset per page, sequentially (12.5 s on the site) | `src/plugins/assets.rs:400-430` at 0.0.66, audit L63yxRm | Claimed | P1.3 (WP-G2.3) |
| F8 | Medium | Security and Supply Chain (C11) | `inject_csp_meta` exists but only tests and doc examples call it, so ssg never writes a per-page CSP meta and the site keeps its own CSP pass | `src/plugins/csp.rs:917`, callers at `:905`, `:1082` (tests) | Read | P1.7 (WP-G1.5) |
| F9 | Medium | Architecture and Features (C9) | Generated JSON-LD covers Article or WebPage plus Breadcrumb only; BlogPosting, FAQ, Dataset are never generated and pages that already carry ld+json are skipped | audit L63yxRm | Claimed | P2.2 (WP-G1.6) |
| F10 | Medium | Performance and Resources (C10) | Incremental builds do not fire: `DepGraph::add_dep` is called only from doc examples, `current_hashes` ignores data files, and `BuildCache` drives nothing; #567 closed NOT_PLANNED | `src/core/depgraph.rs:190-378`; `gh issue view 567` | Read | P1.24 (WP-G2.8) |
| F11 | Medium | Architecture and Features (C9) | `SOURCE_DATE_EPOCH` was honoured only by the SBOM and the news sitemap stamped the wall clock (the only difference between two builds of one input) | audit L63yxRm at 0.0.66; `SystemTime::now()` still at `src/lib.rs:81`, `src/plugins/sbom.rs:255` | Claimed (news sitemap); Read (callers) | P1.8 (WP-G1.10) |
| F12 | Low | Architecture and Features (C9) | Internal artefacts (`.meta/` sidecars, `.ssg-plugin-cache.json`, `.ssg-cache/`, `quality-gate-report.json`, `accessibility-report.json`) land in the published output | audit L63yxRm | Claimed | P0.7 (WP-N2) |
| F13 | Medium | Performance and Resources (C10) | The template plugin spent 5.5 s on the site before concluding there is no `tera/` directory; the code now returns early on a missing engine, but sidecars are still emitted in `before_compile` and the stage is unmeasured | `src/plugins/template_plugin.rs:100-126`; audit L63yxRm | Read | P1.1 (WP-G2.6) |
| F14 | Low | Architecture and Features (C9) | Assets are minified twice (fingerprint, then MinifyPlugin); a non-idempotent minifier breaks SRI | audit L63yxRm | Claimed | P1.23 (WP-G2.10) |
| F15 | Medium | Architecture and Features (C9) | The streaming path above 8,192 pages bypasses the content stager and lets per-batch `tags/index.html`, `sitemap.xml` and `rss.xml` overwrite each other | audit L63yxRm | Claimed | P1.22 (WP-G2.9) |
| F16 | Medium | Performance and Resources (C10) | The build keeps a full `.build-tmp` duplicate of the output and clones page bodies into the search index | audit L63yxRm | Claimed | P1.21 (WP-G2.7) |
| F17 | Low | Performance and Resources (C10) | The accessibility audit is a separate 10.3 s walk over every page | audit L63yxRm | Claimed | P1.20 (WP-G2.5) |
| F18 | Medium | Architecture and Features (C9) | The compile stage is an external crate train (staticdatagen 0.0.32, staticweaver, html-generator); `content_stager.rs` is 2,036 lines of shims for its gaps | `Cargo.toml:183`; `wc -l src/core/content_stager.rs` | Verified | P1.25 (WP-G1.4) |
| F19 | Medium | Security and Supply Chain (C4) | `rust-toolchain.toml` floats on `channel = "stable"` | `rust-toolchain.toml` at `d80b173` | Read | P0.11 (WP-G6.2) |
| F20 | Low | Security and Supply Chain (C7) | `slsa-github-generator` is referenced by tag `@v2.1.0`, not by sha; Scorecard Pinned-Dependencies 9 | `.github/workflows/release.yml:444`; Scorecard 2026-11-25 | Verified | P0.10 (WP-G3.2) |
| F21 | Medium | Security and Supply Chain (C7) | 309 cargo-vet exemptions remain (380 on 2026-10-06); the ratchet holds but 32 direct dependencies are not all audited | `supply-chain/config.toml`, `supply-chain/exemptions-baseline.txt` = 309 | Verified | P1.27 (WP-G3.1) |
| F22 | Low | Security and Supply Chain (C7) | Three unmaintained transitive crates are ignored: paste via rav1e, number_prefix via indicatif, bincode via syntect; Scorecard Vulnerabilities 8 | `osv-scanner.toml` at `d80b173` | Verified | P1.28 (WP-G3.4) |
| F23 | High | Product, DX and Observability (C8) | One maintainer: Scorecard Code-Review 0, Contributors 0, Branch-Protection 4, CII-Best-Practices 5 | api.securityscorecards.dev, 2026-11-25 | Verified | P2.25 (WP-G8.1) |
| F24 | Medium | Product, DX and Observability (C2) | `ROADMAP.md` is the 2026-06-22 deep dive of v0.0.41 with status notes up to v0.0.58; the repository has no current plan, and the ADR index reserves ADR-0008 for #571, closed NOT_PLANNED | `ROADMAP.md:3`; `docs/adr/README.md:32`; `gh issue view 571` | Verified | P0.8 (WP-N3) |
| F25 | Medium | Security and Supply Chain (C4) | Satellites merged release branches and did not release: html-generator `feat/v0.0.16` (2026-11-25, latest 0.0.15), metadata-gen `feat/v0.0.10` (2026-11-26, 0.0.9, PR #163 still open), rssgen `feat/v0.0.14` (2026-11-23, 0.0.13, release-plz PR #87 open), langweave `feat/v0.0.5` (0.0.4), mdx-gen `feat/v0.0.8` (0.0.7); frontmatter-gen has GitHub releases to 0.0.17 but crates.io stops at 0.0.12 | `gh api repos/.../commits/main`, `gh release list`, crates.io API, 2026-11-29 | Verified | P0.12 (WP-F1) |
| F26 | Medium | Verification and Reliability (C6) | metadata-gen's default branch is red: `Quality` failed at `links (lychee)` on 2026-11-26 | `gh run view` on the latest `Quality` run, 2026-11-29 | Verified | P0.13 (WP-F2) |
| F27 | Medium | Security and Supply Chain (C7) | rssgen has 5 open code-scanning alerts from Scorecard (CI-Tests, CII-Best-Practices, Security-Policy, Code-Review, Branch-Protection); Scorecard 7.1 with Security-Policy 3 and Signed-Releases 0 | `gh api .../code-scanning/alerts`, Scorecard 2026-11-23 | Verified | P0.14 (WP-F3) |
| F28 | Low | Security and Supply Chain (C7) | Open Dependabot PRs across the family: ssg #840 #849 #850, staticdatagen #174 #175, html-generator #109 #110, frontmatter-gen #77 #78 #79 (and release PR #76), langweave #44, themes #62 | `gh pr list --state open`, 2026-11-29 | Verified | P0.15 (WP-F4) |
| F29 | Low | Architecture and Features (C9) | ssg builds against staticdatagen 0.0.32 while 0.0.33 is published, and frontmatter-gen 0.0.12; staticdatagen builds against staticweaver 0.0.8 while 0.0.10 is published | `Cargo.toml:183`, `:248` in ssg; `Cargo.toml:139` in staticdatagen | Verified | P0.15 (WP-F4) |
| F30 | Low | Security and Supply Chain (C7) | Scorecard has no result for nine of the thirteen repositories and http-handle's last result is 2026-04-27 | api.securityscorecards.dev, 2026-11-29 | Verified | P0.14 (WP-F3) |
| F31 | High | Product, DX and Observability (C12) | The themes README claims "100% WCAG 2.2 AAA and Lighthouse scores"; the remediation report stated full AAA is not claimable by any theme because some AAA criteria need manual checks | `README.md:33` at `f71097b`; report HHixByh section 5 | Verified | P0.17 (WP-T1) |
| F32 | Medium | Security and Supply Chain (C4) | Themes tags stop at v0.0.4 (2026-09-27); the CHANGELOG dates 0.0.5 and 0.0.6 (2026-11-01) and marks 0.0.7 to 0.0.9 Unreleased; `VERSION` says 0.0.7 | `git tag`, `CHANGELOG.md:10-140`, `VERSION` at `f71097b` | Verified | P0.18 (WP-T2) |
| F33 | Medium | Architecture and Features (C9) | The generator ignores the `robots` front-matter key and puts the 404 page into `sitemap.xml`, `news-sitemap.xml` and `rss.xml`; the gallery compensates with a post-build script | `scripts/publish_404.py:1-13` in ssg-themes | Read | P1.9 (WP-N4) |
| F34 | Medium | Architecture and Features (C9) | `{{#each}}` cannot iterate front-matter arrays because staticdatagen stringifies metadata before templating (`[rust, ssg, themes]`), and it fails the build; theme index pages list entries in Markdown | report HHixByh section 4 | Claimed | P1.26 (WP-N5) |
| F35 | Medium | Product, DX and Observability (C12) | No theme has a CMS editing path (Keystatic, Decap) | report HHixByh section 4; no CMS config in `themes/` | Read | P2.21 (WP-T3) |
| F36 | Low | Product, DX and Observability (C12) | 19 theme pages exceed the gallery's own 1,200 ms LCP warning budget (slowest Quill at 1,743 ms), all under 2,500 ms | scorecard 5xsTEAY, 2026-09-17 | Claimed | P2.22 (WP-T4) |
| F37 | Low | Verification and Reliability (C6) | A script in the themes repository asserts that inline script and style are allowed (the opposite of the CSP policy), reads a stale output directory and is wired to no gate | scorecard 5xsTEAY | Claimed | P2.23 (WP-T5) |
| F38 | Medium | Verification and Reliability (C6) | No nightly job builds the real site corpus with the candidate ssg, so a release can break the site's gates before anyone sees it (0.0.48 changed the CSP, 0.0.50 broke the Linux build, 0.0.63 panicked on the corpus) | no workflow in `.github/workflows/` references `sebastienrousseau.github.io` at `d80b173` | Read | P1.5 (WP-G4.1) |
| F39 | Low | Verification and Reliability (C6) | The nightly Benchmarks workflow failed on 2026-11-28 between two green runs | `gh run list -b main`, 2026-11-29 | Verified | P0.9 (WP-N6) |
| F40 | Low | Product, DX and Observability (C3) | No panic hook adds the page path, plugin and stage to a crash; the 0.0.63 UTF-8 panic gave a byte index only | no `panic::set_hook` in `src/` | Read | P2.16 (WP-G7.5) |
| F41 | Medium | Security and Supply Chain (C7) | `install-smoke.sh` checks that binaries install, not that their SLSA provenance and cosign signature validate | `scripts/install-smoke.sh` has no `cosign`, `slsa-verifier` or `gh attestation verify` | Read | P1.29 (WP-G3.11) |
| F42 | Medium | Product, DX and Observability (C2) | There is no theme authoring guide and no generated configuration reference; `docs/guide/templates.md` and `configuration.md` are hand-written | `ls docs/guide`, no `docs/reference/` | Read | P2.19 (WP-G5.3) |
| F43 | Low | Product, DX and Observability (C1) | shokunin.github.io (the ssg website) has no releases and was last deployed 2026-10-26, eleven ssg releases ago; whether its figures match v0.0.77 is unchecked | `gh release list`, `gh run list`, 2026-11-29 | Verified (dates); Inferred (drift) | P0.16 (WP-F5) |
| F44 | Medium | Performance and Resources (C10) | Of the site's 37,033 lines of build-path Python, 20,540 exist because ssg's output is missing a feature or is wrong. The largest groups: i18n, about 6,500 lines; pagination and taxonomy pages, about 2,050; head and JSON-LD, about 3,000; feeds and sitemaps, about 1,800; assets and CSP, about 1,050. The audit's earlier figure was about 41,000 lines | function-level classification of `scripts/**/*.py` at `origin/main` `6defb0ee4`, 2026-12-02; section 7, second workaround table | Read (code); Inferred (that each defect still reproduces on 0.0.77) | The P2 feature items and the second workaround table in section 7; P2.3 (WP-G1.7) is the largest |
| F45 | Low | Product, DX and Observability (C2) | The gallery scorecard reports 22 themes; the gallery now has 26 (cipher, control-centre, jspassgen, passmcp, sebastienrousseau added) and no current per-theme measurement is published | scorecard 5xsTEAY; `ls themes` | Verified | P2.22 (WP-T4) |
| F46 | High | Security and Supply Chain (C11) | ssg writes `_headers` by default with a CSP (`script-src 'self'`) that omits hosts the page's own meta CSP allows (cdn.jsdelivr.net, formspree.io) and adds HSTS, which is the host's job; a host that applies `_headers` (Cloudflare Workers assets, Netlify) enforces both policies, so 25 of 27 bankingonquantum.com pages lose their scripts and every form is blocked | `docs/_headers` from ssg 0.0.77 on bankingonquantum.github.io, 2026-12-02; dropped by `DROPPED_OUTPUTS` in `scripts/post-build.py` | Verified | P0.1 (WP-N10), P1.7 (WP-G1.5) |
| F47 | Medium | Architecture and Features (C9) | `news-sitemap.xml` is written at the root and in each of the 27 page directories; it lists ordinary pages (no news articles exist) and stamps the build wall clock as `news:publication_date`, so it is invalid for Google News and changes on every build | 28 files in `docs/`, timestamps 21:36:04 and 22:06:41 on two builds 30 minutes apart, 2026-12-02 | Verified | P1.10 (WP-N7), P1.8 (WP-G1.10) |
| F48 | Low | Architecture and Features (C9) | Every page directory also gets its own `sitemap.xml` (an empty `urlset` declaring six namespaces) and `rss.xml` (one item); nothing links to them and crawlers that find them report empty sitemaps | 27 of each in `docs/` (for example `docs/about/sitemap.xml`), 2026-12-02 | Verified | P1.10 (WP-N7) |
| F49 | High | Architecture and Features (C9) | `rss.xml` is not well-formed XML: titles are written with a bare `&` ("About Sebastien Rousseau & Banking On Quantum"), so every parser rejects the feed | Python `xml.dom.minidom`: "not well-formed (invalid token): line 10, column 39", 2026-12-02 | Verified | P1.10 (WP-N7) |
| F50 | Medium | Architecture and Features (C9) | Feed dates are empty although every page has `date: "2026-09-01"`: `<pubDate></pubDate>` in RSS, `<updated></updated>` in Atom (a required element, so the feed is invalid) and `"date_published": ""` in JSON Feed | `docs/rss.xml`, `atom.xml`, `feed.json`; front matter in `_posts/*.md`, 2026-12-02 | Verified | P1.10 (WP-N7) |
| F51 | Medium | Architecture and Features (C9) | The canonical tag names `/x/` but the sitemap, `llms.txt` and 757 internal links use `/x/index.html`, and `og:url` and the `hreflang` alternate are written empty; Search Console lists the `index.html` URLs as "Alternative page with proper canonical tag" (44 URLs) | Search Console Page indexing, 2026-12-02; `fix_page_urls` and `write_sitemap` in `scripts/post-build.py` | Verified | P1.11 (WP-N8) |
| F52 | Medium | Architecture and Features (C9) | The dev server origin `http://127.0.0.1:8000` (or `localhost:8000`) is written into HTML, XML, JSON and text outputs of a production build | `replace_dev_hosts` and `fix_feeds` in `scripts/post-build.py` exist for it; earlier site builds published it | Read | P1.11 (WP-N8) |
| F53 | Medium | Architecture and Features (C9) | Nothing checks on-page SEO: the layout's `<h1>` plus a Markdown `#` heading give every page two H1s, the site suffix (" \| Banking On Quantum") is written into the visible H1 as well as `<title>`, and titles over 60 or descriptions under 110 characters pass silently (14 and 6 on one site) | seo audit of `docs/`, 2026-12-02; sources fixed by hand in bankingonquantum.github.io `1de2d55` | Verified | P1.12 (WP-N9) |
| F54 | Low | Architecture and Features (C9) | Raw HTML blocks in Markdown (`<div>`, `<section>`, `<details>`, `<table>`) are emitted inside `<pre><code>` and entity-escaped, so they render as source text | `unwrap_code_blocks` in `scripts/post-build.py` exists for it | Read | P1.13 (WP-N11) |
| F55 | High | Architecture and Features (C9) | The 404 page is published as `404/index.html`, a page that answers 200, with a canonical to `/404/`, and is listed in every feed; Google reports `/404`, `/404/` and `/404/index.html` as soft 404s. Publishing it only as root `404.html` is not enough on its own: static hosts then serve that file at `/404` with 200, so the site needed a Worker script to answer those two paths with 404 | Search Console Soft 404 report, 2026-12-02; wrangler dev and the workers.dev preview, 2026-12-02; `worker/notFound.js` in bankingonquantum.github.io `2d1adb4` | Verified | P1.9 (WP-N4) |
| F56 | Low | Architecture and Features (C9) | `.well-known/ai-plugin.json` and `.well-known/mcp.json` are generated for a site that configured neither, and reference `/openapi.yaml`, `/legal`, an MCP endpoint and a support address that do not exist | `public/.well-known/` from ssg 0.0.77, 2026-12-02 (kept out of `docs/` by the site) | Verified | P0.4 (WP-N12) |
| F57 | Medium | Architecture and Features (C9) | No page names an `x-default` alternate, and the `en` alternate is written with an empty `href`. Ahrefs flags all 28 pages | Ahrefs Site Audit, crawl of 2026-11-30, "X-default hreflang annotation missing": 28; repaired in bankingonquantum.github.io `0559fd9` | Verified | P1.11 (WP-N8), P2.3 (WP-G1.7) |
| F58 | Low | Architecture and Features (C9) | The homepage Organization node has no `sameAs` and no `description`. The layout writes that node by hand because ssg generates none (F9) | Ahrefs "Organization schema missing or incomplete" on `/`, crawl of 2026-11-30 | Verified | P2.2 (WP-G1.6) |
| F59 | High | Architecture and Features (C9) | What F51 and F53 do to the third-party reports. Ahrefs scored the raw-ssg site's health at 19 %: 27 canonical URLs with no incoming internal link; 27 non-canonical pages in the sitemap; 27 indexable pages missing from the sitemap; 24 pages with more than one H1; 8 descriptions that are too short; 3 titles that are too long. Bing reports `/about/` and `/about/index.html` as pages with identical titles and descriptions | Ahrefs crawl of 2026-11-30; Bing Webmaster Recommendations, 2026-12-02 | Verified | P1.11 (WP-N8), P1.12 (WP-N9), P1.16 (WP-N20) |
| F60 | Medium | Architecture and Features (C9) | Images are emitted without `width` and `height`, without a preload for the LCP image and without `srcset`. sebastienrousseau.com spends about 320 lines on these, for Lighthouse CLS and LCP | `stamp_image_dimensions` (`seo.py:575`), `inject_lcp_preload` (`postbuild_assets.py:215`), `add_responsive_srcset` (`:472`) at `6defb0ee4` | Read | P2.7 (WP-N19) |
| F61 | Medium | Architecture and Features (C9) | Generated markup fails WAVE and pa11y at AAA: syntax-highlight inline colours are below 7:1; `<link rel=stylesheet>` is injected into `<body>`, with a stray `"`; a link's `title` repeats its text; the active nav item has no `aria-current`; English fallback text on locale pages has no `lang` attribute | `build.sh:389-426`, `html_passes.py:209-249`, `postbuild_transforms.py:77`, `navigation.py:282`, `mark_untranslated_english.py` at `6defb0ee4` | Read | P1.14 (WP-N14), P2.3 (WP-G1.7) |
| F62 | Medium | Architecture and Features (C9) | ssg's tag pages are unusable: 7,172 stale pages carrying the default site name. The site therefore builds with `--no-tag-pages` and regenerates paginated listings and tag landing pages in Python, about 2,050 lines | `build.sh:105-115`, `:155`; `build_listings.py`, `build_tag_landings.py` at `6defb0ee4` | Read (site); Inferred (no pagination in 0.0.77) | P2.8 (WP-N15) |
| F63 | Medium | Architecture and Features (C9) | Root files and static assets: `robots.txt` holds only `User-agent: *` and one `Sitemap:` line; `humans.txt` and `security.txt` are empty placeholders; `CNAME` holds a DNS record line rather than a hostname; static directories (fonts, `.well-known`, icons) are not copied through; there is no IndexNow key. Bing ranks "important pages weren't submitted via IndexNow" High | `output.py:37-297` and `build.sh:169-305` at `6defb0ee4`; Bing Recommendations, 2026-12-02 | Read; Verified (Bing) | P1.15 (WP-N16) |
| F64 | Low | Architecture and Features (C9) | Markdown footnotes (`[^1]`) appear as literal text, and `mermaid` fences come out as highlighted source | `content_blocks.py:95-130`, `:363` at `6defb0ee4` | Inferred | P2.9 (WP-N13) |
| F65 | Medium | Security and Supply Chain (C11) | Asset integrity and fingerprinting: a placeholder `integrity="sha256-…"` sits beside a second, sha384 `integrity` attribute (6,854 of 6,856 pages); CSS is fingerprinted per layout, so identical bytes ship under several URLs; references inside `sw.js` are not rewritten, so `cache.addAll` fails | `fix_sri` (`postbuild_assets.py:113`), `asset_dedupe.py`, `build.sh:336-371` at `6defb0ee4` | Read (site comments; not re-run on 0.0.77) | P1.6 (WP-G1.2) |
| F66 | Medium | Architecture and Features (C9) | Metadata quality: descriptions are scraped from `<body>` with double-escaped markup and cut mid-clause; titles repeat across paginated and locale pages; one `<lastmod>` date is stamped on every sitemap entry; the news publication date falls back to the wall clock | `clean_meta_description` (`seo.py:1232`), `unique_meta.py`, `sitemap_lastmod.py`, `backfill_news_date.py` at `6defb0ee4` | Read | P1.12 (WP-N9), P1.8 (WP-G1.10) |
| F67 | Medium | Architecture and Features (C9) | Title and description limits are checked on the page text, not on what search engines show. Platforms and layouts append a site suffix (" \| Banking On Quantum", 21 characters), so a 48-character title is served as 69. When no description is set, the platform builds one from the body: on Medium, the title plus the TL;DR, 195 to 330 characters. Nothing in ssg's output gives a syndicated copy a title or description that fits once the suffix is added | 14 Medium stories on news.bankingonquantum.com, read and corrected 2026-12-02. Eight descriptions were 54 to 330 characters; two titles were 66 and 69 with the suffix, now 47 and 52 | Verified | P1.12 (WP-N9), P2.1 (WP-N21) |
| F68 | Medium | Architecture and Features (C9) | The syndicated copies declare the URL ssg published at the time as their canonical. For 8 of 14 that is an `/index.html` form (for example `sebastienrousseau.com/2024-01-08-.../index.html`) and for one an unrelated page (`kyberlib.com/about/index.html`). So Google is told the original is a URL that redirects, or a different page. F51 caused it, and it outlives the fix because the copies keep the old URL | `rel="canonical"` of each story on news.bankingonquantum.com, 2026-12-02. All 9 were corrected by hand in Medium's story settings the same day. All 14 copies now serve a current-form canonical on sebastienrousseau.com; the kyberlib copy now points at `/2023-11-28-kyberlib-a-rust-powered-shield-against-quantum-threats/`. WP-N21 keeps this from recurring | Verified | P1.11 (WP-N8), P2.1 (WP-N21) |
| F69 | High | Architecture and Features (C9) | The JSON-LD ssg writes for a page has no `datePublished` or `dateModified`, names the page by its `/index.html` URL (a redirect), runs the title into a truncated description, and types every page as WebPage: no Article for long-form pages, no FAQPage for a page of questions. Breadcrumb items point at URLs without the trailing slash (also redirects) and are named by slug ("fintech"). The sitemap `lastmod` and feed dates are one site-wide value, so no date moves when a page changes | Ahrefs crawl of bankingonquantum.com, 2026-12-02: 5 "Article page missing Article schema", 5 "missing machine-readable dates", 1 "FAQ page missing FAQPage schema", 22 "Date modified missing or not updated". The site's `check_seo` found 102 errors in the v0.0.3 build and none after the post-build fix | Verified | P1.17 (WP-N22) |
| F70 | Medium | Architecture and Features (C9) | Nothing in ssg reports the internal link graph. A page linked from only one other page, or from none, ships without warning, and crawlers rank it low or never find it | Ahrefs, 2026-12-02: `/banks/comply/` and `/banks/compute/` linked only from the homepage | Verified | P1.18 (WP-N23) |
| F71 | Low | Security and Supply Chain (C11) | ssg's `_headers` sets a `Content-Security-Policy` on `/*` and a second one on each page path. Hosts apply every rule that matches, so every page gets two CSP headers, and browsers enforce both. The `/*` policy has `script-src 'self'` with no hashes, so the hashes in the per-page policy never allow anything: an inline script that ssg hashed would still be blocked. Today nothing breaks, because the only inline scripts are JSON-LD, which browsers do not execute. Mozilla Observatory and header linters report the duplicate | draftlib.com on Cloudflare Workers, 2026-12-05: `curl -sI` on `/` and `/about/` returns two `content-security-policy` lines each. `docs/_headers` from ssg 0.0.77 has 26 CSP lines: one under `/*`, the rest under `/`, `/404/`, `/about/` and the other page paths, each with a `sha256` for the page's JSON-LD | Verified | P0.2 (WP-N24), then P1.7 (WP-G1.5) |
| F72 | Medium | Verification and Reliability (C6) | The Quality Gate's SRI check (pillar "4. SRI Hashes Sync") misreads a page that has an apostrophe in an HTML comment: `opening_tags` treats `<!--` as a tag and tracks quotes, so the apostrophe opens a "quote" that runs to the next `'` on the page; everything up to the next `>` becomes one tag, and `tag_attr` pairs the first `integrity` with the first `src`, from different elements; correct hashes are reported as mismatches, and a wrong hash inside the span goes unreported; inline `<script>` and `<style>` contents are scanned the same way. The HTML minifier is not affected | pain001.com on ssg 0.0.77, 2026-12-05: 260 false mismatches and a gate of 9/10 from one comment (pain001.github.io `741893be`). Two unit tests fail on `main` `56081ea8`: correct hashes reported as "SRI mismatch for /app.js", and no report for a wrong hash on `/second.js` | Verified | P0.3 (WP-N25) |
| F73 | Low | Architecture and Features (C9) | A site cannot serve its icons from a CDN: `ai-plugin.json`'s `logo_url` is always `<base_url>/favicon.ico`, with no setting to change it; a `favicon.ico` in the template directory is always copied to the output root; `mcp.json`'s `serverInfo.version` is ssg's version, not the site's or the server's. A site whose layouts link a CDN favicon therefore still publishes its own copy, and its manifest points at that copy | `src/plugins/postprocess/agentic_discovery/ai_plugin.rs:134-138`, `copy_template_assets` in `src/core/pipeline.rs:837` at ssg 0.0.77; oxmllib.com build output, 2026-12-07 | Verified | P0.4 (WP-N12) |
| F74 | Low | Architecture and Features (C9) | Every table in the output is wrapped in `<div class="table-wrap" role="region" aria-label="Table, scrollable horizontally" tabindex="0">`. A page with two or more tables therefore has several region landmarks with the same accessible name, and axe-core reports `landmark-unique` on each. Screen-reader users get a landmark list of identical entries, because the label never uses the table's caption or the heading before it. A theme cannot fix it, because the wrapper is added after the layouts render | kyberlib.com built with ssg 0.0.77, 2026-12-12: axe-core through `@axe-core/playwright` reports `landmark-unique` on `/for-banks/` (2 tables), `/security/` (2) and `/benchmarks/` (4). The label is written at `src/plugins/postprocess/html_fix.rs:267` on `main` at `6c023ab9`; no kyberlib.com layout or content contains it | Verified | P1.14 (WP-N14) |

## 7. The Plan

Every item is marked Kept, Modified, Added or Cut against plan 8. This version regroups plan 8's milestones without changing their content: P0 holds M1 (ssg 0.0.78 and family hygiene: measure, fix the cheap hot spots, tell the truth) and the themes claims and releases from M6; P1 holds M2 (ssg 0.0.79: phase order, CSP from one policy, determinism), M3 (ssg 0.0.80 to 0.0.82, only if D1 picks A or C-then-A: one read, one write) and the provenance items of M5; P2 holds M4 (ssg 0.0.83 onward: absorb the site's postbuild), the observability and docs items of M5, the rest of M6 (themes 0.0.9 to 0.0.10: claims, releases, editing), M7 (calendar-bound: authority and governance) and the two dropped packages. Every WP ID is kept in brackets; merged packages are named on the item that carries them. Each phase is shippable on its own. Owner: Sebastien Rousseau for every item.

M1 ships first because its items are small, reversible, and produce the numbers D1 and D3 need; no caller-visible API breaks, and `--timings` is additive. M2's items change where markup is injected and what ssg writes, so they ship together with the site-corpus job that proves the site still passes; output changes are deliberate and listed in the CHANGELOG. M3's single pass is the long pole: it lands behind `--pipeline=v2` with the old path intact and golden outputs compared byte for byte until v1 is deleted. In M4 each item lets sebastienrousseau.com delete a Python stage; the site's plan owns the deletion, this plan owns the ssg feature, ordered by Python retired.

### P0: Critical Fixes and Live Obligations (ssg 0.0.78, satellite releases, themes 0.0.9)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P0.1 No `_headers` unless asked for (WP-N10) | Kept | Next | Write `_headers` and `vercel-headers.json` only on `[security.headers] emit = true`; never HSTS; derive directives from referenced hosts | bankingonquantum.com removes `_headers` from `DROPPED_OUTPUTS` and its preview still loads every script and form |
| P0.2 One CSP header per path (WP-N24) | Kept | Next | No CSP on `/*` when per-path policies are written; shared headers stay on `/*` only | The test passes and `curl -sI` on draftlib.com's Workers preview shows one `content-security-policy` line |
| P0.3 The SRI check skips comments and raw text (WP-N25) | Kept | Next (reproduced on `main` at `56081ea8`, 2026-12-05) | `opening_tags` skips comments and raw-text elements, sharing the minifier's scanner | The tests pass and pain001.com scores 10/10 with the original comment wording |
| P0.4 Agent files reference only what exists (WP-N12) | Kept | Next | Agent manifests only when configured, every named URL checked, `logo_url` and favicon from config (F73) | Both tests pass |
| P0.5 Stage timer and JSON build report (WP-G2.2, merges WP-G7.1) | Kept | Next (no `--timings` or `SSG_TIMINGS` in `src/` at `d80b173`) | `--timings`, `SSG_TIMINGS_JSON`, peak RSS in `build-report.json` | The nightly Benchmarks job attaches `timings.json` and BENCHMARKS.md's per-stage table is generated from it |
| P0.6 Performance claims match a measurement or go (WP-N1, merges WP-G5.2 and WP-G8.5) | Kept | Blocked (D3) | Remove or qualify every unmeasured figure; reinstate when the nightly job writes it | `docs_accuracy` passes with every figure carrying a run id |
| P0.7 Internal artefacts stay out of the output (WP-N2) | Kept | Open (not re-checked at `d80b173`) | Caches and reports outside the publish root; `--report-dir` | No dot-path or `-report.json` in any example's output |
| P0.8 This plan lands in the repository; ROADMAP and ADR index tell the truth (WP-N3) | Kept | Next | Commit the plan as `docs/IMPLEMENTATION-PLAN.md`; ROADMAP becomes a pointer; ADR-0008 withdrawn | The plan renders in the mdBook and the ADR index test passes |
| P0.9 Benchmark flake triage (WP-N6) | Kept | Open | Read the 2026-11-28 log; fix or record the cause | 30 consecutive green nightly runs, or an issue names the cause |
| P0.10 Pin the SLSA generator by sha (WP-G3.2) | Kept | Next (`release.yml:444` at `@v2.1.0`) | Pin to the v2.1.0 commit sha | Scorecard Pinned-Dependencies 10 |
| P0.11 Pin the toolchain (WP-G6.2) | Kept | Blocked (D7) | Exact channel in `rust-toolchain.toml`, bumped by PR | The CI step passes and nightly jobs report the pinned version |
| P0.12 Every merged release branch is released (WP-F1) | Kept | Next | Release html-generator 0.0.16, metadata-gen 0.0.10, rssgen 0.0.14, langweave 0.0.5, mdx-gen 0.0.8; settle frontmatter-gen | `scripts/family-status.sh` exits 0 |
| P0.13 metadata-gen default branch green (WP-F2) | Kept | Next | Fix the dead links lychee reports | `Quality` green on `main` |
| P0.14 Scorecard on every family repository, and rssgen's alerts cleared (WP-F3) | Kept | Open | `scorecard.yml` on nine repositories; rssgen security policy, signed releases, required checks | Every repository has a score within 7 days; rssgen has at most the Code-Review alert open |
| P0.15 Family Dependabot and internal version drift (WP-F4) | Kept | Next | Fold Dependabot PRs into release branches; move ssg and staticdatagen onto current satellites | No open Dependabot PR older than 7 days; no internal drift |
| P0.16 ssg website matches the release (WP-F5) | Kept | Open | Rebuild shokunin.github.io on each ssg release | The version check passes after the 0.0.78 release |
| P0.17 Gallery claims only what gates measure (WP-T1) | Kept | Next | README states what CI verifies; matrix generated from the last gate run | The README test passes and the matrix is an artifact of `quality-gate.yml` |
| P0.18 Themes releases match the CHANGELOG (WP-T2) | Kept | Blocked (D6) | Per D6 option B, cut v0.0.9 and fold 0.0.5 to 0.0.8 into it | The tag check passes and the release has checksums for the theme archives |

### P1: Core Architecture and Performance (ssg 0.0.78 to 0.0.82, with M5 provenance alongside)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P1.1 Template plugin does no work without templates (WP-G2.6) | Kept | Partial (`after_compile` returns early when `TemplateEngine::init` yields none, `template_plugin.rs:118-126`; `before_compile` still emits sidecars, cost unmeasured) | Skip the whole plugin without `tera/` | `--timings` shows the template stage under 10 ms on the site corpus |
| P1.2 Edge headers rendered once per build (WP-G2.4) | Kept | Next (global `LazyLock<Mutex<BTreeMap>>` at `edge_headers/mod.rs:96-110`) | Per-build index; render once; delete the global `Mutex` | One `_headers` write per build and byte-identical output |
| P1.3 Fingerprint rewrite in one pass (WP-G2.3) | Kept | Open (code at `assets.rs:400-430` not re-read at `d80b173`) | One parallel `aho-corasick` pass per page | The stage reads under 1 s on the site corpus |
| P1.4 One site index; related posts from an inverted tag index (WP-G1.3) | Kept | Open (`enrich_with_related_posts` at `template_plugin.rs:319` compares all pairs) | `SiteIndex` built once and read by every site-wide writer | Golden outputs unchanged and feed stages under 1 s |
| P1.5 Nightly site-corpus job (WP-G4.1) | Kept | Next | Build sebastienrousseau.github.io with the candidate binary and run its validation suite nightly | Green on `main`, red on a branch that breaks any site gate |
| P1.6 Phase order: inject, then minify, then fingerprint and SRI, then edge headers (WP-G1.2) | Kept | Open | Reorder plugin registration; fingerprint and SRI `_csp/*` | Both tests pass; minify runs once |
| P1.7 Per-page CSP meta and `_headers` from one policy (WP-G1.5) | Kept | Open (F8) | `[security.csp]` directive template written to meta and `_headers` | Ported CSP tests pass and the site's CSP tests pass on raw output |
| P1.8 Deterministic timestamps everywhere (WP-G1.10) | Kept | Partial (15 `SOURCE_DATE_EPOCH` references in `src/` and `crates/`; `SystemTime::now()` remains at `src/lib.rs:81` and `src/plugins/sbom.rs:255`) | One `build_clock()` for every timestamp | `determinism.yml` asserts it on every example |
| P1.9 Native 404 page and `robots` front matter (WP-N4) | Kept | Open | Honour `robots:`; root `404.html` only, `noindex`, excluded from sitemaps and feeds | The gallery deletes `scripts/publish_404.py` and every theme passes |
| P1.10 One valid sitemap and one valid feed of each kind (WP-N7) | Kept | Next | Root-only, escaped, dated feeds and sitemaps; news sitemap only for news | bankingonquantum.com deletes `prune_feeds` and the nested `drop_outputs` entries |
| P1.11 Canonical URLs in every output (WP-N8) | Kept | Next | One public-URL function used by every writer; no dev origin in builds | bankingonquantum.com deletes its URL and host repairs |
| P1.12 SEO checks in the build (WP-N9) | Kept | Next | Per-page SEO lint with suffix-aware title budget (F67) | bankingonquantum.com builds with `fail = true` and deletes its H1 suffix strip |
| P1.13 Raw HTML in Markdown passes through (WP-N11) | Kept | Open (F54, Read) | Pass CommonMark HTML blocks through, still sanitised | bankingonquantum.com deletes `unwrap_code_blocks` |
| P1.14 Accessibility of generated markup (WP-N14) | Kept | Next | Class-based highlighting at 7:1, no redundant titles, `aria-current`, contrast audit; table scroll wrappers named from the table's `<caption>` or the nearest preceding heading, falling back to "Table n", so no two landmarks on a page share a name (F74) | sebastienrousseau.com deletes its colour fix and stylesheet hoist |
| P1.15 Root files, static passthrough and IndexNow (WP-N16) | Kept | Next | `[static] dirs`, rendered `robots.txt`, bare-host `CNAME`, no placeholders, IndexNow key file | The site deletes its root-file writers; Bing's IndexNow recommendation clears |
| P1.16 Audit-tool parity suite and `ssg check` (WP-N20) | Kept | Next | `examples/reference` plus Lighthouse CI, pa11y, axe-core, validators and `ssg check --site` | The job is green and required, and agrees with Ahrefs' next crawl |
| P1.17 Structured data from front matter (WP-N22) | Kept | Next | Canonical URL, real dates, types from front matter, FAQPage, canonical breadcrumbs | bankingonquantum.com deletes its JSON-LD and date code and `check_seo` passes |
| P1.18 Internal link graph check (WP-N23) | Kept | Next | Count distinct inlinks per indexable page; warn or fail below `min_inlinks` | The check runs on both sites with no errors |
| P1.19 `Page` record and in-memory pipeline (WP-G1.1, merges WP-G4.2 and WP-G4.3) | Kept | Blocked (D1) | `Page` struct, `transform_page`, one write per page behind `--pipeline=v2` | I/O and golden tests pass; site corpus under 15 s and 400 MB |
| P1.20 Accessibility audit inside the pass (WP-G2.5) | Kept | Blocked (D1) | a11y checks read the in-memory page | Identical report; stage under 2 s |
| P1.21 Memory budget (WP-G2.7) | Kept | Blocked (D1) | No `.build-tmp`; shared `Bytes`; slice of HTML files | Peak RSS under 300 MB for 7 nightly runs |
| P1.22 Streaming on the record type (WP-G2.9) | Kept | Blocked (D1) | Stream `Vec<Page>` chunks; merge site files from the index | A 100K-page corpus builds with bounded memory and a full sitemap |
| P1.23 Minify once, proved idempotent (WP-G2.10) | Kept | Partial (literal handling fixed in 0.0.67; double minification remains per F14) | Minify only in the defined phase; property test | The property test passes with 10,000 cases |
| P1.24 Incremental builds that fire (WP-G2.8) | Kept | Blocked (D3; #567 closed NOT_PLANNED) | Hash data, config and partials; invalidate by edge set | Fast path fires and one changed article rebuilds under 5 s, or D3 drops the claim |
| P1.25 Compile stage in-tree (WP-G1.4) | Kept | Blocked (D2) | Vendor the compile crates (A) or fix each shim upstream (B) | A: no staticdatagen in `cargo tree`; B: `content_stager.rs` under 500 lines |
| P1.26 Typed front-matter values reach templates (WP-N5) | Kept | Open (F34, Claimed 2026-08-11) | staticdatagen passes typed values; `{{#each}}` iterates them | A gallery theme lists tags from front matter |
| P1.27 cargo-vet ratchet (WP-G3.1) | Kept | Partial (380 to 309 between 2026-10-06 and 2026-11-29) | Audit direct dependencies first; baseline falls 20 per release | Exemptions under 200, then under 100 |
| P1.28 Replace unmaintained transitives (WP-G3.4) | Kept | Open | Replace the bincode, paste and number_prefix paths | No `IgnoredVulns`; Scorecard Vulnerabilities 10 |
| P1.29 Install smoke verifies provenance (WP-G3.11, merges WP-G6.4) | Kept | Open | Smoke validates SLSA provenance and cosign signatures per channel | The smoke fails on a tampered fixture |
| P1.30 Reproducible binaries (WP-G6.1) | Kept | Blocked (WP-G6.2) | Double build on two runners; expected sha256 per target | The double build passes on two consecutive releases |
| P1.31 crates.io dry run and package listing check (WP-G6.5) | Kept | Open | `cargo publish --dry-run` and a package-list allow-list | The job runs on release PRs |
| P1.32 Fuzz the new surfaces (WP-G3.10, merges WP-G4.4) | Kept | Open | Fuzz the CSP hasher, JSON-LD merger and block resolver | Targets run in `fuzz.yml` with corpora replayed per push |

### P2: Differentiators Backed by Research (ssg 0.0.83 onward, themes 0.0.10, calendar-bound)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P2.1 Syndication metadata and export (WP-N21) | Kept | Next | `syndication.json`, an importer feed and `ssg check --syndication` | No drift for the 14 news.bankingonquantum.com copies |
| P2.2 Layout-keyed JSON-LD (WP-G1.6) | Kept | Open (F9) | `[schema.<layout>]` graphs merged into one `@graph` | `validate_jsonld.py` passes on raw output and Rich Results passes per layout |
| P2.3 Locale subtrees from data (WP-G1.7) | Kept | Open | Render locales from `_data/i18n`, with per-locale feeds, search and sitemap | The site deletes `build_translations/` |
| P2.4 Redirects and aliases (WP-G1.8) | Kept | Open | `aliases:` and `redirects.json` produce `_redirects` 301s; stubs only on request | The site deletes `postbuild_lib/redirects.py` |
| P2.5 TOC, anchors, reading time and related posts in StaticWeaver (WP-G1.9) | Kept | Open | Expose `toc`, `reading_time` and `related` to layouts | The site deletes `inject_anchor_links_and_toc` |
| P2.6 Deployable MCP server over the corpus (WP-G1.12) | Kept | Open | Emit a static-corpus MCP server (Streamable HTTP) | The site's Worker serves it |
| P2.7 Image pipeline for Core Web Vitals (WP-N19) | Kept | Open | Dimensions, lazy loading, one LCP preload, `srcset` | The site deletes its image passes; CLS under 0.1 and LCP under 2.5 s |
| P2.8 Pagination and taxonomy landing pages (WP-N15) | Kept | Open | `[pagination]` and `[taxonomies.tags]` with noindex and ItemList | The site drops `--no-tag-pages` and its listing generators |
| P2.9 Markdown footnotes and diagrams (WP-N13) | Kept | Open (F64, Inferred) | `[markdown] footnotes` and `diagram_languages` | The site deletes `inject_footnotes` and `inject_mermaid` |
| P2.10 Discovery outputs: oEmbed, JSONL corpus, agent API (WP-N17) | Kept | Open (deferred: none of the six audit tools moves; pillar 4) | `[outputs] oembed`, `jsonl`, `agent_api` from the SiteIndex | The site deletes its three generators |
| P2.11 Pages from data collections (WP-N18) | Kept | Blocked (D14) | `[[collections]]` with `data`, `layout`, `path`, `locales` | One site generator (case studies) is replaced by a collection |
| P2.12 Plugin sandbox contract as an ADR (WP-G3.8) | Kept | Open (implementation dropped by D9) | ADR fixing the WIT contract | The ADR is merged and linked from the plugin guide |
| P2.13 Verified theme packages (WP-G6.7) | Kept | Open | Manifest and sha256 list; `ssg theme install` verifies | The gallery publishes manifests and the install test passes |
| P2.14 Structured logging through rlg (WP-G7.2) | Kept | Open | JSON logs on `SSG_LOG=json`; spans; OTLP behind a feature | Every log line parses as JSON with `plugin` and `stage` |
| P2.15 Audit reports as a versioned contract (WP-G7.3) | Kept | Open | JSON schemas for the two reports | The site reads reports through the schema |
| P2.16 Crash reports with context (WP-G7.5) | Kept | Open | Panic hook prints page, plugin and stage | The test passes |
| P2.17 Dev server health endpoint (WP-G7.6) | Kept | Open (watcher already on file events) | `GET /__ssg/health` | The test passes |
| P2.18 Architecture document around the pipeline as built (WP-G5.1) | Kept | Open | Stage diagram generated from `--timings` | `docs_accuracy` passes |
| P2.19 Theme authoring guide and generated config reference (WP-G5.3, merges WP-G5.4) | Kept | Open | `docs/guide/themes.md` and a generated `docs/reference/config.md` | Both pages are in the mdBook and the test passes |
| P2.20 Error messages with positions (WP-G5.7) | Kept | Open | Schema and CSP errors name file, key or page | The test passes |
| P2.21 CMS editing path (WP-T3) | Kept | Blocked (D4, D8) | One reference Decap or Keystatic configuration, or a README line | The Playwright test passes in `tests/responsive` |
| P2.22 Current per-theme figures for all 26 themes (WP-T4) | Kept | Open | Matrix generated from the gate run for every theme | The matrix lists 26 rows from a run within 7 days |
| P2.23 Remove the orphan CSP-contradicting script (WP-T5) | Kept | Open (Claimed; file not identified in plan 8's review) | Delete or rewrite the script and wire it in | The orphan-script test passes |
| P2.24 Gallery site tier (WP-T6) | Kept | Done (PR #27 merged 2026-11-01; `theme.toml` `tier = "site"`, `budget_kb = 96`, `transfer_budget_kb = 1024`) | Site-tier budgets read from `theme.toml` | Met |
| P2.25 A second maintainer (WP-G8.1) | Kept | Blocked (D5) | `MAINTAINERS.md`; quarterly release by the second person; required reviews | Code-Review above 0 and two people named |
| P2.26 Adoption beyond the owner's sites (WP-G8.2) | Kept | Open | `ssg init --theme`, migration guide, two case studies | The scaffold test passes; one external site in the showcase |
| P2.27 Standards participation for agent files (WP-G8.3) | Kept | Open | Contribute the `agents.txt` shape (prepared for the owner to send) | A submission URL is recorded |
| P2.28 WASM plugin runtime (WP-G3.9) | Cut | Dropped (D9; #574 closed NOT_PLANNED 2026-10-23) | None; P2.12 keeps the contract as an ADR | Not applicable |
| P2.29 PQC dual-signing of release artefacts (WP-G6.6) | Cut | Dropped (D9; #579 closed NOT_PLANNED 2026-10-23; marked optional for 10 in the October plan) | None until Sigstore's PQC support is stable | Not applicable |

### Website Post-Build Workarounds

Each row is code a site carries because ssg's output is wrong for search engines or hosts. A row is retired when ssg ships the item and the site deletes the code with its build still passing the website standard's checks. Source: bankingonquantum.github.io at `0559fd9` (branch `feat/v0.0.3`), 2026-12-02; the structured-data rows at `864fff8` (branch `feat/v0.0.4`, PR #25); the oxmllib.com rows at oxmllib.github.io `f82d008`. The gallery's `publish_404.py` is covered by P1.9; sebastienrousseau.com's stages are in the second table.

| Site Workaround | What It Repairs | Finding | Retired By |
| --- | --- | --- | --- |
| `drop_outputs`: `_headers` | A CSP that blocks the page's own hosts, plus HSTS | F46 | P0.1 (WP-N10), then P1.7 (WP-G1.5) |
| `drop_outputs`: every `news-sitemap.xml`, nested `sitemap.xml` and `rss.xml` | Invalid news sitemaps, empty per-directory sitemaps and feeds | F47, F48 | P1.10 (WP-N7) |
| `prune_feeds` | Bare `&`, empty dates, utility pages listed in RSS, Atom and JSON Feed | F49, F50, F33 | P1.10 (WP-N7), P1.9 (WP-N4) |
| `write_sitemap` | `index.html` URLs and utility pages in the sitemap | F51, F33 | P1.11 (WP-N8), P1.9 (WP-N4) |
| `fix_page_urls`, `write_llms_txt` | `index.html` links, empty `og:url` and `hreflang` | F51 | P1.11 (WP-N8) |
| `replace_dev_hosts`, `fix_feeds` | Dev server origin in production output | F52 | P1.11 (WP-N8) |
| H1 suffix strip in `fix_html`; H1s demoted by hand in 23 posts | Two H1s per page, site name in the H1 | F53 | P1.12 (WP-N9) |
| `unwrap_code_blocks` | Raw HTML shown as escaped source | F54 | P1.13 (WP-N11) |
| `mark_noindex`, `drop_not_found_dir`, `worker/notFound.js` | No `robots` front matter; 404 page answering 200 | F33, F55 | P1.9 (WP-N4) |
| `.gitignore` for `public/.ssg/` and `public/.well-known/` | Build internals and agent files that point nowhere | F12, F56 | P0.7 (WP-N2), P0.4 (WP-N12) |
| `load_pages`, `fix_structured_data` and helpers | JSON-LD with no dates, `index.html` URLs, title-run descriptions and one type for every page; breadcrumbs to redirects | F69 | P1.17 (WP-N22) |
| Per-page dates in `write_sitemap` and `_date_feed_item` | One site-wide `lastmod` and feed date | F69 | P1.17 (WP-N22) |
| `check_seo` in `regression-test.py` | No check that structured data, hreflang and sitemap dates are right | F69 | P1.17 (WP-N22)'s tests, then P1.8 (WP-G1.10) |
| Cloudflare redirect rules for retired pages instead of the meta-refresh pages ssg built | Retired URLs answering 200 | (WP-G1.8 design) | P2.4 (WP-G1.8) |
| `hreflang="x-default"` written beside the `en` alternate in `scripts/post-build.py` | No x-default alternate | F57 | P1.11 (WP-N8), P2.3 (WP-G1.7) |
| `sameAs` and `description` on the hand-written Organization in `_layouts/index.html` | No generated Organization node | F58 | P2.2 (WP-G1.6) |
| `write_clock`, `SECURITY_TXT`, `CNAME` | Site content, not a defect | none | Stays in the site |
| oxmllib.com: `ai_plugin = false` and `[agents.mcp] enabled = false` in `ssg.toml` (oxmllib.github.io `f82d008`) | Agent manifests that name a missing API description, legal page, mailbox and MCP endpoint | F56 | P0.4 (WP-N12) |
| oxmllib.com: `rm -f public/favicon.ico public/assets/logo.svg` in the Makefile; layouts link the cloudcdn.pro icons | Template favicon and logo always published from the site's own origin | F73 | P0.4 (WP-N12) |

**sebastienrousseau.com** (`origin/main` at `6defb0ee4`, 2026-12-02). The table below covers only the stages that exist because of a generator gap: 20,540 of the 37,033 build-path lines, grouped by the item that retires them. "Additions" are what each item must do beyond its current design for the site to delete the stage. Line counts are approximate where a module mixes classes. Site data (2,373 lines: language registry, profile, copy, KPI fetch, GitHub stats) and editorial generators (12,174 lines: ISO 20022 MCP hub, speaking, case studies, topics, changelog, trust, share and cite panels) stay in the site, unless D14 builds P2.11 (WP-N18).

| Item | Site Stages It Retires | Lines | Additions to the Item | Site Tests That Become ssg Acceptance Tests |
| --- | --- | --- | --- | --- |
| P2.3 (WP-G1.7) | `build_translations/` (3,329), `_romanise.py` (1,261), `regen_slug_maps`, `inject_hreflang`, `inject_lang_switcher`, `fix_lang_switcher`, `mark_untranslated_english`, `localise_listing_titles`, `locale_indexing`, `build_lang_feeds`, `build_search_ui`, `_i18n` | \~6,500 | Render each locale from `_posts/<lang>/` with string tables; take slug maps from filenames, slugifying with a built-in transliterator; emit hreflang and x-default from one translation key; put `lang` on any string that fell back to the default locale; add `[i18n] indexed = [...]` (other locales get noindex and no hreflang); add `locales:` front matter; write feeds, news sitemap and search index per locale | `test_hreflang_reciprocity`, `test_i18n_parity`, `test_lang_no_leakage`, `test_localised_titles`, `test_body_translation`, `test_slug_policy`, `test_slug_derivable`, `test_search_indexes`, `test_search_ui_parity`, `test_i18n_cross_locale_script` |
| P2.8 (WP-N15) | `build_listings.py`, `listing_common.py`, `build_tag_landings.py`, `tag_landing_render.py` | \~2,050 | See P2.8 | `test_i18n_listings`, `check_unique_titles.py` |
| P2.2 (WP-G1.6) | `schemas.py` passes (TechArticle, NewsArticle, Dataset, SoftwareSourceCode, FAQ, identity alignment), `seo.py` (`wordCount`, `about`, HowTo, `inLanguage`, `og:type`), `blogposting.py`, `decode_entities_in_jsonld`, ItemList, citations, `profile_person.py`, visible breadcrumbs | \~1,150 | `wordCount` and `inLanguage`; `citation`, plus `about` and `mentions` from front matter with a `_data` entity map; `schema_type` front matter; ItemList on every listing; Person and Organization from `_data`, including `sameAs`; every Article's `@id` equals its canonical URL; serialise through a JSON encoder, so no HTML entities; BreadcrumbList data exposed to templates | `test_structured_data`, `test_jsonld_localized`, `test_profile_built`, `validate_jsonld.py` |
| P1.10 (WP-N7) | `en_feeds.py`; `feeds.py` (escaping, URL repair, dedupe, news limits, sitemap augment and dedupe, locale splice); `prune_sitemaps`; `build_news_sitemap.py`; `backfill_permalink.py` | \~1,100 | The root feed carries the default locale only, sorted by date then slug; dedupe by canonical URL; build the sitemap after every page exists, filtered by indexability; news sitemap title at most 80 characters, at most 10 keywords; derive `permalink` from the output path; emit JSON Feed 1.1 | `test_sitemap_completeness`, `test_sitemap_indexable`, `xmllint` on every XML file |
| P1.6 (WP-G1.2) | `setup_asset_state`, `fix_sri`, `stamp_asset_fingerprints`, `asset_dedupe.py`, `hoist_body_link_stylesheets`, `inline_theme_init`, the `sw.js` precache rewrite in `build.sh` | \~400 | Content-addressed fingerprints; real SRI with one algorithm, written in the fingerprint phase; the fingerprint manifest applied to JS, CSS, webmanifest and `sw.js`; `[assets] stable_alias` and `[assets] inline`; minify every emitted JS and CSS file; stylesheet links only in `<head>` | `test_sri_integrity` |
| P1.12 (WP-N9) | `unique_meta.py`, `clean_meta_description`, `strip_duplicate_body_h1`, `finalize_seo.py` | \~560 | Descriptions from front matter, or from the first paragraph through a text extractor; titles of paginated pages carry a page label; titles and descriptions are unique across the whole site, not just per page | `check_unique_titles.py`, `test_meta_description_clean` |
| P2.5 (WP-G1.9) | `inject_anchor_links_and_toc`, `inject_article_furniture` meta bar, `inject_hero_banner` | \~570 | Expose `page.toc`, `reading_time`, `tags` (through an alias map) and `banner` with `src`, `alt`, `width` and `height` | Unique heading ids; a TOC on posts with 5 or more H2s |
| P1.4 (WP-G1.3) | `regen_homepage.py`, `inject_related_cluster`, `inject_prev_next_nav` | \~570 | `site.posts` with sort and take, `page.prev` and `page.next`, `page.related(n)` | `audit_links.py --strict-internal` (no orphans) |
| P2.4 (WP-G1.8) | `redirects.py`, `repair_stub_links`, `build_worker_assets.py` | \~460 | Internal links to an alias point at its target; aliases are never in the sitemap; a JSON redirect map for edge workers | `check_redirect_map.py`, `check_url_freeze.py` |
| P1.8 (WP-G1.10) | `backfill_news_date.py`, `sitemap_lastmod.py`, `refresh_sitemap_lastmod`, `update_last_modified_date`, `_build_clock.py` | \~420 | `last_reviewed` and `updated` front matter feed `dateModified`, each URL's `<lastmod>` and the news date | The reproducible-build job |
| P0.4 (WP-N12) | `build_llms_txt`, `build_llms_ctx_txt`, `build_llms_full_txt`, `build_ai_txt` | \~380 | `[agents] llms_full` and `ai_txt` | Every URL in `llms*.txt` resolves |
| P2.7 (WP-N19) | `stamp_image_dimensions`, `inject_lcp_preload`, `wrap_cdn_images_in_transform`, `add_responsive_srcset`, `rewrite_persisted_transforms`, `add_cloudcdn_cors`, `inject_speculation_rules` | \~350 | See P2.7 | Lighthouse CI CLS and LCP |
| P1.14 (WP-N14) | `build.sh` syntax-colour fix, `_sanitize_link_tag`, redundant-title strip, `inject_nav_active` | \~170 | See P1.14 | `test_wcag_manual_criteria` |
| P1.11 (WP-N8) | `scrub_localhost_urls`, `canonicalise_internal_links`, `canonicalise_absolute_self_links`, `normalize_canonical`, `inject_og_completeness`, `fix_social_image`, `fix_home_social_image` | \~210 | `og:image` from the front-matter banner, with dimensions; `og:locale` from the page's language; `twitter:card` from front matter | `test_canonical_consistency` |
| P1.15 (WP-N16) | `output.py` robots, CNAME, humans and security writers; `normalise_manifest_icons`; the copies in `build.sh:169-305` | \~280 | See P1.15 | `robots.txt` lists exactly the sitemaps written |
| P1.13 (WP-N11) | `fix_escaped_ssg_html.py` | \~200 | None | No `&lt;meta` text in the output |
| P1.7 (WP-G1.5) | `canonical_csp`, `inject_jsonld_hashes`, the Mermaid CSP widening | \~180 | Hash every inline script after the final DOM; generated listing pages use the same policy; `csp_extra` front matter | `test_csp_strict` |
| P0.7 (WP-N2) | `prune_duplicate_sitemaps.py` (about 7,400 stray files), the README strip, `/.meta/` URL repair | \~125 | Sitemaps only at the root and at locale roots; ignore Markdown that has no front matter | A count of `sitemap.xml` files |
| P1.9 (WP-N4) | `apply_noindex_utility_pages`, `apply_thin_noindex` | \~85 | `[seo] noindex_paginated` and `noindex_taxonomy_terms` | `test_sitemap_indexable` |
| P2.9 (WP-N13) | `inject_footnotes`, `inject_mermaid` | \~120 | See P2.9 | None at the site |
| P2.10 (WP-N17) (deferred) | `build_oembed.py`, `build_rag_corpus.py`, `build_agent_api.py`, `inject_oembed_link` | \~770 | See P2.10 | None at the site |

The orchestration modules (`postbuild.py`, 1,030 lines; `finalize_seo.py`, 78) go when their last pass goes. Five of the site's `seo_and_audit` scripts are generic site checks, and P1.16 (WP-N20) absorbs them into `ssg check`: `check_unique_titles`, `audit_links`, `validate_jsonld`, `check_redirect_map` and `check_url_freeze`, about 1,550 lines.

### Item Detail

#### P0.1. No `_headers` Unless Asked For (WP-N10)

- **Problem:** F46: the default output breaks any site whose host applies `_headers` and whose pages load anything from another origin.
- **Change:** write `_headers` and `vercel-headers.json` only when `[security.headers] emit = true`; never write `Strict-Transport-Security` (the zone or host owns it); when emitted before P1.7 (WP-G1.5) lands, derive `script-src`, `style-src`, `connect-src` and `form-action` from the hosts the pages actually reference, so the header can never be stricter than the page's meta policy.
- **Files:** `src/plugins/postprocess/edge_headers/mod.rs`, `src/core/config.rs`, `ssg.schema.json`, `docs/guide/configuration.md`.
- **Interface:** `[security.headers] emit = true`.
- **Test first:** build `examples/basic` with a page that loads a script from another origin and posts a form to another origin: no `_headers` by default, and with `emit = true` every origin the page uses appears in the matching directive; fails today.
- **Done when:** bankingonquantum.com removes `_headers` from `DROPPED_OUTPUTS` and its preview still loads every script and form.
- **Gate:** the test in `ci.yml`.
- **Breaking:** yes for sites relying on the generated `_headers`; CHANGELOG "Behaviour change" with the one-line opt-in.
- **Rollback:** default `emit` back to true.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.2. One CSP Header per Path (WP-N24)

- **Problem:** F71: the `/*` rule and each page's rule both set `Content-Security-Policy`, so every page is served two policies and the stricter, hash-free one wins.
- **Change:** the edge-headers writer leaves `Content-Security-Policy` out of the `/*` rule whenever it writes per-path policies. Every HTML page in the output gets its own rule, so none is left without a policy; non-HTML files need no CSP. Headers that do not vary by page (`X-Content-Type-Options`, `Referrer-Policy`, `Permissions-Policy`) stay on `/*`, and per-path rules never repeat them. The same rule applies to `vercel-headers.json`. No host-specific detach syntax (Cloudflare's `! Header-Name`), because Netlify and Vercel do not support it.
- **Files:** `src/plugins/postprocess/edge_headers/mod.rs`, its tests.
- **Interface:** none.
- **Test first:** build `examples/basic` with `[security.headers] emit = true`, parse `_headers`, and for every HTML page collect the rules whose pattern matches its path, splats included. Each page must get exactly one `Content-Security-Policy` and no header name twice. Do the same for `vercel-headers.json`. Fails today: every page matches two CSP lines.
- **Done when:** the test passes, and `curl -sI` on draftlib.com's Workers preview, rebuilt with the release, shows one `content-security-policy` line on `/`, `/about/` and a missing path.
- **Gate:** the test in `ci.yml`; the Mozilla HTTP Observatory row in the external audit bar.
- **Breaking:** static assets no longer get a CSP header, which has no effect on them. Record it under CHANGELOG "Behaviour change".
- **Rollback:** revert; pages go back to two policies, which is safe today.
- **Effort:** S (0.5 d) · **Depends on:** P0.1 (WP-N10; same file, ship together). P1.2 (WP-G2.4) rewrites the module, and P1.7 (WP-G1.5) later makes the per-path policy the page's meta policy · **Owner:** Sebastien Rousseau

#### P0.3. The SRI Check Skips Comments and Raw Text (WP-N25)

- **Problem:** F72.
- **Change:** `opening_tags` skips a comment from `<!--` to `-->`; it skips the contents of `script`, `style`, `textarea` and `title` up to their closing tag; it shares the minifier's `RAW_TEXT_ELEMENTS` and tag scanner (`scan_tag` in `src/plugins/plugins.rs`) rather than keeping a second scanner, so the two cannot drift.
- **Files:** `src/plugins/audit.rs`, `src/plugins/plugins.rs`, or a shared module both use.
- **Interface:** none.
- **Test first:** the two tests in the prepared issue, both seen failing on `56081ea8`: a stylesheet and a script with correct hashes after `<!-- PRISM's shared shell -->` must raise no SRI issue (today it reports "SRI mismatch for /app.js"); a wrong hash on a second script after a comment with an apostrophe must be reported (today nothing is). Add a third with `'` and `<` inside an inline script. Keep `correct_hashes_on_one_minified_line_raise_no_sri_issue` and `a_wrong_hash_after_a_correct_one_on_the_same_line_is_caught`.
- **Done when:** the tests pass, and pain001.com built with the release scores 10/10 with the original comment wording.
- **Gate:** the tests in `ci.yml`.
- **Breaking:** a page whose wrong hash was hidden behind a comment now reports a mismatch, which is the intended change. Record it under CHANGELOG "Fixed".
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.4. Agent Files Reference Only What Exists (WP-N12)

- **Problem:** F56, F73.
- **Change:** write `.well-known/ai-plugin.json` and `mcp.json` only when `[agents]` configures them. Fail the build when any URL or mail address they name is neither in the output nor declared external in config; this applies even when the site opts in, as oxmllib.com did. Take `logo_url` from `[agents] logo_url`, falling back to the site's configured icon; a `[site] favicon` URL replaces the copy of `favicon.ico` from the template directory (F73). `mcp.json` gives the version from `[agents.mcp] version`, never ssg's own, and is written only when `[agents.mcp] url` names a server that exists.
- **Files:** `src/plugins/postprocess/agentic_discovery/`.
- **Interface:** none for sites that configure agents.
- **Test first:** a build without `[agents]` writes no `.well-known/ai-plugin.json`; one that names `/openapi.yaml` without publishing it fails; with `[agents] logo_url` set to a CDN URL, the manifest names it and no `favicon.ico` is in the output unless a page links it. All three fail today.
- **Done when:** both tests pass.
- **Gate:** `ci.yml`.
- **Breaking:** sites that relied on the placeholder files lose them; CHANGELOG "Behaviour change".
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.5. Stage Timer and JSON Build Report (WP-G2.2, Merges WP-G7.1)

- **Problem:** F2: the 66.4 s breakdown comes from timestamped log lines on one machine on 2026-10-06; nothing in the build reports per-stage cost, so no change can show its effect.
- **Change:** `--timings` prints one line per plugin with wall time, bytes read and written and pages touched; `SSG_TIMINGS_JSON=path` writes it; `build-report.json` adds peak RSS (from `/proc/self/status` or `getrusage`) and is excluded from publish by default. Merges G7.1 (build report) into this item.
- **Files:** `src/core/pipeline.rs`, `src/plugins/plugin.rs`, `src/cmd/` (CLI flag), `ssg.schema.json`, `docs/guide/cli.md`.
- **Interface:** new CLI flag and environment variable.

```text
ssg build --timings
SSG_TIMINGS_JSON=target/timings.json ssg build
```

- **Test first:** `tests/timings.rs` builds `examples/basic` with `--timings` and asserts one JSON record per registered plugin with non-negative `wall_ms`; fails today because the flag does not exist.
- **Done when:** the nightly Benchmarks job attaches `timings.json` for `examples/*`, and BENCHMARKS.md's per-stage table is generated from it.
- **Gate:** `tests/timings.rs` in `ci.yml`; `docs_accuracy` covers the generated table.
- **Breaking:** none.
- **Rollback:** revert the PR; no data or users affected.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.6. Performance Claims Match a Measurement or Go (WP-N1, Merges WP-G5.2 and WP-G8.5)

- **Problem:** F3: README and BENCHMARKS.md carry figures from v0.0.58 and a 10K-page claim nothing measures; the ticket that would measure them is closed.
- **Change:** remove or qualify every unmeasured figure in README.md, BENCHMARKS.md, the crate docs and shokunin.github.io; reinstate each only when the nightly job writes it (P1.5, WP-G4.1). Folds G5.2 (BENCHMARKS.md generated, never typed) and G8.5 (nightly numbers as the public claim) into this item.
- **Files:** `README.md`, `BENCHMARKS.md`, `src/lib.rs` docs, `tests/docs_accuracy.rs`.
- **Interface:** none.
- **Test first:** extend `docs_accuracy` to fail on any figure in BENCHMARKS.md's Current table that lacks a run id and date written by the job; fails today.
- **Done when:** `docs_accuracy` passes with every figure carrying a run id.
- **Gate:** `tests/docs_accuracy.rs`.
- **Breaking:** none.
- **Rollback:** revert the doc change.
- **Effort:** S (1 d) · **Depends on:** D3 · **Owner:** Sebastien Rousseau

#### P0.7. Internal Artefacts Stay Out of the Output (WP-N2)

- **Problem:** F12.
- **Change:** write `.meta/`, plugin caches and reports to a build directory outside the publish root, or delete them before the final write; keep reports behind `--report-dir`.
- **Files:** `src/core/pipeline.rs`, `src/plugins/template_plugin.rs`, `src/plugins/accessibility.rs`, the audit module.
- **Interface:** new `--report-dir <path>` flag (default `target/ssg-reports/`).
- **Test first:** build `examples/basic` and assert no path under the output begins with `.` or ends in `-report.json`; fails today if F12 holds.
- **Done when:** the test passes on every example.
- **Gate:** the test in `ci.yml`.
- **Breaking:** yes for anyone reading reports from the output root; record the move in `DEPRECATIONS.md` and CHANGELOG under "Behaviour change".
- **Rollback:** revert; reports return to the output root.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.8. This Plan Lands in the Repository; ROADMAP and ADR Index Tell the Truth (WP-N3)

- **Problem:** F24.
- **Change:** commit this plan as `docs/IMPLEMENTATION-PLAN.md`; reduce `ROADMAP.md` to a pointer plus the strategic thesis; mark ADR-0008 withdrawn with the #571 reason.
- **Files:** `docs/IMPLEMENTATION-PLAN.md`, `ROADMAP.md`, `docs/adr/README.md`, `docs/SUMMARY.md`.
- **Interface:** none.
- **Test first:** a docs test that every ADR row links an existing file or says "withdrawn"; fails today on ADR-0008.
- **Done when:** the plan renders in the mdBook and the test passes.
- **Gate:** `📚 Document` workflow.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.9. Benchmark Flake Triage (WP-N6)

- **Problem:** F39.
- **Change:** read the 2026-11-28 log; fix the cause or record it; failing runs write the failing bench and the runner to the job summary.
- **Files:** `.github/workflows/benchmarks.yml`.
- **Interface:** none.
- **Test first:** reproduce the failure from the logged inputs before changing anything.
- **Done when:** 30 consecutive nightly runs green, or an issue names the cause.
- **Gate:** the nightly job.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.10. Pin the SLSA Generator by Sha (WP-G3.2)

- **Problem:** F20.
- **Change:** pin to the commit sha of v2.1.0 with a version comment; Dependabot keeps it current.
- **Files:** `.github/workflows/release.yml`.
- **Interface:** none.
- **Test first:** Scorecard Pinned-Dependencies reads 9 today; the zizmor or pinact check in CI fails on a tag reference.
- **Done when:** Scorecard Pinned-Dependencies 10.
- **Gate:** `scorecard.yml`.
- **Breaking:** none.
- **Rollback:** revert one line.
- **Effort:** S (0.1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.11. Pin the Toolchain (WP-G6.2)

- **Problem:** F19.
- **Change:** `channel = "1.<current stable>.0"` in `rust-toolchain.toml`, bumped by PR; MSRV 1.89.0 leg unchanged.
- **Files:** `rust-toolchain.toml`, `.github/dependabot.yml` or a scheduled bump workflow.
- **Interface:** none.
- **Test first:** a CI step that fails when `rust-toolchain.toml` names a channel without a patch version; fails today.
- **Done when:** the step passes and the nightly jobs report the pinned version.
- **Gate:** the CI step.
- **Breaking:** contributors need that toolchain installed (rustup does it automatically).
- **Rollback:** set the channel back to `stable`.
- **Effort:** S (0.5 d) · **Depends on:** D7 · **Owner:** Sebastien Rousseau

#### P0.12. Every Merged Release Branch Is Released (WP-F1)

- **Problem:** F25.
- **Change:** release html-generator 0.0.16, metadata-gen 0.0.10 (after P0.13 and PR #163), rssgen 0.0.14 (PR #87), langweave 0.0.5, mdx-gen 0.0.8; publish frontmatter-gen's missing crates.io versions or yank the GitHub releases that were never published, and settle PR #76; release notes in the shared format. Then bump ssg and staticdatagen onto them (P0.15).
- **Files:** each satellite's `Cargo.toml`, `CHANGELOG.md`, release workflow.
- **Interface:** new crate versions; semver-checks decides whether any is breaking.
- **Test first:** a family script `scripts/family-status.sh` (in the standards repository) that lists, per repository, the newest merged `feat/v*` branch, the newest tag and the crates.io version, and exits non-zero on any mismatch; it fails today on six repositories.
- **Done when:** the script exits 0.
- **Gate:** the script as a weekly scheduled job.
- **Breaking:** per crate, as cargo-semver-checks reports.
- **Rollback:** yank a bad version on crates.io; tags stay.
- **Effort:** M (2 d) · **Depends on:** P0.13 (WP-F2) · **Owner:** Sebastien Rousseau

#### P0.13. Metadata-gen Default Branch Green (WP-F2)

- **Problem:** F26.
- **Change:** fix or replace the dead links lychee reports; if a link is flaky, add a scoped exclusion with its reason, never a blanket one.
- **Files:** metadata-gen docs and README; `lychee.toml`.
- **Interface:** none.
- **Test first:** rerun `links (lychee)` and record the failing URLs.
- **Done when:** `Quality` green on `main`.
- **Gate:** `Quality` workflow.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (0.25 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.14. Scorecard on Every Family Repository, and Rssgen's Alerts Cleared (WP-F3)

- **Problem:** F27, F30.
- **Change:** add `scorecard.yml` (publishing results) to the nine unscored repositories and re-run http-handle's; in rssgen add `SECURITY.md`, signed releases, required checks, and a CII Best Practices entry, which closes four of the five alerts; Code-Review waits on D5.
- **Files:** `.github/workflows/scorecard.yml`, `SECURITY.md` per repository; repository settings.
- **Interface:** none.
- **Test first:** api.securityscorecards.dev returns no result for nine repositories today.
- **Done when:** every repository returns a score dated within 7 days and rssgen has at most the Code-Review alert open.
- **Gate:** the weekly Scorecard run per repository.
- **Breaking:** none.
- **Rollback:** remove the workflow.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.15. Family Dependabot and Internal Version Drift (WP-F4)

- **Problem:** F28, F29.
- **Change:** fold each open Dependabot PR into its repository's next release branch with cargo-vet records, merge once green and close the PR; move ssg to staticdatagen 0.0.33 and frontmatter-gen current, staticdatagen to staticweaver 0.0.10.
- **Files:** `Cargo.toml`, `Cargo.lock`, `supply-chain/` in each repository.
- **Interface:** none expected; semver-checks confirms.
- **Test first:** `cargo outdated --root-deps-only` lists the family crates behind today.
- **Done when:** no open Dependabot PR older than 7 days in scope, and the family script reports no internal drift.
- **Gate:** the weekly family job from P0.12.
- **Breaking:** none expected.
- **Rollback:** revert the bump.
- **Effort:** S (1 d) · **Depends on:** P0.12 (WP-F1) · **Owner:** Sebastien Rousseau

#### P0.16. Ssg Website Matches the Release (WP-F5)

- **Problem:** F43.
- **Change:** rebuild shokunin.github.io on each ssg release from a workflow triggered by the release; its version, feature and figure text comes from ssg's generated files.
- **Files:** shokunin.github.io `.github/workflows/`, content pages.
- **Interface:** none.
- **Test first:** a check that the site's stated version equals the latest ssg tag; fails if it lags.
- **Done when:** the check passes after the 0.0.78 release.
- **Gate:** the check in the site's deploy workflow.
- **Breaking:** none.
- **Rollback:** revert the workflow.
- **Effort:** S (0.5 d) · **Depends on:** P0.6 (WP-N1) · **Owner:** Sebastien Rousseau

#### P0.17. Gallery Claims Only What Gates Measure (WP-T1)

- **Problem:** F31.
- **Change:** README states "WCAG 2.2 AA verified in CI, AAA colour contrast and target size gated", names the manual AAA criteria not claimed, and replaces fixed scores with a link to the matrix generated from the last gate run.
- **Files:** ssg-themes `README.md`, `scripts/a11y_report.py` (matrix output).
- **Interface:** none.
- **Test first:** a README test that fails on "100%" next to "AAA" or "Lighthouse"; fails today at `README.md:33`.
- **Done when:** the test passes and the matrix page is an artifact of `quality-gate.yml`.
- **Gate:** `quality-gate.yml`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.18. Themes Releases Match the CHANGELOG (WP-T2)

- **Problem:** F32.
- **Change:** per D6 option B: cut v0.0.9 from `main` (title `SSG Themes 0.0.9` per the release invariant), mark 0.0.5 to 0.0.8 as folded into it, set `VERSION` to 0.0.9, and add a check that the CHANGELOG's newest dated version has a tag.
- **Files:** `CHANGELOG.md`, `VERSION`, release workflow.
- **Interface:** none.
- **Test first:** the check fails today (newest dated version 0.0.6 has no tag).
- **Done when:** the check passes and the release page has checksums for the theme archives.
- **Gate:** the check in `build.yml`.
- **Breaking:** none.
- **Rollback:** delete the release (tags stay).
- **Effort:** S (0.5 d) · **Depends on:** D6 · **Owner:** Sebastien Rousseau

#### P1.1. Template Plugin Does No Work Without Templates (WP-G2.6)

- **Problem:** F13: 5.5 s on the site before concluding there is no `tera/` directory (2026-10-06).
- **Change:** check for `<template_dir>/tera` before emitting sidecars in `before_compile`; skip the whole plugin when absent.
- **Files:** `src/plugins/template_plugin.rs`.
- **Interface:** none.
- **Test first:** a test that builds a site without `tera/` and asserts no `.meta/` sidecar is written and the stage reports under 10 ms through P0.5; fails today because sidecars are written.
- **Done when:** `--timings` on the site corpus shows the template stage under 10 ms.
- **Gate:** the new test in `ci.yml`.
- **Breaking:** none for sites without MiniJinja templates; sites with `tera/` unchanged.
- **Rollback:** revert; no users affected.
- **Effort:** S (0.5 d) · **Depends on:** P0.5 (WP-G2.2) · **Owner:** Sebastien Rousseau

#### P1.2. Edge Headers Rendered Once per Build (WP-G2.4)

- **Problem:** F5: O(pages squared) writes and a lock that serialises the parallel pass.
- **Change:** collect per-page hashes into a per-build index during the pass; render `_headers` and `vercel-headers.json` once at the end; delete the global `Mutex`.
- **Files:** `src/plugins/postprocess/edge_headers/mod.rs`, `src/core/pipeline.rs`.
- **Interface:** none (output files unchanged byte for byte).
- **Test first:** a test that counts writes of `_headers` during a 500-page build and asserts exactly one; fails today (one per page with inline blocks).
- **Done when:** the write-count test passes and `_headers` is byte-identical to 0.0.77's on `examples/*`.
- **Gate:** the test plus golden outputs in `ci.yml`.
- **Breaking:** none.
- **Rollback:** revert; output identical either way.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.3. Fingerprint Rewrite in One Pass (WP-G2.3)

- **Problem:** F7: three full-document replaces per asset per page, 12.5 s on the site.
- **Change:** one `aho-corasick` pass per page over a map of old to new names, run in parallel.
- **Files:** `src/plugins/assets.rs`, `Cargo.toml` (`aho-corasick` is already transitive; make it direct and vet it).
- **Interface:** none.
- **Test first:** a property test that the new rewrite equals the old on 1,000 generated pages, plus a timing test on 500 pages asserting under 1 s; the timing test fails today.
- **Done when:** the stage reads under 1 s on the site corpus through P0.5.
- **Gate:** the property test in `ci.yml`; the stage figure in the nightly job.
- **Breaking:** none.
- **Rollback:** revert; output identical.
- **Effort:** S (2 d) · **Depends on:** P0.5 (WP-G2.2) · **Owner:** Sebastien Rousseau

#### P1.4. One Site Index; Related Posts From an Inverted Tag Index (WP-G1.3)

- **Problem:** F6, and each feed re-reads every sidecar (7.1 s for sitemaps and feeds, 4.9 s for llms.txt and the agent API on 2026-10-06).
- **Change:** `SiteIndex { pages: Vec<PageMeta>, by_tag, by_locale, by_translation_key }` built once after compile; sitemap, news sitemap, RSS, Atom, JSON feed, manifest, agent API, search, taxonomy, pagination, related posts and the i18n matrix read it; related posts become a tag-overlap score from `by_tag`.
- **Files:** `src/core/` (new `site_index.rs`), `src/plugins/template_plugin.rs`, the feed and sitemap plugins, `src/plugins/postprocess/agentic_discovery/`.
- **Interface:** internal; plugins receive `&SiteIndex` in `PluginContext`.
- **Test first:** related-posts output on `examples/*` equals today's (golden), and `read_meta_sidecars` has no callers (a grep test); the grep test fails today.
- **Done when:** golden outputs unchanged and the feed stages fall below 1 s on the site corpus.
- **Gate:** golden tests and the grep test in `ci.yml`.
- **Breaking:** none for output; third-party plugins that read sidecars keep working until P1.19 (WP-G1.1).
- **Rollback:** revert; output identical.
- **Effort:** M (5 d) · **Depends on:** P0.5 (WP-G2.2) · **Owner:** Sebastien Rousseau

#### P1.5. Nightly Site-Corpus Job (WP-G4.1)

- **Problem:** F38; also the only route to real figures for P0.6 (WP-N1).
- **Change:** a nightly workflow checks out sebastienrousseau.github.io at a pinned sha, builds it with the candidate binary, runs the site's `tests/validation/*.py` against the output, and publishes timings and peak memory into BENCHMARKS.md.
- **Files:** `.github/workflows/site-corpus.yml` (new), `scripts/site-corpus.sh`.
- **Interface:** none.
- **Test first:** run the job against v0.0.66 and confirm it reports the 0.0.63-era failures or the 60 s plugin cost; it must be seen red once on a seeded break.
- **Done when:** the job is green on `main` and red on a branch that breaks any site gate.
- **Gate:** the job itself, required for release PRs.
- **Breaking:** none.
- **Rollback:** disable the workflow.
- **Effort:** M (2 d) · **Depends on:** P0.5 (WP-G2.2) · **Owner:** Sebastien Rousseau

#### P1.6. Phase Order: Inject, Then Minify, Then Fingerprint and SRI, Then Edge Headers (WP-G1.2)

- **Problem:** F4, F14.
- **Change:** registration order in `pipeline.rs` becomes inject (html-fix, highlight, SEO, JSON-LD, canonical, i18n, CSP), then minify once, then fingerprint plus SRI (including `_csp/*`), then edge headers from the final bytes.
- **Files:** `src/core/pipeline.rs`, `src/plugins/assets.rs`, `src/plugins/minify*.rs`, `src/plugins/csp.rs`.
- **Interface:** plugin ordering is documented in `docs/guide/plugin-api.md`.
- **Test first:** a test that every `_csp/*` file has a content hash in its name and an `integrity` attribute where referenced; fails today if F4 holds. Keep the #790 regression test.
- **Done when:** both tests pass; `tests/element_presence.rs` unchanged; minify runs once (a counter test).
- **Gate:** the tests in `ci.yml`; P1.5 (WP-G4.1).
- **Breaking:** output bytes change (hashed `_csp/` names); CHANGELOG "Behaviour change".
- **Rollback:** revert; the site's own fingerprint pass still covers it.
- **Effort:** M (3 d) · **Depends on:** P1.4 (WP-G1.3) · **Owner:** Sebastien Rousseau

#### P1.7. Per-Page CSP Meta and `_headers` From One Policy (WP-G1.5)

- **Problem:** F8: the site's `postbuild_assets.py` and `csp.py` exist because ssg never calls `inject_csp_meta`.
- **Change:** `[security.csp]` in `ssg.toml` holds a directive template; after injection, the pass hashes each inline block and writes the meta (`page_policy()` and `inject_csp_meta()`, `csp.rs:246`, `:917`) and the same policy into `_headers`.
- **Files:** `src/plugins/csp.rs`, `src/core/config.rs`, `ssg.schema.json`, `docs/guide/configuration.md`.
- **Interface:** a `[security.csp]` table.

```text
[security.csp]
default-src = ["'self'"]
script-src = ["'self'", "{hashes}"]
style-src = ["'self'", "{hashes}"]
meta = true
headers = true
```

- **Test first:** port the site's `test_csp_strict.py` and `test_sri_integrity.py` assertions into `tests/csp_policy.rs` against `examples/*`; they fail today because no meta is written.
- **Done when:** the ported tests pass and the site-corpus job shows the site's own CSP tests passing on raw ssg output.
- **Gate:** `tests/csp_policy.rs`; P1.5 (WP-G4.1).
- **Breaking:** none by default (`meta = false` until the key is set).
- **Rollback:** unset the table; the site keeps its Python pass until it retires it.
- **Effort:** M (4 d) · **Depends on:** P1.6 (WP-G1.2) · **Owner:** Sebastien Rousseau

#### P1.8. Deterministic Timestamps Everywhere (WP-G1.10)

- **Problem:** F11.
- **Change:** every timestamp goes through one `build_clock()` that reads `SOURCE_DATE_EPOCH`; the news sitemap and feeds use it.
- **Files:** `src/lib.rs`, `src/plugins/sbom.rs`, the feed and sitemap plugins (and staticdatagen's news sitemap if it stamps there).
- **Interface:** none.
- **Test first:** two builds of `examples/blog` 61 s apart with `SOURCE_DATE_EPOCH` set must be byte-identical including `news-sitemap.xml`; fails today if F11 holds.
- **Done when:** `determinism.yml` asserts it on every example.
- **Gate:** `determinism.yml`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.9. Native 404 Page and `robots` Front Matter (WP-N4)

- **Problem:** F33.
- **Change:** honour `robots:` front matter as a meta tag; render `content/404.md` to the root `404.html` only, never `404/index.html` (a directory page answers 200 and Google reports it as a soft 404, F55), with no canonical, `og:url` or `hreflang` of its own and `noindex` by default; exclude pages with `robots: noindex` from sitemaps, feeds, `llms.txt` and the agent API. Document per host how `/404` itself is answered: static asset hosts serve `404.html` at `/404` with 200, so the Workers template ships the four-line script bankingonquantum.com uses (`assets.run_worker_first` for `/404` and `/404/`).
- **Files:** staticdatagen (front-matter to meta), ssg sitemap and feed plugins, `docs/guide/seo.md`.
- **Interface:** front matter `robots: "noindex, follow"`.
- **Test first:** build a site with `content/404.md` and assert `404.html` exists, carries `noindex` and no canonical, `404/index.html` does not exist, and the page is absent from `sitemap.xml`, `rss.xml`, `atom.xml` and `feed.json`; fails today.
- **Done when:** the gallery deletes `scripts/publish_404.py` and every theme still passes its gates.
- **Gate:** the test in ssg's `ci.yml`; the gallery's `quality-gate.yml`.
- **Breaking:** a page that set `robots` and expected it ignored now gets the meta; CHANGELOG "Behaviour change".
- **Rollback:** revert; the gallery script returns.
- **Effort:** S (1.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.10. One Valid Sitemap and One Valid Feed of Each Kind (WP-N7)

- **Problem:** F47, F48, F49, F50.
- **Change:** write `sitemap.xml`, `rss.xml`, `atom.xml` and `feed.json` once, at the output root, through an XML writer that escapes text (no string concatenation); take each item's dates from front matter (`date`, `last_modified`), falling back to `build_clock()` (P1.8); list only pages that are indexable (P1.9); write `news-sitemap.xml` only for pages whose front matter marks them as news and that were published within the last 48 hours, and never for ordinary pages.
- **Files:** rss-gen and sitemap-gen (satellites), ssg's feed and sitemap plugins, staticdatagen's per-directory writers.
- **Interface:** front matter `news: true`; no new config.
- **Test first:** build `examples/blog` and assert one file of each kind in the whole output tree, each parsing as XML (or JSON) and validating against the sitemap XSD, RSS 2.0, RFC 4287 and JSON Feed 1.1; a title containing `&` and a page with only a front-matter date included; fails today on all four counts.
- **Done when:** bankingonquantum.com deletes `prune_feeds` and the nested entries of `drop_outputs`.
- **Gate:** the test in `ci.yml`; P1.5 (WP-G4.1).
- **Breaking:** per-directory feeds and sitemaps disappear; CHANGELOG "Behaviour change".
- **Rollback:** revert the satellite releases.
- **Effort:** M (3 d) · **Depends on:** P1.9 (WP-N4), P1.8 (WP-G1.10) · **Owner:** Sebastien Rousseau

#### P1.11. Canonical URLs in Every Output (WP-N8)

- **Problem:** F51, F52.
- **Change:** one function gives a page's public URL (`base_url` plus its directory, trailing slash) and every writer uses it: canonical, `og:url`, `hreflang`, internal links to pages, sitemap, feeds, `llms.txt`, the agent API. `ssg build` never writes the dev server origin; `ssg serve` rewrites at serve time instead.
- **Files:** `src/core/` (new `urls.rs`), html-generator link rewriting, the SEO, feed, sitemap and agents plugins, `src/server/`.
- **Interface:** none.
- **Test first:** after `ssg build` on every example, no output file contains `127.0.0.1`, `localhost` or `/index.html"`, and every `og:url` equals its page's canonical; fails today.
- **Done when:** bankingonquantum.com deletes `replace_dev_hosts`, `fix_feeds`, `fix_page_urls` and its own `write_sitemap` and `write_llms_txt`.
- **Gate:** the test in `ci.yml`; P1.5 (WP-G4.1).
- **Breaking:** internal links change from `/x/index.html` to `/x/`; hosts that cannot serve a directory index need `[urls] pretty = false`.
- **Rollback:** `pretty = false`.
- **Effort:** S (1.5 d) · **Depends on:** P1.4 (WP-G1.3) · **Owner:** Sebastien Rousseau

#### P1.12. SEO Checks in the Build (WP-N9)

- **Problem:** F53: the website standard's on-page rules are checked by a script outside ssg, after the fact.
- **Change:** the quality gate reports, per page: H1 count other than one, `<title>` over 60 characters, description outside 110 to 160 characters or shared with another page, a missing or non-self canonical on an indexable page, a link to `index.html`, a broken internal link, an image without `alt`; `[seo.lint] fail = true` turns the report into a build failure. A Markdown `#` heading under a layout that renders the title is demoted to H2, and the title suffix goes only into `<title>`. Rules added in plan 4 (F67): the title budget is measured on the served `<title>`, suffix included; when the page title plus `title_suffix` exceeds `title_max`, ssg uses `seo_title` if it is set, and otherwise drops the suffix; it never truncates. `seo_description` overrides the generated description; a generated description is never the title or a TL;DR run into the body, and it is cut at a sentence or clause boundary inside the range, or the page is reported. The same title and description feed `og:title`, `og:description`, JSON-LD `headline` and `description`, and P2.1's syndication export, so every copy shows the text the lint approved.
- **Files:** the audit module, `src/plugins/seo/`, `ssg.schema.json`, `docs/guide/seo.md`.
- **Interface:** `[seo.lint] fail = true`, `title_max = 60`, `description = [110, 160]`; `[seo] title_suffix = " | Site Name"`; front matter `seo_title` and `seo_description`.
- **Test first:** fixtures with two H1s, a 70-character title and a duplicate description each produce one named finding, and the build fails with `fail = true`; fails today.
- **Done when:** bankingonquantum.com builds with `fail = true` and deletes its H1 suffix strip.
- **Gate:** the test in `ci.yml`.
- **Breaking:** none by default (report only); heading demotion changes markup for pages that had two H1s, CHANGELOG "Behaviour change".
- **Rollback:** `fail = false`.
- **Effort:** S (2 d) · **Depends on:** P1.11 (WP-N8) · **Owner:** Sebastien Rousseau

#### P1.13. Raw HTML in Markdown Passes Through (WP-N11)

- **Problem:** F54.
- **Change:** reproduce on a minimal page first; then pass CommonMark HTML blocks through unescaped (they are still sanitised by ammonia and hashed for CSP), and wrap only fenced or indented code in `<pre><code>`.
- **Files:** mdx-gen or html-generator (wherever the reproduction points), `tests/`.
- **Interface:** none.
- **Test first:** a page with a `<details>` block renders a `<details>` element, not `&lt;details`; record whether it fails on 0.0.77 before changing anything.
- **Done when:** bankingonquantum.com deletes `unwrap_code_blocks` and its visible text is unchanged.
- **Gate:** golden test.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.14. Accessibility of Generated Markup (WP-N14)

- **Problem:** F61.
- **Change:** `[highlight] mode = "classes"` emits CSS classes instead of inline styles, with a bundled theme at 7:1 in both colour schemes; a link's `title` is dropped when it equals the link text; stylesheet links go only into `<head>`, with no duplicate attributes; `page.url` and `is_active(url)` reach templates, so themes can set `aria-current="page"`; the a11y audit fails on any inline colour pair below the configured ratio.
- **Files:** the highlight plugin, html-generator, `crates/ssg-a11y/`, staticweaver.
- **Interface:** `[highlight] mode = "classes"`; `[a11y] contrast = "AAA"`.
- **Test first:** a page with a code block, a link with identical title and text (e.g. text `t`, URL `u`, title `t`) and a nav. Expected: no inline colour below 7:1, no `title` equal to its link text, exactly one `aria-current` in each nav, and 0 errors from pa11y WCAG2AAA and axe-core. It fails today.
- **Done when:** sebastienrousseau.com deletes the colour fix at `build.sh:389-426` and the `html_passes` stylesheet hoist.
- **Gate:** the test in `ci.yml`; P1.16 (WP-N20).
- **Breaking:** highlight markup moves from inline styles to classes, so themes need the stylesheet. Record it under CHANGELOG "Behaviour change".
- **Rollback:** `mode = "inline"`.
- **Effort:** M (3 d) · **Depends on:** P1.26 (WP-N5) · **Owner:** Sebastien Rousseau

#### P1.15. Root Files, Static Passthrough and IndexNow (WP-N16)

- **Problem:** F63.
- **Change:** `[static] dirs` are copied verbatim, subject to the P0.7 exclusions; `robots.txt` is rendered from `_data/robots.toml` (per-agent groups), plus one `Sitemap:` line for each sitemap actually written; `CNAME` holds the bare host from `base_url`; `humans.txt` and `security.txt` pass through from the source, or are not written at all, never as empty placeholders; manifest icons come from config; `[indexnow] key` writes `/<key>.txt`, and `docs/guide/deploy.md` gives the deploy step that pings IndexNow. The build itself makes no network call.
- **Files:** new `src/plugins/static_files.rs`, the robots plugin, `ssg.schema.json`, `docs/guide/deploy.md`.
- **Interface:** `[static] dirs = ["fonts", ".well-known"]`; `[indexnow] key = "..."`.
- **Test first:** `robots.txt` names exactly the sitemap files present; `CNAME` matches `^[a-z0-9.-]+\n$`; no zero-byte `.txt` at the root; the key file exists when configured. It fails today.
- **Done when:** sebastienrousseau.com deletes its root-file writers and the copies in `build.sh`; bankingonquantum.com's deploy workflow pings IndexNow; Bing's IndexNow recommendation clears.
- **Gate:** the test in `ci.yml`.
- **Breaking:** the placeholder `humans.txt` and `security.txt` disappear; CHANGELOG "Behaviour change".
- **Rollback:** revert.
- **Effort:** S (1.5 d) · **Depends on:** P0.7 (WP-N2) · **Owner:** Sebastien Rousseau

#### P1.16. Audit-Tool Parity Suite and `ssg check` (WP-N20)

- **Problem:** the six external tools only see a site after it is deployed, and F59 shows what reaches them. No ssg gate reproduces their checks.
- **Change:** `examples/reference` exercises every feature the two sites use: each layout, a second locale, feeds, a paginated listing, tags, images, code blocks, a form, a 404 page and a redirect. On its output, CI runs Lighthouse CI on mobile and desktop, asserting 100 in all four categories; pa11y (WCAG2AAA) and axe-core on every page; `xmllint` against the sitemap XSD, plus the feed validators; schema.org validation of the JSON-LD; and `ssg check --site`, a crawler that reproduces the Ahrefs and Bing checks markup controls (duplicate titles and descriptions, orphans, canonicals without incoming links, sitemap against canonical, hreflang reciprocity and x-default, redirect chains, multiple H1s, broken links). `ssg check` absorbs the generic `seo_and_audit` scripts listed in the second workaround table.
- **Files:** `examples/reference/`, `src/cmd/check.rs`, `.github/workflows/audit-parity.yml`, `lighthouserc.json`.
- **Interface:** `ssg check --site public/ --fail-on warning`.
- **Test first:** seed each check's defect into the reference site and see the job go red; then see it green on the clean site.
- **Done when:** the job is green on `main` and required for release PRs, and `ssg check` on bankingonquantum.com's live `docs/` agrees with Ahrefs' next crawl.
- **Gate:** `audit-parity.yml`.
- **Breaking:** none.
- **Rollback:** make the job advisory.
- **Effort:** M (4 d) · **Depends on:** P1.5 (WP-G4.1) · **Owner:** Sebastien Rousseau

#### P1.17. Structured Data From Front Matter (WP-N22)

- **Problem:** F69. Search engines read a page's type and dates from its JSON-LD, and ssg writes neither correctly. bankingonquantum.com rewrites every page's JSON-LD in about 150 lines of post-build Python.
- **Change:** the page node takes its URL from P1.11's canonical form and its description from front matter, never the title run into the body. `datePublished` comes from front matter `date`; `dateModified` comes from `last_modified` if set, otherwise, with `[seo] dates = "git"`, from the last commit of the source and its layout, and is never earlier than `datePublished`. Front matter `schema_type` sets the type; an Article gets `headline` (110 characters at most, no site suffix), `image` from `og:image`, `publisher` and `mainEntityOfPage`. An FAQPage is built from a `faq:` front-matter list, or from the page's `<details>` question markup, each answer being the visible text. Breadcrumb items use canonical URLs and the target page's title. The sitemap `lastmod` and the RSS, Atom and JSON Feed dates use the same per-page dates (P1.10). Every head tag the layout would otherwise hard-code (`hreflang` `en` and `x-default`, canonical) comes from one helper, so no layout can miss a fix.
- **Files:** `src/plugins/seo/jsonld.rs`, `src/plugins/seo/dates.rs`, the sitemap and feed writers, `ssg.schema.json`, `docs/guide/seo.md`.
- **Interface:** front matter `schema_type`, `last_modified` and `faq`; `[seo] dates = "front-matter"` or `"git"`.
- **Test first:** port bankingonquantum.com's `check_seo` as a test fixture. It must report the errors on today's output (missing dates, `index.html` URLs, WebPage where Article or FAQPage is due, slash-less breadcrumbs, and a sitemap date that differs from the page's), and pass once the change lands.
- **Done when:** bankingonquantum.com deletes `load_pages`, `fix_structured_data` and the per-page date code from post-build, and its `check_seo` still passes. The Rich Results Test is clean on `/`, `/faqs/` and `/fintech/`, and Ahrefs reports no schema or date issue.
- **Gate:** the fixture test in `ci.yml`; the structured-data row in the external audit bar.
- **Breaking:** JSON-LD output changes for every page; sites that patch it in post-build must drop the patch.
- **Rollback:** `[seo] jsonld = "legacy"` for one release.
- **Effort:** M (3 d) · **Depends on:** P1.11 (WP-N8), P1.10 (WP-N7), P1.12 (WP-N9) · **Owner:** Sebastien Rousseau

#### P1.18. Internal Link Graph Check (WP-N23)

- **Problem:** F70. Weakly linked pages are found only by an external crawl after they are live.
- **Change:** the build counts, for each indexable page, the distinct indexable pages that link to it, ignoring the shared navigation and footer. It reports any page below `[seo.lint] min_inlinks` (default 2) and any orphan, as a warning, or as an error with `fail = true`.
- **Files:** `src/plugins/seo/links.rs`, `docs/guide/seo.md`.
- **Interface:** not stated in the previous plan (the change names `[seo.lint] min_inlinks`).
- **Test first:** a fixture where one page is linked only from the homepage fails with `min_inlinks = 2`, and passes once a sibling links to it. Fails today, because no check exists.
- **Done when:** the check runs on bankingonquantum.com and sebastienrousseau.com with no errors.
- **Gate:** not stated in the previous plan; to be filled in the accuracy pass.
- **Breaking:** not stated in the previous plan.
- **Rollback:** not stated in the previous plan.
- **Effort:** S (1 d) · **Depends on:** P1.12 (WP-N9) · **Owner:** Sebastien Rousseau

#### P1.19. `Page` Record and In-Memory Pipeline (WP-G1.1, Merges WP-G4.2 and WP-G4.3)

- **Problem:** F1.
- **Change:** add `crates/ssg-core/src/page.rs` with `Page`; `execute_build_pipeline_with` builds `Vec<Page>` from the compile stage instead of walking the output; `Plugin` gains `transform_page` with a default that calls `transform_html`, so every plugin keeps working; the eleven `after_compile` read-modify-write loops become `transform_page` implementations; writes happen once at the end through `IoPool`.
- **Files:** `crates/ssg-core/src/page.rs` (new), `src/core/pipeline.rs`, `src/plugins/plugin.rs`, every `after_compile` plugin.
- **Interface:** the record and the trait method.

```text
pub struct Page {
    pub source: PathBuf,
    pub front_matter: FrontMatter,
    pub body_html: String,
    pub layout: String,
    pub locale: Option<String>,
    pub output_path: PathBuf,
    pub bytes: Vec<u8>,
    pub assets: Vec<AssetRef>,
}

pub trait Plugin {
    fn transform_page(&self, page: &mut Page, ctx: &PluginContext) -> Result<(), SsgError> {
        /* default: call transform_html on page.bytes */
    }
}
```

- **Test first:** `tests/io_counts.rs` wraps `IoPool` and asserts one write per page and no reads after compile under v2 (G4.3); fails today. `tests/golden/` compares v1 and v2 byte for byte on every example (G4.2).
- **Done when:** both tests pass; the site corpus builds under 15 s and under 400 MB in the nightly job.
- **Gate:** `tests/io_counts.rs`, golden tests, P1.5 (WP-G4.1) thresholds.
- **Breaking:** none while behind the flag; when v1 is deleted, third-party plugins relying on disk order in `after_compile` break, with a `DEPRECATIONS.md` entry one release ahead.
- **Rollback:** the flag defaults to v1; delete v2 if abandoned.
- **Effort:** L (12 d, plus 2 d for G4.2 and G4.3) · **Depends on:** D1, P1.4 (WP-G1.3), P1.6 (WP-G1.2) · **Owner:** Sebastien Rousseau

#### P1.20. Accessibility Audit Inside the Pass (WP-G2.5)

- **Problem:** F17.
- **Change:** a11y checks read the in-memory page; the report is assembled from per-page results.
- **Files:** `crates/ssg-a11y/`, `src/plugins/accessibility.rs`.
- **Interface:** none.
- **Test first:** `accessibility-report.json` identical to v1 on every example; stage under 2 s on the site.
- **Done when:** both hold in the nightly job.
- **Gate:** golden test plus the stage figure.
- **Breaking:** none.
- **Rollback:** keep the separate walk.
- **Effort:** M (3 d) · **Depends on:** P1.19 (WP-G1.1) · **Owner:** Sebastien Rousseau

#### P1.21. Memory Budget (WP-G2.7)

- **Problem:** F16.
- **Change:** no `.build-tmp` duplicate; page bodies as shared `Bytes` with the index; search index from references; `ctx.get_html_files()` returns a slice.
- **Files:** `src/core/pipeline.rs`, `crates/ssg-search/`, staticdatagen compile output.
- **Interface:** internal.
- **Test first:** peak RSS on the site corpus under 300 MB through `/usr/bin/time -v` in the nightly job; fails today (1.37 GB on 2026-10-06).
- **Done when:** the nightly figure holds for 7 runs.
- **Gate:** P1.5 (WP-G4.1) threshold.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** M (3 d) · **Depends on:** P1.19 (WP-G1.1) · **Owner:** Sebastien Rousseau

#### P1.22. Streaming on the Record Type (WP-G2.9)

- **Problem:** F15.
- **Change:** above the page threshold, stream `Vec<Page>` chunks through the same pipeline; site files are merged from the index, never overwritten per batch.
- **Files:** `src/core/streaming.rs`, `src/core/stream.rs`.
- **Interface:** none.
- **Test first:** a 100K synthetic corpus builds with bounded memory and a sitemap listing every page; fails today if F15 holds.
- **Done when:** the test passes in the scheduled job.
- **Gate:** `scheduled.yml`.
- **Breaking:** none.
- **Rollback:** revert to batch-and-merge.
- **Effort:** M (3 d) · **Depends on:** P1.19 (WP-G1.1) · **Owner:** Sebastien Rousseau

#### P1.23. Minify Once, Proved Idempotent (WP-G2.10)

- **Problem:** F14.
- **Change:** minify only in the phase P1.6 defines; `proptest` that minify is idempotent and preserves semantics on real `main.js` and CSS files.
- **Files:** `src/plugins/minify*.rs`, `tests/minify_props.rs`.
- **Interface:** none.
- **Test first:** `minify(minify(x)) == minify(x)` on the corpus; record any counterexample.
- **Done when:** the property test passes with 10,000 cases.
- **Gate:** `ci.yml`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (2 d) · **Depends on:** P1.6 (WP-G1.2) · **Owner:** Sebastien Rousseau

#### P1.24. Incremental Builds That Fire (WP-G2.8)

- **Problem:** F10.
- **Change:** `current_hashes` includes data files, config and template partials; invalidation by edge set; site-wide indexes rebuilt from cached `PageMeta`.
- **Files:** `src/core/depgraph.rs`, `src/core/cache.rs`, `src/core/pipeline.rs`.
- **Interface:** `ssg build --incremental` (or default on in `ssg dev`).
- **Test first:** `tests/incremental_fires.rs` asserts the fast path on a site with `data/`; one changed article on the site rebuilds in under 5 s; both fail today.
- **Done when:** both hold, or D3 drops the claim from the README.
- **Gate:** the test plus the nightly figure.
- **Breaking:** none.
- **Rollback:** flag off.
- **Effort:** L (6 d) · **Depends on:** D3, P1.19 (WP-G1.1) · **Owner:** Sebastien Rousseau

#### P1.25. Compile Stage In-Tree (WP-G1.4)

- **Problem:** F18.
- **Change:** if D2 picks A: vendor staticdatagen's compiler, StaticWeaver and html-generator into `crates/ssg-compile` and delete `content_stager.rs` shims as their causes are fixed; `--no-tag-pages` stops `tags/index.html` at the source. If B: file each shim as an upstream issue and delete it when the satellite releases the fix.
- **Files:** `crates/ssg-compile/` (A) or each satellite (B); `src/core/content_stager.rs`.
- **Interface:** none for users.
- **Test first:** every site gate passes in P1.5 with the shim removed.
- **Done when:** A: `cargo tree -p ssg` shows no staticdatagen; B: `content_stager.rs` under 500 lines.
- **Gate:** P1.5 (WP-G4.1).
- **Breaking:** none for users; A orphans downstream users of the vendored crates unless they stay published.
- **Rollback:** revert the vendoring.
- **Effort:** L (8 d) · **Depends on:** D2, P1.19 (WP-G1.1) · **Owner:** Sebastien Rousseau

#### P1.26. Typed Front-Matter Values Reach Templates (WP-N5)

- **Problem:** F34.
- **Change:** staticdatagen passes typed values (arrays, maps) to StaticWeaver instead of strings; `{{#each tags}}` iterates them.
- **Files:** staticdatagen, staticweaver, metadata-gen.
- **Interface:** `{{#each page.tags}}{{this}}{{/each}}` works on a YAML list.
- **Test first:** a template iterating a front-matter list renders each item; reproduce the hard failure first.
- **Done when:** a gallery theme lists tags from front matter and the Markdown workaround is removed.
- **Gate:** staticweaver and staticdatagen tests; the gallery gates.
- **Breaking:** templates that relied on the stringified form change output; CHANGELOG "Behaviour change" in staticdatagen.
- **Rollback:** revert the staticdatagen release.
- **Effort:** M (3 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.27. Cargo-vet Ratchet (WP-G3.1)

- **Problem:** F21.
- **Change:** audit direct dependencies first, importing audits from the Mozilla and Google registries; then transitive crates by download count; the baseline falls by at least 20 per release.
- **Files:** `supply-chain/`.
- **Interface:** none.
- **Test first:** the existing ratchet fails if the count rises; add a check that the baseline is at least 20 below the previous release's.
- **Done when:** exemptions under 200, then under 100.
- **Gate:** cargo-vet in CI.
- **Breaking:** none.
- **Rollback:** not needed.
- **Effort:** ongoing (1 d per 20 crates) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.28. Replace Unmaintained Transitives (WP-G3.4)

- **Problem:** F22.
- **Change:** replace syntect's bincode path (dumped assets without bincode, or `tree-sitter-highlight`), rav1e's paste path (an AVIF encoder without it, or the feature off by default), indicatif's number_prefix path.
- **Files:** `Cargo.toml`, `src/plugins/highlight*.rs`, `src/plugins/image_plugin.rs`, `osv-scanner.toml`, `deny.toml`.
- **Interface:** none.
- **Test first:** `osv-scanner` with an empty ignore list fails today on three advisories.
- **Done when:** `osv-scanner.toml` has no `IgnoredVulns` and Scorecard Vulnerabilities is 10.
- **Gate:** `scorecard.yml`, `tests/advisory_sync.rs`.
- **Breaking:** highlight colours may shift; visual tests decide.
- **Rollback:** revert the dependency swap.
- **Effort:** M (2 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.29. Install Smoke Verifies Provenance (WP-G3.11, Merges WP-G6.4)

- **Problem:** F41.
- **Change:** `install-smoke.sh` validates SLSA provenance (`slsa-verifier` or `gh attestation verify`) and the cosign signature for every channel; the container image gets its own attestation. Merges G6.4.
- **Files:** `scripts/install-smoke.sh`, `.github/workflows/release.yml`.
- **Interface:** none.
- **Test first:** a tampered archive fails the smoke; today it would pass.
- **Done when:** the smoke runs on the release and fails on a tampered fixture.
- **Gate:** the release job.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.30. Reproducible Binaries (WP-G6.1)

- **Problem:** C4 (Releases and Pre-built Binaries) cannot reach 10 without a tag that rebuilds to the published hash.
- **Change:** `--locked`, `-C strip=symbols`, `SOURCE_DATE_EPOCH`, `--remap-path-prefix`, pinned toolchain; the release builds twice on two runners and fails on a mismatch; expected sha256 per target in the release page.
- **Files:** `.github/workflows/release.yml`, `.cargo/config.toml`.
- **Interface:** none.
- **Test first:** two builds of v0.0.77 on two runners differ today (or are proved equal, which closes the item).
- **Done when:** the double build passes on two consecutive releases.
- **Gate:** the release job.
- **Breaking:** none.
- **Rollback:** drop the second build.
- **Effort:** M (3 d) · **Depends on:** P0.11 (WP-G6.2) · **Owner:** Sebastien Rousseau

#### P1.31. Crates.io Dry Run and Package Listing Check (WP-G6.5)

- **Problem:** a forgotten `include` entry is found only after the tag.
- **Change:** `cargo publish --dry-run` plus a diff of `cargo package --list` against an allow-list, per crate in the workspace.
- **Files:** `.github/workflows/ci.yml`, `packaging/allow-list.txt`.
- **Interface:** none.
- **Test first:** removing a needed file from `include` fails the job.
- **Done when:** the job runs on release PRs.
- **Gate:** `ci.yml`.
- **Breaking:** none.
- **Rollback:** remove the job.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.32. Fuzz the New Surfaces (WP-G3.10, Merges WP-G4.4)

- **Problem:** the CSP hasher, the JSON-LD merger and the StaticWeaver block resolver parse untrusted input and have no fuzz targets.
- **Change:** three targets with corpora replayed per push, as the existing ones are; merges G4.4 property tests for the CSP hasher.
- **Files:** `fuzz/fuzz_targets/`, `fuzz/corpus/`.
- **Interface:** none.
- **Test first:** each target runs for 10 minutes without a crash, or its crash becomes a regression test.
- **Done when:** the targets run in `fuzz.yml` with corpora replayed per push.
- **Gate:** `fuzz.yml`.
- **Breaking:** none.
- **Rollback:** remove the targets.
- **Effort:** S (2 d) · **Depends on:** P1.7 (WP-G1.5), P2.2 (WP-G1.6) · **Owner:** Sebastien Rousseau

#### P2.1. Syndication Metadata and Export (WP-N21)

- **Problem:** F67, F68. Articles are republished on Medium, and on other platforms that accept a canonical link, by copying text and settings by hand. Each copy's SEO title, description and canonical are set once and drift from the original: 10 of 14 Medium copies needed manual correction on 2026-12-02, and 9 pointed their canonical at a non-canonical URL.
- **Change:** for every page with `syndicate:` front matter, the build writes `syndication.json` outside the publish root (P0.7): canonical URL (from P1.11, always the current form), `seo_title`, `seo_description`, tags (at most 5, Medium's limit), first-published date and a Markdown body with absolute links. The build also writes an RSS feed of the syndicated pages for platform importers; its `<link>` is the canonical URL, so an imported story takes the right canonical. Per-platform limits come from config: Medium appends `" | <publication>"` and allows 5 tags, and P1.12 checks `seo_title` against the platform's suffix as well as the site's. `ssg check --syndication <copies.json>` compares a list of live copies with the export and reports any copy whose canonical, title or description differs; the list holds the copy URLs only, ssg fetches nothing during the build, and the check runs separately.
- **Files:** new `src/plugins/syndication.rs`, `src/cmd/check.rs`, `ssg.schema.json`, `docs/guide/seo.md`.
- **Interface:** a `[syndication.<platform>]` table.

```text
[syndication.medium]
title_suffix = " | Banking On Quantum"
max_tags = 5
feed = "syndication/medium.xml"
```

- **Test first:** a page with `syndicate: [medium]`, a 50-character title and no `seo_title` fails the lint (71 characters with the suffix). With `seo_title` set, it passes, and `syndication.json` carries the canonical without `index.html`. A copies file whose canonical ends in `/index.html` makes `ssg check --syndication` exit non-zero. All three fail today.
- **Done when:** sebastienrousseau.com front-matters its syndicated articles, and `ssg check --syndication` reports no drift for the 14 news.bankingonquantum.com copies. The 9 canonicals F68 found were corrected by hand on 2026-12-02; what remains is the drift check that keeps them correct.
- **Gate:** the tests in `ci.yml`; the monthly row in the external audit bar.
- **Breaking:** none (opt-in front matter).
- **Rollback:** remove the table.
- **Effort:** S (2 d) · **Depends on:** P1.11 (WP-N8), P1.12 (WP-N9), P0.7 (WP-N2) · **Owner:** Sebastien Rousseau

#### P2.2. Layout-Keyed JSON-LD (WP-G1.6)

- **Problem:** F9; the site's `schemas.py` (942 lines) and most of `seo.py` (1,243 lines) exist for it.
- **Change:** `[schema.<layout>]` tables describe the graph (BlogPosting, NewsArticle within `freshness_hours`, Person and Organization references, Breadcrumb, FAQ from `<details>`, Dataset from `dataset_table`), merged into one `@graph` with `@id` references; existing ld+json blocks are merged, not skipped.
- **Files:** `src/plugins/seo/jsonld/`, `ssg.schema.json`, `docs/guide/seo.md`.
- **Interface:** a `[schema.<layout>]` table.

```text
[schema.post]
type = "BlogPosting"
author = "#person"
publisher = "#organization"
news_within_hours = 48
faq_from_details = true
```

- **Test first:** the site's `validate_jsonld.py` passes on raw ssg output for every layout in P1.5; fails today.
- **Done when:** that holds and Google's Rich Results test passes on one page per layout.
- **Gate:** P1.5 (WP-G4.1); a JSON-LD fuzz target (P1.32, WP-G3.10).
- **Breaking:** none by default.
- **Rollback:** remove the tables.
- **Effort:** M (6 d) · **Depends on:** P1.6 (WP-G1.2) · **Owner:** Sebastien Rousseau

#### P2.3. Locale Subtrees From Data (WP-G1.7)

- **Problem:** F44; `build_translations` is the site's largest stage.
- **Change:** the i18n plugin renders a locale's static pages, chrome, labels, listings and playlists from `_data/i18n/<locale>/*.json`, writes per-locale search index, feeds and sitemap, and consults slug maps for every link rewrite (includes the G-roadmap per-locale feeds).
- **Files:** `crates/ssg-i18n/`, `src/plugins/i18n*.rs`.
- **Interface:** `[i18n.data] dir = "_data/i18n"`.
- **Test first:** the site's 14 i18n validation tests pass on raw output for the 11 kept locales.
- **Done when:** the site deletes `build_translations/`.
- **Gate:** P1.5 (WP-G4.1).
- **Breaking:** none by default.
- **Rollback:** unset the table.
- **Effort:** L (10 d) · **Depends on:** P1.4 (WP-G1.3) · **Owner:** Sebastien Rousseau

#### P2.4. Redirects and Aliases (WP-G1.8)

- **Problem:** the site generates redirect pages in Python; ssg writes an empty `_redirects`.
- **Change:** `aliases:` front matter and a `redirects.json` data file produce `_redirects` 301 lines, which Cloudflare Workers assets, Netlify and Cloudflare Pages all honour; an HTML stub (canonical plus meta refresh, `noindex`) is written only when `[redirects] html_stubs = true`, for hosts without a redirects file. Stubs are off by default because a meta refresh answers 200: bankingonquantum.com's retired pages were indexed as duplicates until the edge returned 301 (Search Console, 2026-12-02).
- **Files:** new `src/plugins/redirects.rs`, `docs/guide/seo.md`.
- **Interface:** front matter `aliases: ["/old/path/"]`; `_data/redirects.json`.
- **Test first:** an alias produces a `_redirects` 301 line and no HTML file at the old path by default, and a `noindex` stub with a canonical when `html_stubs = true`; fails today.
- **Done when:** the site deletes `postbuild_lib/redirects.py`.
- **Gate:** `ci.yml` test plus P1.5 (WP-G4.1).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (2 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.5. TOC, Anchors, Reading Time and Related Posts in StaticWeaver (WP-G1.9)

- **Problem:** html-generator's `generate_toc` is off and related posts reach only MiniJinja templates.
- **Change:** expose `{{!toc}}`, `{{reading_time}}` and `{{!related}}` to StaticWeaver layouts.
- **Files:** staticweaver, html-generator, `src/plugins/template_plugin.rs`.
- **Interface:** template variables `toc`, `reading_time`, `related`.
- **Test first:** a layout using all three renders them on `examples/blog`; fails today.
- **Done when:** the site deletes its `inject_anchor_links_and_toc` code.
- **Gate:** golden test.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (3 d) · **Depends on:** P1.4 (WP-G1.3) · **Owner:** Sebastien Rousseau

#### P2.6. Deployable MCP Server Over the Corpus (WP-G1.12)

- **Problem:** `[agents.mcp]` writes a manifest only; agents fetch real endpoints (MCP Streamable HTTP, revision 2026-07-28), which no generator emits.
- **Change:** the agents plugin emits a static-corpus MCP server (Streamable HTTP: `initialize`, `resources/list`, `resources/read`, `tools/call search`) deployable to Workers or any static host with a function runtime.
- **Files:** `crates/ssg-mcp/`, `src/plugins/postprocess/agentic_discovery/`.
- **Interface:** `[agents.mcp] server = "workers"`.
- **Test first:** an MCP client connects to the emitted server in a test harness and searches `examples/blog`; fails today.
- **Done when:** the site's Worker serves it (the site plan's Worker MCP item consumes this).
- **Gate:** the harness test in `ci.yml`.
- **Breaking:** none.
- **Rollback:** unset `server`.
- **Effort:** M (4 d) · **Depends on:** P1.4 (WP-G1.3) · **Owner:** Sebastien Rousseau

#### P2.7. Image Pipeline for Core Web Vitals (WP-N19)

- **Problem:** F60.
- **Change:** intrinsic `width` and `height` on every `<img>`, probed for local files and read from a `_data/images` manifest for remote ones; `loading="lazy"` on every image except the first content image, which gets `fetchpriority="high"` and a matching preload; `[images] cdn_template` and `widths` produce `srcset` and `sizes`; `[images] crossorigin`; optional `[perf] speculation_rules`, hashed into the CSP through P1.7.
- **Files:** `src/plugins/image_plugin.rs`, html-generator, `ssg.schema.json`.
- **Interface:** `[images] cdn_template = "https://cdn.example{path}-{w}.webp"`, `widths = [320, 640, 1200, 1920]`.
- **Test first:** every `<img>` has `width` and `height`, and each page has exactly one image preload, which matches a rendered image. It fails today.
- **Done when:** sebastienrousseau.com deletes the image passes in the second workaround table, and Lighthouse CI shows CLS under 0.1 and LCP under 2.5 s on the reference site.
- **Gate:** the test in `ci.yml`; P1.16 (WP-N20).
- **Breaking:** none (image markup gains attributes).
- **Rollback:** unset the table.
- **Effort:** M (3 d) · **Depends on:** P1.6 (WP-G1.2) · **Owner:** Sebastien Rousseau

#### P2.8. Pagination and Taxonomy Landing Pages (WP-N15)

- **Problem:** F62.
- **Change:** `[pagination] per_page`, at path `page/{n}/`, with a title suffix taken from the i18n page label; `[taxonomies.tags] alias_map` and `min_posts`, with a localised root slug; page 2 onward and term pages are noindex by default (P1.9); an ItemList JSON-LD node on each page (P2.2); term pages are titled from the site config, never from a default site name.
- **Files:** the taxonomy and listing plugins, staticdatagen, `ssg.schema.json`.
- **Interface:** `[pagination] per_page = 24`; `[taxonomies.tags] alias_map = "_data/taxonomy.yml"`, `min_posts = 3`.
- **Test first:** 24 cards per page; no `page/1/`; every term page has at least `min_posts` posts; titles unique across pages. Fails today.
- **Done when:** sebastienrousseau.com drops `--no-tag-pages` and deletes its listing and tag-landing generators.
- **Gate:** the test in `ci.yml`; P1.16 (WP-N20).
- **Breaking:** tag pages change shape; CHANGELOG "Behaviour change".
- **Rollback:** `--no-tag-pages`.
- **Effort:** M (4 d) · **Depends on:** P1.4 (WP-G1.3), P1.9 (WP-N4), P2.3 (WP-G1.7) · **Owner:** Sebastien Rousseau

#### P2.9. Markdown Footnotes and Diagrams (WP-N13)

- **Problem:** F64.
- **Change:** `[markdown] footnotes = true` renders a `role="doc-endnotes"` section with back-links; `[markdown] diagram_languages = ["mermaid"]` renders `<pre class="mermaid">` and sets a page flag that P1.7's `csp_extra` reads.
- **Files:** mdx-gen or the Markdown engine configuration in staticdatagen.
- **Interface:** the two `[markdown]` keys.
- **Test first:** reproduce on 0.0.77. A `[^1]` fixture should produce `sup a[href="#fn1"]`, with no literal `[^` left in `<main>`.
- **Done when:** sebastienrousseau.com deletes `inject_footnotes` and `inject_mermaid`.
- **Gate:** golden test.
- **Breaking:** none.
- **Rollback:** unset the keys.
- **Effort:** S (1 d) · **Depends on:** P1.7 (WP-G1.5) · **Owner:** Sebastien Rousseau

#### P2.10. Discovery Outputs: OEmbed, JSONL Corpus, Agent API (WP-N17)

- **Problem:** sebastienrousseau.com generates these from its post index in about 770 lines. Deferred: none of the six audit tools moves (pillar 4).
- **Change:** `[outputs] oembed`, `jsonl` and `agent_api`, built from the SiteIndex and listed in `llms.txt` (P0.4).
- **Files:** `src/plugins/postprocess/agentic_discovery/`.
- **Interface:** the three `[outputs]` keys.
- **Test first:** every article has one oEmbed link, and it resolves; the JSONL line count equals the number of dated posts.
- **Done when:** the site deletes its three generators.
- **Gate:** `ci.yml`.
- **Breaking:** none.
- **Rollback:** unset the keys.
- **Effort:** M (3 d) · **Depends on:** P1.4 (WP-G1.3) · **Owner:** Sebastien Rousseau

#### P2.11. Pages From Data Collections (WP-N18)

- **Problem:** the site's 12,174 lines of editorial generators each fork the rendered `/articles/` shell, then re-translate the chrome and re-run CSP and the sitemap, because ssg cannot render a page from a `_data` file through a layout. The fork-and-patch path is where most of the site's locale-leak and CSP regressions start (Inferred from the inventory).
- **Change:** `[[collections]]` with `data`, `layout`, `path` and `locales`.
- **Files:** staticdatagen, `src/core/`.
- **Interface:** a `[[collections]]` table.

```text
[[collections]]
data = "_data/proof/case-studies/*.yml"
layout = "case-study"
path = "case-studies/{slug}/"
```

- **Test first:** a YAML fixture renders through a layout with page metadata, CSP, sitemap entry and hreflang identical to an equivalent Markdown page.
- **Done when:** one site generator (case studies) is replaced by a collection.
- **Gate:** golden test; P1.5 (WP-G4.1).
- **Breaking:** none.
- **Rollback:** remove the table.
- **Effort:** L (8 d) · **Depends on:** D14, P2.3 (WP-G1.7), P1.7 (WP-G1.5) · **Owner:** Sebastien Rousseau

#### P2.12. Plugin Sandbox Contract as an ADR (WP-G3.8)

- **Problem:** third-party plugins run with full host access; #574 closed NOT_PLANNED.
- **Change:** an ADR fixing the WIT contract (`transform_page` over bytes, no filesystem) so a later runtime has a stable surface.
- **Files:** `docs/adr/0011-plugin-sandbox-contract.md`.
- **Interface:** none yet.
- **Test first:** not applicable: a design record, no behaviour changes.
- **Done when:** the ADR is merged and linked from `docs/guide/plugin-api.md`.
- **Gate:** the ADR index test from P0.8.
- **Breaking:** none.
- **Rollback:** mark the ADR withdrawn.
- **Effort:** S (2 d) · **Depends on:** P1.19 (WP-G1.1) · **Owner:** Sebastien Rousseau

#### P2.13. Verified Theme Packages (WP-G6.7)

- **Problem:** `package-themes.sh` zips each theme with no manifest or checksum, and nothing verifies a download.
- **Change:** a `theme.toml`-driven manifest and sha256 list in `public/downloads/`; `ssg theme install <name>` verifies it.
- **Files:** ssg-themes `scripts/package-themes.sh`; ssg `src/cmd/theme.rs` (new subcommand).
- **Interface:** a new subcommand.

```text
ssg theme install quill
```

- **Test first:** installing a theme whose archive hash differs from the manifest fails; the subcommand does not exist today.
- **Done when:** the gallery publishes manifests and the install test passes.
- **Gate:** ssg `ci.yml` test against a fixture manifest.
- **Breaking:** none.
- **Rollback:** remove the subcommand.
- **Effort:** S (1.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.14. Structured Logging Through Rlg (WP-G7.2)

- **Problem:** plugin logs are `[plugin] message` lines that downstream gates grep.
- **Change:** JSON logs when `SSG_LOG=json` using the family's `rlg` crate; span per plugin per page in verbose mode; OTLP behind the `otel` feature.
- **Files:** `src/core/logging.rs`, `Cargo.toml`.
- **Interface:** `SSG_LOG=json`.
- **Test first:** with `SSG_LOG=json`, every log line parses as JSON with `plugin` and `stage` keys; fails today.
- **Done when:** the test passes.
- **Gate:** `ci.yml`.
- **Breaking:** none (text remains default).
- **Rollback:** revert.
- **Effort:** S (1 d) · **Depends on:** P0.5 (WP-G2.2) · **Owner:** Sebastien Rousseau

#### P2.15. Audit Reports as a Versioned Contract (WP-G7.3)

- **Problem:** the site parses ssg's reports by grepping.
- **Change:** JSON schemas for `quality-gate-report.json` and `accessibility-report.json`, versioned beside `ssg.schema.json`.
- **Files:** `schemas/` (new), the audit module.
- **Interface:** `"$schema"` and `"version"` keys in each report.
- **Test first:** each report validates against its schema; fails today (no schema).
- **Done when:** the site reads reports through the schema.
- **Gate:** `ci.yml`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** P0.7 (WP-N2) · **Owner:** Sebastien Rousseau

#### P2.16. Crash Reports With Context (WP-G7.5)

- **Problem:** F40.
- **Change:** a panic hook prints the page path, plugin and stage before the backtrace.
- **Files:** `src/lib.rs`, `src/core/pipeline.rs`.
- **Interface:** none.
- **Test first:** a test plugin that panics produces stderr containing the page path and plugin name; fails today.
- **Done when:** the test passes.
- **Gate:** `ci.yml`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.17. Dev Server Health Endpoint (WP-G7.6)

- **Problem:** `ssg dev` gives no machine-readable state.
- **Change:** `/__ssg/health` returns the last build report and the watcher's event count.
- **Files:** `src/server/`.
- **Interface:** `GET /__ssg/health`.
- **Test first:** the endpoint returns JSON with `last_build_ms`; 404 today.
- **Done when:** the test passes.
- **Gate:** `ci.yml`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (0.5 d) · **Depends on:** P0.5 (WP-G2.2) · **Owner:** Sebastien Rousseau

#### P2.18. Architecture Document Around the Pipeline as Built (WP-G5.1)

- **Problem:** `docs/ARCHITECTURE.md` does not show stage cost or order.
- **Change:** rewrite around the pipeline (and the `Page` record if D1 builds it), with the stage diagram generated from `--timings` on the bundled example.
- **Files:** `docs/ARCHITECTURE.md`, `tests/docs_accuracy.rs`.
- **Interface:** none.
- **Test first:** `docs_accuracy` fails when the diagram's stage list differs from the registered plugins.
- **Done when:** the test passes.
- **Gate:** `docs_accuracy`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (1 d) · **Depends on:** P0.5 (WP-G2.2) · **Owner:** Sebastien Rousseau

#### P2.19. Theme Authoring Guide and Generated Config Reference (WP-G5.3, Merges WP-G5.4)

- **Problem:** F42.
- **Change:** `docs/guide/themes.md`: the StaticWeaver contract (`{{#extends}}`, `{{#block}}`, `{{> partial}}`, `{{!raw}}`), generator variables, `theme.toml` fields including `tier`, worked from a gallery theme's `base.html`; `docs/reference/config.md` rendered from `ssg.schema.json` by a doc test (merges G5.4).
- **Files:** `docs/guide/themes.md`, `docs/reference/config.md`, `build.rs` or `tests/config_reference.rs`.
- **Interface:** none.
- **Test first:** the reference test fails when a schema key lacks a description; it fails today (no reference).
- **Done when:** both pages are in the mdBook and the test passes.
- **Gate:** `📚 Document` workflow.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (2 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.20. Error Messages With Positions (WP-G5.7)

- **Problem:** StaticWeaver reports `line, column`; front-matter schema errors and the CSP hasher do not.
- **Change:** schema errors name file, key and expected type; CSP errors name page and block index.
- **Files:** `src/core/schema.rs`, `src/plugins/csp.rs`.
- **Interface:** error text.
- **Test first:** a bad date in front matter produces an error containing the file path and key; fails today if only a count is printed.
- **Done when:** the test passes.
- **Gate:** `ci.yml`.
- **Breaking:** error text changes.
- **Rollback:** revert.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.21. CMS Editing Path (WP-T3)

- **Problem:** F35.
- **Change:** one reference Decap or Keystatic configuration on one theme, editing Markdown in the repository, documented; or a README line that no editing path exists.
- **Files:** `themes/<theme>/admin/`, theme README.
- **Interface:** an `/admin/` route in that theme's demo.
- **Test first:** a Playwright test that loads `/admin/` and finds the collection list.
- **Done when:** the test passes in `tests/responsive`.
- **Gate:** `quality-gate.yml`.
- **Breaking:** none.
- **Rollback:** remove the directory.
- **Effort:** M (2 d) · **Depends on:** D4 · **Owner:** Sebastien Rousseau

#### P2.22. Current Per-Theme Figures for All 26 Themes (WP-T4)

- **Problem:** F36, F45.
- **Change:** generate the matrix (pages, gates, LCP, weight) from the gate run for every theme in `themes/`; record the 1,200 ms LCP budget as a warning with its reason (render-blocking stylesheet under a same-origin style policy) or tighten it.
- **Files:** `scripts/lighthouse.sh`, `scripts/lighthouse_tiers.py`, gallery matrix page.
- **Interface:** none.
- **Test first:** a test that the matrix row count equals the number of theme directories; fails today if the published matrix still lists 22.
- **Done when:** the matrix lists 26 rows from a run within 7 days.
- **Gate:** `quality-gate.yml`.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S (1 d) · **Depends on:** P0.17 (WP-T1) · **Owner:** Sebastien Rousseau

#### P2.23. Remove the Orphan CSP-Contradicting Script (WP-T5)

- **Problem:** F37.
- **Change:** find the script, delete it or rewrite it to assert the real policy and wire it into `make check`.
- **Files:** `scripts/` or `tests/` in ssg-themes.
- **Interface:** none.
- **Test first:** a test that every script under `scripts/` is called from `Makefile` or a workflow; fails today if the orphan exists.
- **Done when:** the test passes.
- **Gate:** `make check`.
- **Breaking:** none.
- **Rollback:** restore from git.
- **Effort:** S (0.25 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.24. Gallery Site Tier (WP-T6)

- **Problem:** the site theme failed archetype budgets (2.8 MB against 51,200 bytes, 2026-10-08).
- **Change:** validate, pageweight and Lighthouse read site-tier budgets from `theme.toml`.
- **Files:** `scripts/validate.py`, `scripts/pageweight.py`, `scripts/lighthouse_tiers.py`.
- **Interface:** `tier`, `allowed_origins`, `budget_kb`, `transfer_budget_kb` in `theme.toml`.
- **Test first:** done in #27.
- **Done when:** met (PR #27 merged 2026-11-01).
- **Gate:** `quality-gate.yml`.
- **Breaking:** none.
- **Rollback:** revert #27.
- **Effort:** done · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.25. A Second Maintainer (WP-G8.1)

- **Problem:** F23.
- **Change:** `MAINTAINERS.md` with the role; the second person cuts one release a quarter end to end; required reviews on the day they merge their first PR.
- **Files:** `MAINTAINERS.md`, `GOVERNANCE.md`, `.github/CODEOWNERS`, branch protection.
- **Interface:** none.
- **Test first:** Scorecard Code-Review reads 0 today.
- **Done when:** Code-Review above 0 and `MAINTAINERS.md` names two people.
- **Gate:** branch protection API check.
- **Breaking:** merges need a review.
- **Rollback:** turn reviews off.
- **Effort:** calendar · **Depends on:** D5 · **Owner:** Sebastien Rousseau

#### P2.26. Adoption Beyond the Owner's Sites (WP-G8.2)

- **Problem:** C8 (Community and Governance) needs an external site.
- **Change:** `ssg init --theme <name>` pulls a gallery theme; a migration guide; two case studies (the site and the gallery) with numbers from P1.5.
- **Files:** `src/cmd/init.rs`, `docs/guide/migrating.md`, shokunin.github.io case-study pages.
- **Interface:** `ssg init --theme quill my-site`.
- **Test first:** `ssg init --theme quill` then `ssg build` succeeds in CI; fails today (no flag).
- **Done when:** the test passes; one external site is in the showcase.
- **Gate:** `ci.yml` scaffold test.
- **Breaking:** none.
- **Rollback:** remove the flag.
- **Effort:** M (3 d) · **Depends on:** P2.13 (WP-G6.7) · **Owner:** Sebastien Rousseau

#### P2.27. Standards Participation for Agent Files (WP-G8.3)

- **Problem:** ssg emits `agents.txt`, `ai-plugin.json` and `mcp.json` in a shape nobody else recognises.
- **Change:** contribute the `agents.txt` shape to the IETF AI preferences work or the relevant community draft (prepared for the owner to send).
- **Files:** `docs/whitepaper/agents-txt.md`.
- **Interface:** none.
- **Test first:** not applicable: an external submission.
- **Done when:** a submission URL is recorded in the doc.
- **Gate:** none (external fact with a URL).
- **Breaking:** none.
- **Rollback:** not applicable.
- **Effort:** S (1 d) · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.28. WASM Plugin Runtime (WP-G3.9)

- **Problem:** third-party plugins run unsandboxed. Dropped by D9 (#574 closed NOT_PLANNED 2026-10-23).
- **Change:** none; P2.12 keeps the contract as an ADR.
- **Files:** none. **Interface:** none. **Test first, Done when:** not applicable. **Gate:** none. **Breaking:** none.
- **Rollback:** reopen #574.
- **Effort:** none · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.29. PQC Dual-Signing of Release Artefacts (WP-G6.6)

- **Problem:** no release artefact carries an ML-DSA signature. Dropped by D9 (#579 closed NOT_PLANNED 2026-10-23; marked optional for 10 in the October plan).
- **Change:** none until Sigstore's PQC support is stable.
- **Files:** none. **Interface:** none. **Test first, Done when:** not applicable. **Gate:** none. **Breaking:** none.
- **Rollback:** reopen #579.
- **Effort:** none · **Depends on:** none · **Owner:** Sebastien Rousseau

### Release Map

| Release | Phase | Items | Breaking | Categories Lifted | Target |
| --- | --- | --- | --- | --- | --- |
| ssg 0.0.78 plus satellite releases (M1) | P0, P1 | P0.1 to P0.16; P1.1 to P1.4 | Yes: P0.7 moves reports; P0.1 and P0.4 stop default `_headers` and agent files; P0.2 drops the CSP from `/*`, so assets get none (planned) | Product, DX and Observability; Security and Supply Chain; Verification and Reliability; Performance and Resources (old C1, C2, C4, C6, C7, C10, C11) | 2026-12 |
| ssg 0.0.79 (M2) | P1, P2 | P1.5 to P1.18, P1.26 (staticdatagen); P2.1. P1.10 ships through rss-gen and sitemap-gen | Yes: hashed `_csp/` names, `robots` honoured (planned) | Verification and Reliability; Architecture and Features; Security and Supply Chain (old C6, C9, C11) | 2027-01 |
| ssg 0.0.80 to 0.0.82 (M3, if D1) | P1 | P1.19 to P1.25 | No while behind `--pipeline=v2` | Performance and Resources (old C10) | 2027-02 to 2027-03 |
| ssg 0.0.83 onward (M4) | P2 | P2.2 to P2.9; P2.10 deferred; P2.11 if D14 | No (opt-in config tables) | Architecture and Features; Security and Supply Chain (old C9, C11) | 2027-Q2 |
| Alongside (M5) | P1, P2 | P1.27 to P1.32; P2.12 to P2.20 | No | Product, DX and Observability; Security and Supply Chain (old C2, C4, C5, C7) | Per release |
| themes 0.0.9, 0.0.10 (M6) | P0, P2 | P0.17, P0.18, P2.22, P2.23, then P2.21 | No | Security and Supply Chain; Product, DX and Observability (old C4, C12) | 2026-12 |
| Calendar (M7) | P2 | P2.25 to P2.27 | No | Product, DX and Observability (old C8) | Open |

**This week:** P0.1 (no default `_headers`), half a day and the one item that breaks sites today, together with P0.2 (one CSP header per path), another half day in the same file; P0.3 (the SRI check skips comments and raw text), half a day with its failing tests already written; P0.5 (`--timings`) so ssg 0.0.78 has numbers; P0.13 then P0.12 (release what the satellites merged); P0.17 (remove the "100% AAA" claim).

## 8. Risks and Trade-offs

| Risk or Trade-off | Likelihood | Impact | Mitigation | Trigger to Act |
| --- | --- | --- | --- | --- |
| A release changes the site's output mid-PR (0.0.48 changed the CSP, 0.0.50 broke the Linux build, 0.0.63 inlined 184 KB per locale page) | Medium | High | P1.5 nightly site-corpus job, required for release PRs; the site pins exact versions | The site's CI goes red after a `cargo binstall ssg` |
| The single pass (P1.19) runs long and stalls other work | High | Medium | D1 option C; behind a flag; golden comparison; hot spots first | M3 exceeds 20 engineer-days without v2 passing golden tests |
| Vendoring the compile stage orphans satellite users | Medium | Medium | D2 leans B; keep crates published if A | crates.io downloads of a satellite keep growing after vendoring |
| Removing performance claims reads as a regression to users | Low | Low | Replace them with measured figures from P1.5 in the same release | Not applicable |
| Satellite release lag hides a security fix from ssg users | Medium | Medium | P0.12 weekly family job | A merged `feat/v*` branch older than 7 days without a release |
| Benchmark figures from one machine are not comparable across runs | Medium | Low | Nightly job on one runner class, median of several runs, hardware recorded | Variance above 10 % between consecutive nightly runs |

## 9. Not to Build

- Cut WASM plugin runtime, io_uring backend, eBPF probes, edge ISR worker, `no_std` core: closed NOT_PLANNED on 2026-10-23 (D9); P2.28 and P2.29 record the two that were work packages.
- Cut a fourth CMS integration, more locales in the bundled examples, new archetype themes: they buy no adoption until the 26 existing themes are released and measured (P0.18, P2.22).
- Cut rewriting the plugin trait or config schema: the site's gates test behaviour, and the change is where bytes live between plugins, not the API (L63yxRm).

**Unchanged and still out of scope:** the site's own work (Worker, CSP header, page weight, Python retirements, translations), which belongs to the sebastienrousseau.com Implementation Plan (this plan provides the ssg features each retirement needs); nucleusflow (another Rust site generator in the same account), not part of this family, its relation to ssg undefined and covered by no source.

## 10. Definition of Done

The plan is complete when:

- every Engineering Scorecard category and every Repository Standard category meets its 10/10 bar on the default branch;
- every bar's gate is a required status check;
- the last two releases kept every category (no waivers);
- every claim in the README and docs points to the test or benchmark that proves it;
- the ceilings in section 5 are lifted or still recorded with their reason;
- bankingonquantum.com and sebastienrousseau.com publish raw ssg output, keep only site data and editorial generators, and meet the external audit bar in section 5.

## 11. Method and Evidence

- **Read:** all five source artifacts in full (section 13); in ssg at `d80b173`: `Cargo.toml`, `CHANGELOG.md` (0.0.66 to 0.0.77), `BENCHMARKS.md`, `ROADMAP.md`, `rust-toolchain.toml`, `osv-scanner.toml`, `supply-chain/`, `docs/adr/README.md`, `docs/guide/`, `.github/workflows/`, `src/plugins/template_plugin.rs`, `src/plugins/postprocess/edge_headers/mod.rs`, `src/plugins/csp.rs`, `src/core/depgraph.rs`; in ssg-themes.github.io at `f71097b`: `README.md`, `CHANGELOG.md`, `VERSION`, `.github/ssg-version`, `.github/workflows/`, `scripts/publish_404.py`, `scripts/lighthouse_tiers.py`, `themes/sebastienrousseau/theme.toml`; in staticdatagen at `ea29629`: `Cargo.toml`, `CHANGELOG.md`. Read on 2026-11-29 from fresh depth-50 clones. Later versions (2026-12-02 to 2026-12-07) read the site outputs and reports named in section 13.
- **Run:** the GitHub, Scorecard and crates.io queries below, for all 13 repositories.
- **Not done:** no ssg build was run, so no timing or memory figure in this plan is newer than 2026-10-06; Hugo, Zola, Astro and Eleventy were not run on any corpus (published figures only); no theme was rebuilt or re-audited, so the gallery scores rest on the 2026-09-17 scorecard; the live gallery and shokunin.github.io were not fetched; manpages, completions and distro packages were not installed. This version (2026-12-09) is a reformat: nothing was re-run or re-read.
- **Provenance:** each finding carries Verified, Read, Claimed or Inferred, mapped from the previous plan's VERIFIED, READ, CLAIMED and INFERRED.

| Command | Result | Date |
| --- | --- | --- |
| `gh repo list sebastienrousseau --limit 1000` | 302 repositories; in scope: static-site-generator, staticdatagen, staticweaver, html-generator, mdx-gen, frontmatter-gen, metadata-gen, rssgen, sitemap-gen, langweave, http-handle, ssg-themes.github.io, shokunin.github.io (no repository named `shokunin`) | 2026-11-29 |
| `gh release list -L 3` per repository | ssg v0.0.77; staticdatagen v0.0.33; staticweaver v0.0.10; html-generator v0.0.15; frontmatter-gen v0.0.17; metadata-gen v0.0.9; rssgen v0.0.13; sitemap-gen v0.0.7; langweave v0.0.4; http-handle v0.0.11; mdx-gen v0.0.7; themes v0.0.4; shokunin.github.io none | 2026-11-29 |
| crates.io API `max_version` | ssg 0.0.77, staticdatagen 0.0.33, staticweaver 0.0.10, html-generator 0.0.15, frontmatter-gen 0.0.12, metadata-gen 0.0.9, rss-gen 0.0.13, sitemap-gen 0.0.7, langweave 0.0.4, http-handle 0.0.11, mdx-gen 0.0.7 | 2026-11-29 |
| `gh api .../dependabot/alerts?state=open` | 0 in all 13 | 2026-11-29 |
| `gh api .../code-scanning/alerts?state=open` | 0 everywhere except rssgen: 5 (Scorecard CITests, CIIBestPractices, SecurityPolicy, CodeReview, BranchProtection) | 2026-11-29 |
| `gh api .../secret-scanning/alerts?state=open` | 0 in all 13 | 2026-11-29 |
| `gh run list -b main` | All default branches green on their last push except metadata-gen `Quality`, red on 2026-11-26 at job `links (lychee)` | 2026-11-29 |
| api.securityscorecards.dev | ssg 8.3 (2026-11-25), metadata-gen 7.6 (2026-11-26), http-handle 7.5 (2026-04-27, stale), rssgen 7.1 (2026-11-23); the other nine return no result | 2026-11-29 |
| `gh issue view` 559, 567, 569, 571, 574, 577, 579, 581, 582 | All CLOSED, NOT_PLANNED, 2026-10-23 | 2026-11-29 |

## 12. Family Members

Releases as recorded on 2026-11-29 (`gh release list`, crates.io API); not re-checked.

| Repository | Role | Latest Release | Plan Coverage |
| --- | --- | --- | --- |
| `sebastienrousseau/static-site-generator` | Lead: ssg, the generator and its crates | v0.0.77 (2026-11-26); crates.io 0.0.77 | This plan |
| `sebastienrousseau/frontmatter-gen` | Satellite: front-matter parsing | v0.0.17 on GitHub; crates.io stops at 0.0.12 (F25) | This plan, through P0.12 and P0.15 |
| `sebastienrousseau/html-generator` | Satellite: Markdown to HTML in the compile stage | v0.0.15; `feat/v0.0.16` merged, unreleased | This plan, through P0.12 |
| `sebastienrousseau/http-handle` | Satellite: HTTP serving | v0.0.11; Scorecard stale since 2026-04-27 | This plan, through P0.14 |
| `sebastienrousseau/langweave` | Satellite: language handling | v0.0.4; `feat/v0.0.5` merged, unreleased | This plan, through P0.12 |
| `sebastienrousseau/mdx-gen` | Satellite: Markdown extensions | v0.0.7; `feat/v0.0.8` merged, unreleased | This plan, through P0.12 |
| `sebastienrousseau/metadata-gen` | Satellite: page metadata | v0.0.9; `feat/v0.0.10` merged, unreleased; `main` red (F26) | This plan, through P0.12 and P0.13 |
| `sebastienrousseau/rssgen` | Satellite: feeds (crate `rss-gen`) | v0.0.13; `feat/v0.0.14` merged, unreleased; 5 open code-scanning alerts | This plan, through P0.12, P0.14 and P1.10 |
| `sebastienrousseau/shokunin.github.io` | The ssg website | None; last deployed 2026-10-26 (F43) | This plan, through P0.16 |
| `sebastienrousseau/sitemap-gen` | Satellite: sitemaps | v0.0.7 | This plan, through P1.10 |
| `sebastienrousseau/ssg-themes.github.io` | The theme gallery (26 themes) | v0.0.4 (2026-09-27); CHANGELOG reaches 0.0.9 (F32) | This plan, through P0.17, P0.18 and P2.21 to P2.24 |
| `sebastienrousseau/staticdatagen` | Satellite: the compile stage | v0.0.33; ssg builds against 0.0.32 (F29) | This plan, through P0.15 and P1.25 |
| `sebastienrousseau/staticweaver` | Satellite: the template engine | v0.0.10; staticdatagen builds against 0.0.8 (F29) | This plan, through P0.15 and P2.5 |

The family list for this pass also names `static-site-generator.github.io`, which the previous plan does not mention; it names `shokunin.github.io` as the ssg website. To be reconciled in the accuracy pass.

## 13. Sources

Sources as recorded by the previous plan; not re-checked on 2026-12-09.

- Read "Path to 10/10: Site and ssg Implementation Plan" (ssg half), [https://claude.ai/artifact/RX5PetmQvzfs4wnwU5eG7y](https://claude.ai/artifact/RX5PetmQvzfs4wnwU5eG7y) (read 2026-11-29; doc dated 2026-10-08). Kept: the rule that a 10 is a state a gate proves; every G-track item (G1 to G8) as an item with its stable ID; the gallery site-tier item (done). The site half (S items) belongs to the sebastienrousseau.com plan.
- Read "ssg Next-Generation Audit", [https://claude.ai/artifact/L63yxRmSZES1DqKpWWF7zh](https://claude.ai/artifact/L63yxRmSZES1DqKpWWF7zh) (read 2026-11-29; doc dated 2026-10-08). Kept: the measured stage table (F1, F2), the architecture findings (F4 to F18), the target architecture (M2, M3), the site-versus-ssg migration backlog (M4), the 2027 bar and competitor figures (section 4). Phase 0 moved to Status as Done.
- Read "SSG Theme Scorecard", [https://claude.ai/artifact/5xsTEAYkB8tw2CjE2P3QNc](https://claude.ai/artifact/5xsTEAYkB8tw2CjE2P3QNc) (read 2026-11-29; page dated 2026-09-17). Kept: the gate method and totals (old C12), the three open items (F36, F37, and the 404 gap, now Done). The 22-theme matrix is superseded by P2.22.
- Read "SSG Themes Remediation Report", [https://claude.ai/artifact/HHixByhegsL9TZnW5CSEn4](https://claude.ai/artifact/HHixByhegsL9TZnW5CSEn4) (read 2026-11-29; dated 2026-08-11). Kept: generator defects G-1 to G-4 and blockers as Done evidence; the honesty rule (F31); feature-parity gaps (F34, F35). Islands, multilingual and pagination are now in Kinetic, Lucid, Quill and Stablo per the gallery README.
- Read "SSG Themes Technical Audit", [https://claude.ai/artifact/VRrNBZBYRbWy9kWgoS55ab](https://claude.ai/artifact/VRrNBZBYRbWy9kWgoS55ab) (read 2026-11-29; dated 2026-08-11). Kept: the claims-versus-measurement method, the 2026 landscape (section 4), and the packaging and gates items, all now Done except CMS (P2.21) and verified packages (P2.13).
- Verified bankingonquantum.com on ssg 0.0.77 (added 2026-12-02): the rebuilt `docs/` and `public/` trees, `scripts/post-build.py` and `worker/notFound.js` on bankingonquantum.github.io (PR #23 merged as `cb2afa3`; branch `feat/v0.0.3` at `2d1adb4`), the workers.dev preview, Google Search Console's Page indexing report and the standards repository's `WEBSITE-STANDARD.md` (PR #25). Source of F46 to F56 and of the corrections to WP-N4 and WP-G1.8.
- Read sebastienrousseau.com Python inventory (added 2026-12-02, plan 3): every function in `scripts/**/*.py` at `origin/main` `6defb0ee4`, read and classified as a generator gap, site data or editorial generator, with file and line. Source of the second workaround table, of F60 to F66 and of the corrected F44. Not checked: whether each defect still reproduces on raw ssg 0.0.77.
- Verified third-party reports for bankingonquantum.com (added 2026-12-02, plan 3): Ahrefs Site Audit (crawl of 2026-11-30, health 19 %) and Bing Webmaster Recommendations (2026-12-02, 16 errors, 2 issue types on the main site). Source of F57 to F59 and of the external audit bar.
- Verified draftlib.com on Cloudflare Workers (added 2026-12-05, plan 6): `docs/_headers` from ssg 0.0.77 on draftlib.github.io and `curl -sI` on the live `/` and `/about/`. Source of F71.
- Verified pain001.com in the theme gallery (added 2026-12-05, plan 7): pain001.github.io `741893be` on `feat/v0.0.94`, built with ssg 0.0.77, and two unit tests run on ssg `main` at `56081ea8` in a throwaway worktree. Source of F72.
- Verified oxmllib.com on ssg 0.0.77 (added 2026-12-07, plan 8): its build output, `ssg.toml` and Makefile (oxmllib.github.io PR #8, `f82d008`), with `ai_plugin.rs:134-138` and `copy_template_assets` read in ssg 0.0.77. Source of F73.
- Verified kyberlib.com on ssg 0.0.77 (added 2026-12-12, plan 10): axe-core run with `@axe-core/playwright` on a local build of kyberlib.github.io, and `src/plugins/postprocess/html_fix.rs` read on ssg `main` at `6c023ab9`. Source of F74.
- Claimed competitor figures from talos.tools, dasroot.net and southwellmedia.com (2026), as published; not re-checked.

## 14. Plan History

| Plan Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-11-29 | First plan to the standard, merging the five sources above, checked against ssg `d80b173` (v0.0.77), ssg-themes `f71097b` and ten satellites |
| 2 | 2026-12-02 | Website output findings F46 to F56 from bankingonquantum.com; workaround-to-package table; WP-N7 to WP-N12 added; WP-N4 (root `404.html` only) and WP-G1.8 (`_redirects` 301, no meta-refresh stubs by default) corrected; C9 from 7 to 6 |
| 3 | 2026-12-02 | External audit bar (Google Search Console, Bing, Ahrefs, WAVE, Lighthouse, PageSpeed Insights, feed validators, HTTP Observatory) with a CI gate and a live check per tool; function-level inventory of sebastienrousseau.com's Python, mapped to packages (20,540 generator-gap lines); F44 corrected; F57 to F66 added; WP-N13 to WP-N20 added (N17 deferred, N18 blocked on D14); D14 and D15 added; three new ceilings: backlinks, CrUX field data, other apps under the domain property |
| 4 | 2026-12-02 | Rules for syndicated copies, from correcting 14 Medium stories: F67 (title budget counts the platform suffix; no descriptions scraped from the body) and F68 (copies keep stale `index.html` canonicals) added; WP-N9 gains the suffix-aware title budget and `seo_title` and `seo_description` front matter; WP-N21 (syndication metadata, importer feed and drift check) added to ssg 0.0.79; the external audit bar gains a row for syndicated copies |
| 5 | 2026-12-02 | From the Ahrefs re-crawl of bankingonquantum.com (health 19% to 97%) and the site's v0.0.4 fixes: F69 (JSON-LD has no dates and the wrong URLs and types; one site-wide `lastmod`) and F70 (no internal-link check) added; WP-N22 (structured data from front matter) and WP-N23 (internal link graph check) added to ssg 0.0.79; three rows added to the website workaround table, and a structured-data row to the external audit bar |
| 6 | 2026-12-05 | From moving draftlib.com to Cloudflare Workers, which apply ssg's `_headers`: F71 added (every page gets two CSP headers, so per-page hashes have no effect); WP-N24 (one CSP header per path) added to ssg 0.0.78 beside WP-N10, and to this week's list; C11's evidence names F71, the score unchanged |
| 7 | 2026-12-05 | From porting pain001.com to a gallery theme on ssg 0.0.77: F72 added (the Quality Gate's SRI check pairs the wrong attributes after an apostrophe in an HTML comment, reproduced in both directions on `main` `56081ea8`); WP-N25 added to ssg 0.0.78 and to this week's list; C6's evidence names F72, the score unchanged |
| 8 | 2026-12-07 | From oxmllib.com on ssg 0.0.77: F73 added (no way to serve icons from a CDN; `mcp.json` names ssg's version); F73's fixes folded into WP-N12; two oxmllib.com rows in the workaround table. The previous plan's history table stopped at 7; this row is taken from its status update of 2026-12-07 |
| 9 | 2026-12-09 | Reformatted to the static-site-generator - Plan standard; content and scores carried over, not re-verified. Milestones M1 to M7 regrouped as P0, P1 and P2 with WP IDs kept in brackets; twelve categories mapped onto the five engineering categories and the eight repository-standard categories |
| 10 | 2026-12-12 | From kyberlib.com on ssg 0.0.77: F74 added (every table's scroll wrapper carries the same accessible name, so pages with several tables fail axe-core's `landmark-unique`); its fix folded into P1.14 (WP-N14); scores unchanged |
