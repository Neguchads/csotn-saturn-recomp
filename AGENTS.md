# Continuity

[English](#english) | [Português](#portugues)

<a id="english"></a>

Read HANDOFF.md, ROADMAP.md and docs/SETUP.md. The maintained engine and generator are in engine/.
Preserve upstream attribution/licenses and existing tests. Do not open the game/windows or run
the campaign without an explicit request. Use synthetic fixtures and offscreen graphics only for
code tests. Keep normal room saves; the personal playthrough is not a fixture. Savestates are out of scope.

Do not version ROMs, BIOS, extracted files, disc-generated C++, saves, dumps, game images, tokens,
private exports or sotn_map_markers.local.h. scripts/check_repository.py checks the staged index.
Do not claim a complete campaign/60 FPS based on builds or code tests.

Maintain public documentation in the same file with English first and Brazilian Portuguese below.
Keep commands, paths, attribution and validation limits equivalent between languages.

---

<a id="portugues"></a>

# Continuidade

Leia HANDOFF.md, ROADMAP.md e docs/SETUP.md. O motor e o gerador mantidos estão em engine/.
Preserve atribuições/licenças upstream e testes existentes. Não abra jogo/janela nem execute
campanha sem pedido explícito. Use somente fixtures sintéticas e gráficos offscreen para testes
de código. Saves normais nas salas; partida pessoal não é fixture. Savestate fora do escopo.

Não versionar ROM, BIOS, extrações, C++ gerado do disco, saves, dumps, imagens do jogo, tokens,
exports privados ou sotn_map_markers.local.h. scripts/check_repository.py confere o índice.
Não prometer campanha integral/60FPS com base em build ou testes de código.


Mantenha a documentação pública no mesmo arquivo, inglês primeiro e português do Brasil abaixo.
Preserve comandos, caminhos, atribuições e limites de validação equivalentes entre os idiomas.


## Branch lifecycle / Ciclo de branches

Follow [Chad Branch Governance](docs/BRANCHES.md). Preserve the public export boundary, existing evidence gates and upstream licenses. Agents must not delete refs or change administrative settings.

Siga [Chad Branch Governance](docs/BRANCHES.md). Preserve os limites da exportação pública, as validações e licenças upstream. Agentes não podem excluir refs nem modificar configurações administrativas.
