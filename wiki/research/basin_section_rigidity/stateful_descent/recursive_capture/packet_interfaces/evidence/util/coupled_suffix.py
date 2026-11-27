"""Seek a genuine two-variable affine identity, then replay it literally."""

from coupled_runs import affine, head_query, runs, replay
from pathlib import Path
from fractions import Fraction as F
import time, json

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def words(budget):
    stack = [('u', 2), ('p', 2)]
    while stack:
        word, b = stack.pop()
        yield word
        for ch, bc in (('o', 1), ('u', 2), ('p', 2)):
            if b + bc <= budget:
                stack.append((word + ch, b + bc))


def run_vector(word):
    rr, last = runs(word)
    return (''.join((x[0] for x in rr)), [x[1] for x in rr] + [last])


def template(B, row, k=17, l=23):
    pat, v = run_vector(row['h'])
    others = []
    for kk, ll in ((k + 1, l), (k, l + 1)):
        hits = []
        for h in head_query('p' + 'o' * kk + 'u' + 'o' * ll + B):
            p, w = run_vector(h['h'])
            if p == pat and (h['da'], h['db']) == (row['da'], row['db']):
                hits.append(w)
        others.append(hits)
    out = []
    for vk in others[0]:
        for vl in others[1]:
            expr = []
            for a, b, c in zip(v, vk, vl):
                ak, al = (b - a, c - a)
                if ak not in (0, 1) or al not in (0, 1):
                    break
                expr.append((ak, al, a - ak * k - al * l))
            else:
                samples = []
                for kk, ll in ((9, 13), (11, 5), (29, 31), (18, 24)):
                    lens = [a * kk + b * ll + c for a, b, c in expr]
                    if min(lens) < 0:
                        break
                    h = ''.join(
                        (
                            'o' * length + (pat[i] if i < len(pat) else '')
                            for i, length in enumerate(lens)
                        )
                    )
                    f = 'p' + 'o' * kk + 'u' + 'o' * ll + B
                    ah, bh, ch = affine(h)
                    af, bf, cf = affine(f)
                    if (ah - af, bh - bf) != (row['da'], row['db']):
                        break
                    if F(ch - 2 * 3**ah, 2**bh) != F(cf - 2 * 3**af, 2**bf):
                        break
                    samples.append(replay(kk, ll, B, dict(row, h=h)))
                else:
                    out.append(dict(pattern=pat, runs=expr, head=row, samples=samples))
    return out


start = time.monotonic()
first = []
checked = 0
hits = 0
for B in words(16):
    checked += 1
    rows = head_query('p' + 'o' * 17 + 'u' + 'o' * 23 + B)
    if not rows:
        continue
    hits += 1
    if len(first) < 12:
        temps = []
        for row in rows:
            temps += template(B, row)
        if temps:
            first.append(dict(B=B, templates=temps))
            print(
                json.dumps(
                    dict(
                        B=B,
                        templates=[
                            dict(
                                pattern=t['pattern'],
                                runs=t['runs'],
                                price=t['head']['price'],
                            )
                            for t in temps
                        ],
                    )
                ),
                flush=True,
            )
    if len(first) >= 12:
        break
out = dict(
    checked=checked,
    paying_suffixes_seen=hits,
    first=first,
    seconds=time.monotonic() - start,
    complete_suffix_enumeration=len(first) < 12,
    scope='Suffixes beginning u or p, binary cost at most 16; an early stop at 12 successful templates would be marked incomplete',
)
(HERE / 'coupled_suffix.json').write_text(json.dumps(out, indent=2))
print(json.dumps({k: v for k, v in out.items() if k != 'first'}))
