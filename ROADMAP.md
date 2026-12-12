<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Static Site Generator (SSG) Roadmap

The current implementation plan, scored audit, decisions, and release milestones live in [`docs/IMPLEMENTATION-PLAN.md`](docs/IMPLEMENTATION-PLAN.md).

## Strategic Thesis

`static-site-generator` moves security, accessibility, internationalisation, and agent-discovery guarantees into compile-time build gates in a single Rust binary (`#![forbid(unsafe_code)]`, Tokio-free Rayon orchestration, hash-based CSP/SRI, WCAG 2.2 AA validation, CycloneDX SBOM, and ClusterFuzzLite continuous fuzzing).

See [`docs/IMPLEMENTATION-PLAN.md`](docs/IMPLEMENTATION-PLAN.md) for active P0, P1, and P2 work packages and decision records.
