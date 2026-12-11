"""Verify that recording a Twilight's Fall game cannot affect statistics or plots."""

import argparse
import re
import subprocess
import tempfile
from pathlib import Path


def run(generator, games, output):
    subprocess.run([str(generator), '--games', str(games), '--leaderboard', str(output)],
                   check=True, stdout=subprocess.DEVNULL)


def statistics_section(markdown):
    return markdown.split('# Players\n', 1)[1].split('# Games\n', 1)[0]


def verify_case(generator, games):
    blocks = re.split(r'\n\s*\n', games.strip())
    categories = [re.search(r'category=([a-z-]+)', block.splitlines()[0])[1]
                  for block in blocks]
    assert set(categories) <= {'prophecy-of-kings', 'thunders-edge', 'twilights-fall'}
    without_twilight = [block for block in blocks
                       if 'category=twilights-fall' not in block.splitlines()[0]]

    with tempfile.TemporaryDirectory(prefix='ti4-category-test-') as folder:
        root = Path(folder)
        all_input = root / 'all-games.txt'
        ranked_input = root / 'ranked-games.txt'
        all_input.write_text(games, encoding='utf-8', newline='\n')
        ranked_input.write_text('\n\n'.join(without_twilight) + '\n',
                                encoding='utf-8', newline='\n')
        all_output, ranked_output = root / 'all', root / 'ranked'
        run(generator, all_input, all_output)
        run(generator, ranked_input, ranked_output)
        all_markdown = (all_output / 'README.md').read_text()
        ranked_markdown = (ranked_output / 'README.md').read_text()
        assert statistics_section(all_markdown) == statistics_section(ranked_markdown)
        assert '| **Category** | **Mode** |' in all_markdown
        games_table = all_markdown.split('# Games\n', 1)[1].split('# License\n', 1)[0]
        assert len(re.findall(r'^\| \d+ \|', games_table, re.MULTILINE)) == len(blocks)
        assert f"{len(without_twilight)} non-Twilight's Fall games" in all_markdown
        for block, category in zip(blocks, categories):
            date = block.split()[0]
            label = {'prophecy-of-kings': 'Prophecy of Kings',
                     'thunders-edge': "Thunder's Edge", 'twilights-fall': "Twilight's Fall"}[category]
            assert f'| {date} | {label} |' in games_table

        all_data = {path.relative_to(all_output) for path in all_output.rglob('*.dat')}
        ranked_data = {path.relative_to(ranked_output) for path in ranked_output.rglob('*.dat')}
        assert all_data == ranked_data
        for relative in all_data:
            assert (all_output / relative).read_bytes() == (ranked_output / relative).read_bytes(), relative
        plots = list(all_output.rglob('*.png'))
        assert plots
        assert len(plots) == len(list(ranked_output.rglob('*.png')))
        for plot in plots:
            relative = plot.relative_to(all_output)
            assert plot.read_bytes() == (ranked_output / relative).read_bytes(), relative

    print(f'PASS: {len(blocks)} recorded games, {len(without_twilight)} rated games; '
          f'summaries, all rating/duration data, and {len(plots)} plots match the input without Twilight\'s Fall.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('generator', type=Path)
    parser.add_argument('--games', type=Path, default=Path('games.txt'))
    args = parser.parse_args()
    generator = args.generator.resolve()
    verify_case(generator, args.games.read_text(encoding='utf-8'))
    # A game excluded from the middle must not affect later ratings or indices.
    verify_case(generator, '''2026-01-03 free-for-all 10 9h00m category=thunders-edge
1st Bob 10 Clan of Saar
2nd Alice 8 Empyrean
3rd Carol 6 Arborec

2026-01-02 free-for-all 10 12h00m category=twilights-fall
1st Newcomer 10 A Sickening Lurch
2nd Alice 9 El Nen Janovet

2026-01-01 free-for-all 10 8h00m category=prophecy-of-kings
1st Alice 10 Empyrean
2nd Bob 8 Clan of Saar
''')


if __name__ == '__main__':
    main()
