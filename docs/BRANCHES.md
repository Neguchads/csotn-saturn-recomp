# Chad Branch Governance v1.0 — CSOTN Saturn

Keep main (owner-approved public export) and development (reviewed integration) permanent. Target zero to three active human topics; seven total active human/permanent refs only as a documented exception. Review inactivity after seven days. Use short English lowercase kebab-case names, e.g. fix/render, fix/saves, ci/checks, docs/home. Existing names and active PR heads are grandfathered; do not rename mid-review. Bot and approved recovery refs are outside the human topic budget.

Keep the three active Dependabot PRs #20/#21/#22 intact; review current target and exact-head checks before any owner-approved public change. Prioritize semantic comparison of legacy CI branches before cleanup. Never assume a closed PR or ancestry alone proves content/provenance preservation. Only the owner may approve and perform ref cleanup after confirming exact remote tips, no dependent PRs, equivalence and recovery. Agents cannot delete refs or modify administration. No force push or direct permanent writes.

Require PR-based development integration, applicable CI, resolved discussions, independent review where required, provenance and owner-only release approval. Preserve the separate public export boundary and upstream attribution; no ROM, BIOS, private saves, generated disc code or private map markers. Synthetic/offscreen tests do not certify campaign or performance. Both permanent refs were reported unprotected at the checkpoint; verify and configure actual rules through owner-managed GitHub administration, not by inference from this policy.

Machine-readable advisory policy: .github/branch-governance.json. No new agent authority.

## Recovery inventory — 2026-12-07

Development baseline 25d01f78918dfb841a2f751a735a849826a30b55. All refs retained.

| Ref | Exact tip | Protection |
| --- | --- | --- |
| `automation/security-ci-licenses-20261123` | `34d8209622454e19c3623262a3c5f9e4f416e581` | not reported protected |
| `ci/advanced-quality-callers-20261124` | `f118cdc3f83f8e39f77d2fd6c9928840fe71eab0` | not reported protected |
| `ci/finalize-supply-chain-20261124` | `259633832d0b6fcc77f9d4bf6950e069bea61eb4` | not reported protected |
| `ci/stage1-codeql-regression-cache-20261124` | `6d05b54463751820bea007e8470bf81f41b051ac` | not reported protected |
| `ci/stage2-e2e-release-provenance-20261124` | `51122cfd3469852475d1cbc07bf579c66f76e0d4` | not reported protected |
| `ci/windows-source-homologation-20261124` | `8b9ee2a5782e40ae6193bced50e87d71adbb064c` | not reported protected |
| `dependabot/github_actions/actions/upload-artifact-7.0.2` | `f307d25814f5590cfd316117ca0878583af36b13` | not reported protected |
| `dependabot/github_actions/actions-minor-patch-cdcc40bd37` | `e8c77eab6f0b5744c882273ed167ec8854a52827` | not reported protected |
| `dependabot/pip/python-minor-patch-2bb2f02ec4` | `42ec72ec5f02fbec7b021f32e63c77372917dc49` | not reported protected |
| `development` | `25d01f78918dfb841a2f751a735a849826a30b55` | not reported protected |
| `feat/autoverify-final-release` | `87e28ab6cbc11daa6afa5bc65d5fa96fe901bde9` | not reported protected |
| `main` | `c0a656d66f3663d2f646cdcca65ec3d66e16149a` | not reported protected |
