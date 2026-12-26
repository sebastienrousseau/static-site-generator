<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# docs-site

Hosting for docs.static-site-generator.com, the rustdoc API reference of
this workspace, on Cloudflare Workers static assets (no Worker script).

| File | Purpose |
| :--- | :--- |
| `wrangler.jsonc` | `ssg-docs-preview` on workers.dev; `--env production` is `ssg-docs` on `docs.static-site-generator.com/*` |
| `_redirects` | `/` and `/index.html` to `/ssg/index.html` with a 301, in place of a meta-refresh page |
| `_headers` | Content Security Policy and the other security headers; long caching for `static.files/` |
| `404.html` | The page a missing URL answers with, status 404, `noindex` |

`.github/workflows/docs-cloudflare.yml` runs
`cargo doc --no-deps --all-features --workspace`, copies these files into
`target/doc/`, checks the Workers limits (100,000 files, 25 MiB each),
and deploys: `feat/**` branches to the preview, `main` to production.

The repository needs the `CLOUDFLARE_API_TOKEN` and
`CLOUDFLARE_ACCOUNT_ID` secrets.

To try it locally:

```sh
cargo doc --no-deps --all-features --workspace
cp deploy/docs-site/_headers deploy/docs-site/_redirects deploy/docs-site/404.html target/doc/
npx wrangler@4.168.0 dev -c deploy/docs-site/wrangler.jsonc
```
