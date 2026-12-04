"""Exact author evidence; failures raise under optimized Python too."""

from pathlib import Path
import sys
REPO = next(p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file())
BANK = REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'assets'
sys.path.insert(0, str(REPO / 'wiki/theory/models_computation/L10949_coupled_reader_bank_separators/evidence' / 'util'))
D = Path(__file__).resolve().parents[1] / 'assets'
O = Path(__file__).resolve().parents[1] / 'output'
O.mkdir(exist_ok=True)

from pathlib import Path
import json

def need(x, msg):
    if not x:
        raise AssertionError(msg)

def T(n):
    return (3 * n + 1) // 2 if n % 2 else n // 2

def native(n, word):
    for bit in word:
        need(n > 1 and n % 2 == int(bit), 'native whole-source path')
        n = T(n)
    return n

def read(g, bitwidth, rstar, ch, msb, out, sw):
    if int(g % (1 << bitwidth) == rstar) != ch:
        return 0
    b = [int(c) for c in bin(g >> bitwidth)[2:]]
    if not msb:
        b.reverse()
    x, y = (1, 0)
    for d in b:
        d ^= sw
        x, y = ((1 + d) * x + y + 1, x + y + 1)
    return (x, y)[out]
allout = []
for p, q, rstar, AA, BB, words in [(9, 8, 7, 2, -5, ['110', '101']), (2187, 2048, 221, 128, -17, ['11110111000', '11110110100'])]:
    residues = [0]
    mod = 1
    for _ in range(6):
        mod *= q
        inv = pow(p, -1, mod)
        residues = [(q * r - e) * inv % mod for r in residues for e in (0, 1)]
    rows = []
    for r in residues:
        g = r + mod
        need(g % q in (0, rstar), 'source guard')
        e = int(g % q == rstar)
        gp = (p * g + e) // q
        need(gp % q in (0, rstar), 'target guard')
        n = AA * g + BB
        np = AA * gp + BB
        need(native(n, words[e]) == np, 'actual transformed block edge')
        h = g
        nn = n
        for _ in range(6):
            ee = int(h % q == rstar)
            need(h % q in (0, rstar), 'all survivor guards')
            h = (p * h + ee) // q
            nn = native(nn, words[ee])
            need(nn == AA * h + BB, 'paired six-block orbit')
        rows.append((g, gp, n, np))
    stats = []
    for ch in (0, 1):
        for msb in (False, True):
            for out in (0, 1):
                for sw in (0, 1):
                    vals = [read(g, q.bit_length() - 1, rstar, ch, msb, out, sw) - read(h, q.bit_length() - 1, rstar, ch, msb, out, sw) for g, h, n, np in rows]
                    bad = [i for i, v in enumerate(vals) if v < 0]
                    stats.append({'channel': ch, 'msb': msb, 'output': out, 'swap_digits': sw, 'negative': len(bad), 'positive': sum((v > 0 for v in vals)), 'zero': sum((v == 0 for v in vals)), 'counterexample': None if not bad else {'g': rows[bad[0]][0], 'g_next': rows[bad[0]][1], 'n': rows[bad[0]][2], 'n_next': rows[bad[0]][3], 'drop': vals[bad[0]]}})
    need(all((x['negative'] > 0 for x in stats)), 'each tested feature fails individually')
    allout.append({'p': p, 'q': q, 'rows': len(rows), 'depth': 6, 'columns': stats, 'scope': 'individual candidate failures, not exclusion of their cone'})
json.dump(allout, open(O / 'alphabet_readouts.json', 'w'), indent=2)
for d in allout:
    print(d['p'], d['q'], 'PASS', len(d['columns']), 'individual readouts have exact failures on', d['rows'], 'paired six-block survivors')
    print('negative-channel escape', next((c for c in d['columns'] if (c['channel'], c['msb'], c['output'], c['swap_digits']) == (1, False, 0, 0))))
