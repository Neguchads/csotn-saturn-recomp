# Branch governance / Governança de branches

[English](#english) | [Português](#portugues)

<a id="english"></a>

# Chad Branch Governance v1.0 — CSOTN Saturn

Keep main (owner-approved public export) and development (reviewed integration) permanent. Target zero to three active human topics; seven total active human/permanent refs only as a documented exception. Review inactivity after seven days. Use short English lowercase kebab-case names, e.g. fix/render, fix/saves, ci/checks, docs/home. Existing names and active PR heads are grandfathered; do not rename mid-review. Bot and approved recovery refs are outside the human topic budget.

Keep the three active Dependabot PRs #20/#21/#22 intact; review current target and exact-head checks before any owner-approved public change. Prioritize semantic comparison of legacy CI branches before cleanup. Never assume a closed PR or ancestry alone proves content/provenance preservation. Only the owner may approve and perform ref cleanup after confirming exact remote tips, no dependent PRs, equivalence and recovery. Agents cannot delete refs or modify administration. No force push or direct permanent writes.

Require PR-based development integration, applicable CI, resolved discussions, independent review where required, provenance and owner-only release approval. Preserve the separate public export boundary and upstream attribution; no ROM, BIOS, private saves, generated disc code or private map markers. Synthetic/offscreen tests do not certify campaign or performance. Both permanent refs were reported unprotected at the checkpoint; verify and configure actual rules through owner-managed GitHub administration, not by inference from this policy.

Machine-readable advisory policy: docs/branch-governance.json. No new agent authority.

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

---

## Read-only policy validation

Vendored from CHAD reference commit `06bcd5f3694ee05420798760f80ec03824482c86`. Run `python scripts/branch_governance.py docs/branch-governance.json`; optional `--inventory` accepts a JSON list of unique branch names. Existing CI runs seven contract tests. Reports are advisory, not deletion approval, equivalence proof or settings enforcement. Keep local exceptions and stronger gates.

<a id="portugues"></a>

# Chad Branch Governance v1.0 — CSOTN Saturn

Mantenha main (exportação pública aprovada pelo proprietário) e development (integração revisada) permanentes. Meta de zero a três branches humanas temporárias, com até sete refs humanas/permanentes somente mediante exceção documentada. Revise inatividade após sete dias. Use nomes curtos em inglês, minúsculos e kebab-case, como fix/render, fix/saves, ci/checks e docs/home. Preserve nomes existentes e heads de PRs em andamento. Bots e refs de recuperação aprovadas ficam fora da meta.

Preserve os PRs Dependabot #20/#21/#22; revise destino e checks do SHA exato antes de alteração pública aprovada pelo proprietário. Compare semanticamente as branches legadas de CI antes da limpeza. PR fechado ou ancestralidade não comprovam equivalência e procedência. Somente o proprietário pode autorizar e executar exclusão após verificar SHA remoto, dependências de PR, equivalência, procedência e recuperação. Agentes não excluem refs nem alteram administração. Sem force push ou push direto nas permanentes.

Exija integração por PR em development, CI aplicável, discussões resolvidas, revisão independente quando obrigatória, procedência e aprovação humana para release. Preserve a separação da exportação pública e as licenças upstream; sem ROM, BIOS, saves privados, código gerado do disco ou marcadores privados. Testes sintéticos/offscreen não certificam campanha nem desempenho. As permanentes foram reportadas sem proteção neste checkpoint; verifique e configure as regras reais na administração do GitHub, sem inferir proteção deste documento.

Configuração consultiva: docs/branch-governance.json. Sem novas autorizações para agentes.

## Inventário de recuperação — 2026-12-07

Base de development 25d01f78918dfb841a2f751a735a849826a30b55. Todas as refs preservadas.

| Ref | SHA exato | Proteção |
| --- | --- | --- |
| `automation/security-ci-licenses-20261123` | `34d8209622454e19c3623262a3c5f9e4f416e581` | não reportada como protegida |
| `ci/advanced-quality-callers-20261124` | `f118cdc3f83f8e39f77d2fd6c9928840fe71eab0` | não reportada como protegida |
| `ci/finalize-supply-chain-20261124` | `259633832d0b6fcc77f9d4bf6950e069bea61eb4` | não reportada como protegida |
| `ci/stage1-codeql-regression-cache-20261124` | `6d05b54463751820bea007e8470bf81f41b051ac` | não reportada como protegida |
| `ci/stage2-e2e-release-provenance-20261124` | `51122cfd3469852475d1cbc07bf579c66f76e0d4` | não reportada como protegida |
| `ci/windows-source-homologation-20261124` | `8b9ee2a5782e40ae6193bced50e87d71adbb064c` | não reportada como protegida |
| `dependabot/github_actions/actions/upload-artifact-7.0.2` | `f307d25814f5590cfd316117ca0878583af36b13` | não reportada como protegida |
| `dependabot/github_actions/actions-minor-patch-cdcc40bd37` | `e8c77eab6f0b5744c882273ed167ec8854a52827` | não reportada como protegida |
| `dependabot/pip/python-minor-patch-2bb2f02ec4` | `42ec72ec5f02fbec7b021f32e63c77372917dc49` | não reportada como protegida |
| `development` | `25d01f78918dfb841a2f751a735a849826a30b55` | não reportada como protegida |
| `feat/autoverify-final-release` | `87e28ab6cbc11daa6afa5bc65d5fa96fe901bde9` | não reportada como protegida |
| `main` | `c0a656d66f3663d2f646cdcca65ec3d66e16149a` | não reportada como protegida |

## Validação consultiva

Código da revisão CHAD `06bcd5f3694ee05420798760f80ec03824482c86`. Execute `python scripts/branch_governance.py docs/branch-governance.json`; a opção `--inventory` recebe lista JSON de nomes únicos. Sete testes no CI existente. Relatório consultivo, sem aprovação de exclusão, prova de equivalência ou aplicação administrativa. Preserve exceções locais e regras mais fortes.
