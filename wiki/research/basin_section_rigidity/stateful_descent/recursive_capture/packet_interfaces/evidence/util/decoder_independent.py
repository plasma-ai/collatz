"""Direct word enumeration independent of both fixed-count decoders."""

from symbolic_decoder import at_k, materialize, compile_B, eventual
from coupled_runs import affine, head_query, replay
from fractions import Fraction as F
from pathlib import Path
import json, time, random

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)
start = time.monotonic()
queries = {}
maxb = 0
for B in ('p', 'u', 'up', 'uu', 'uop'):
    for k in range(1, 9):
        f = 'p' + 'o' * k + B
        a, b, C = affine(f)
        z = F(C - 2 * 3**a, 2**b)
        queries[k, B] = dict(z=z, a=a, b=b, found=set())
        maxb = max(maxb, b + 3)
by_z = {}
for key, row in queries.items():
    by_z.setdefault(row['z'], []).append(key)
p3 = [3**a for a in range(maxb + 1)]
stack = [('', 0, 0, 0)]
nodes = 0
while stack:
    word, a, b, C = stack.pop()
    nodes += 1
    if not word.startswith('ou'):
        z = F(C - 2 * p3[a], 2**b)
        for key in by_z.get(z, []):
            row = queries[key]
            da = a - row['a']
            db = b - row['b']
            if db >= 0 and da >= 1 and (2 * db - 3 * da < 0):
                row['found'].add((da, db, word))
    for ch, db in (('o', 1), ('u', 2), ('p', 2)):
        if b + db > maxb:
            continue
        aa = a + (ch != 'p')
        CC = 3 * C if ch == 'o' else (3 * C if ch == 'u' else C) + 2**b
        stack.append((word + ch, aa, b + db, CC))
for (k, B), row in queries.items():
    actual = {(r['da'], r['db'], materialize(r, k)) for r in at_k(B, k)}
    if row['found'] != actual:
        raise ValueError(('direct word mismatch', k, B, row['found'], actual))
rng = random.Random(5820)
replays = []
tested = 0
for length in (4, 8, 16, 32, 64):
    for _ in range(24):
        B = rng.choice('up') + ''.join((rng.choice('oup') for _ in range(length - 1)))
        tested += 1
        compiled = compile_B(B)
        for row in compiled:
            if not row['family']:
                continue
            k = max(row['cutoff'], 19)
            h = materialize(row, k)
            f = 'p' + 'o' * k + B
            af, bf, C = affine(f)
            r = max(2, row['rmin'])
            mod = 2**bf
            xres = (-C * pow(3**af, -1, mod) - 1) % mod
            q = (xres + 3) * pow(pow(9, r, mod), -1, mod) % mod or mod
            n = q * 8**r - 3
            x = q * 9**r - 3

            def st(z):
                if z % 2:
                    return ((3 * z + 1) // 2, 'o')
                if z % 4 == 0:
                    return (3 * z // 4, 'u')
                return ((z - 2) // 4, 'p')

            for c in f:
                x, ch = st(x)
                if c != ch:
                    raise ValueError('literal forward')
            y = x
            H = ''.join(({'o': 'V', 'u': 'U', 'p': 'P'}[c] for c in h[::-1])) + 'UV' * (
                r - row['rmin']
            )
            for c in H:
                if c == 'P':
                    z = 4 * x + 2
                elif c == 'U':
                    if x % 3:
                        raise ValueError('literal U')
                    z = 4 * x // 3
                else:
                    if x % 3 != 2:
                        raise ValueError('literal V')
                    z = (2 * x - 1) // 3
                if st(z)[0] != x:
                    raise ValueError('literal inverse edge')
                x = z
            if x + 3 != F(row['price']) * (n + 3) or not 0 <= x < n:
                raise ValueError('literal original payment')
            replays.append(dict(B=B, k=k, r=r, q=q, n=n, m=x, y=y, price=row['price']))
        compile_B.cache_clear()
        eventual.cache_clear()
out = dict(
    direct_word_nodes=nodes,
    binary_cost=maxb,
    complete_query_comparisons=len(queries),
    random_suffixes=tested,
    literal_certificates=replays,
    seconds=time.monotonic() - start,
)
(HERE / 'decoder_independent.json').write_text(json.dumps(out, indent=2))
print(
    json.dumps(
        {
            key: len(value) if key == 'literal_certificates' else value
            for key, value in out.items()
        }
    )
)
