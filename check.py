from pathlib import Path
import re

root = Path(__file__).resolve().parent
html = (root / 'dist/index.html').read_text()
js = (root / 'public/legacy.js').read_text()
assert 'Happy Birthday</span><em class="title-line">Eva' in html, 'Eva’s opening title is missing'
assert '<html lang="en">' in html and '10 December' in html
assert all(f"'{word}'" in js for word in ('eating', 'movies', 'singing', 'fuggler', 'sunflower', 'dancing', 'karaoke'))
assert len(re.findall(r'class="memory-card ', html)) == 6
cards = re.findall(r'<button class="memory-card .*?</button>', html, re.S)
assert 'eva-memory-5.jpeg' in cards[4] and 'My eyes were only on you that day.' in cards[4]
assert 'eva-memory-7.jpeg' in cards[5] and 'eva-memory-6.jpeg' not in html
assert len(list((root / 'public/assets').glob('*.mp3'))) == 3
assert 'Can’t believe how many little memories' in html and 'for the wish:' not in html
assert 'I hope 18 treats you well' in html and 'afriena' in html
assert 'and something that reminds you why it was all worth it.' in html
assert "pinValue === '1210'" in js
size = int(re.search(r'const size = (\d+)', js)[1])
cells = {}
words = re.findall(r"word: '([A-Z]+)', row: (\d+), col: (\d+), dr: (-?\d+), dc: (-?\d+)", js)
assert {w[0] for w in words} == {'MIDNIGHT', 'UNFORGETTABLE', 'BELOVED'}
for word, row, col, dr, dc in words:
    for i, letter in enumerate(word):
        point = int(row) + i * int(dr), int(col) + i * int(dc)
        assert all(0 <= n < size for n in point)
        assert cells.setdefault(point, letter) == letter, 'Word placements conflict'
for text in (html, js, (root / 'app/page.jsx').read_text(), (root / 'app/globals.css').read_text()):
    assert not re.search(r'dlynn|billie eilish|2709|kuliner', text, re.I)
    for asset in set(re.findall(r'assets/[\w.-]+', text)):
        assert (root / 'public' / asset).is_file(), asset
print('Eva content, puzzle placements and local assets: OK')
