[![test](https://github.com/luisguirc/ti4-leaderboard/actions/workflows/test.yml/badge.svg?branch=main)](https://github.com/luisguirc/ti4-leaderboard/actions/workflows/test.yml)

[Click here to view the leaderboard.](https://luisguirc.github.io/ti4-leaderboard/leaderboard)

Se você quiser adicionar jogos ao leaderboard, posso te adicionar como colaborador ao projeto. É só editar o arquivo `games.txt` e abrir um pull request. Para instruções sobre como preencher o arquivo, consulte https://github.com/acodcha/ti4-echelon.

Caso você queira, também pode fazer um fork desse projeto, e preencher com os dados do seu grupo. Posso ajudar a configurar ;)

Os workflows usam o gerador `luisguirc/ti4-echelon` no commit
`f0b44eeedce6cf2c590ab5989567df459d83bf3c`, com os patches
`patches/twilight-fall-factions.patch` e `patches/game-categories.patch`.
Ao gerar localmente, aplique ambos no checkout do gerador antes de compilar.
As fontes e os critérios da importação mais recente
estão em [imports/2026-12-11.md](imports/2026-12-11.md).

Cada jogo tem um modo (free-for-all ou alliance) e uma categoria independente:
Prophecy of Kings, Thunder's Edge ou Twilight's Fall. **Jogos de Twilight's Fall
aparecem no histórico, mas não entram nos ratings, nas estatísticas de jogadores
e facções nem nos gráficos.** Consulte [CATEGORIES.md](CATEGORIES.md) para o
formato e os critérios de classificação.

This work is maintained by Alexandre Coderre-Chabot (https://github.com/acodcha) and licensed under the MIT License. For more details, see the `LICENSE` file or https://mit-license.org. This work is based on the Twilight Imperium 4th Edition board game by Fantasy Flight Games. The contents, copyrights, and trademarks of everything involving Twilight Imperium 4th Edition are exclusively held by Fantasy Flight Games; I make no claim to any of these in any way.
