"""Construct a rounded target from one source and price every retained cut."""
from .common import require
from fractions import Fraction as F
from .common import data, phases, cycle, word_of
from .geometric import word as gap_word
from .midpoint import rounded, gaps_of, necklace
from .common import splice, canonical_seed, step

def construct(src, d):
    gaps = gaps_of(word_of(src))
    A, S, Q = data(word_of(src))
    D = Q - A
    for r in range(1, len(gaps)):
        for b in rounded(gaps, r):
            if necklace(b) == necklace(gaps):
                continue
            w = gap_word(b)
            AA, SS, QQ = data(w)
            require((AA, QQ) == (A, Q), '(AA, QQ) == (A, Q)')
            if d * SS % D:
                continue
            vals = phases(w, d)
            if not 0 < min(vals) or not max(vals) < max(src):
                continue
            if all((a == 2 for a in b)):
                continue
            require(all((v.denominator == 1 for v in vals)), 'all((v.denominator == 1 for v in vals))')
            tgt = [int(v) for v in vals]
            require(word_of(tgt) == w, 'word_of(tgt) == w')
            return (r, b, tgt)
    return None

def certificates(src, tgt, d):
    ws, wt = (word_of(src), word_of(tgt))
    out = []
    for j, z in enumerate(tgt):
        if not z % 2:
            continue
        w = wt[j:] + wt[:j]
        for lr in range(1, min(len(src), len(tgt))):
            U, R = (w[:-lr], w[-lr:])
            for i, m in enumerate(src):
                if not (ws[i:] + ws[:i]).startswith(R):
                    continue
                end = (i + lr) % len(src)
                rot = src[end:] + src[:end]
                e, y, c = canonical_seed(U, d)
                rec = splice(d, rot, len(src) - lr, U, y)
                require(rec['Z'] == z and rec['in_interval'] and rec['E_div'], "rec['Z'] == z and rec['in_interval'] and rec['E_div']")
                val = y
                cost = y
                for bit in U:
                    require(val % 2 == int(bit), 'val % 2 == int(bit)')
                    val = step(val, d)
                    cost = max(cost, val)
                require(val == c and c == 2 ** (e - len(U)), 'val == c and c == 2 ** (e - len(U))')
                require(all((step(v, d) == rec['target'][(j + 1) % len(rec['target'])] for j, v in enumerate(rec['target']))), "all((step(v, d) == rec['target'][(j + 1) % len(rec['target'])] for j, v in enumerate(rec['target'])))")
                out.append((cost, y, lr, e, rec))
    require(out, 'out')
    return sorted(out, key=lambda r: (r[0], r[1]))

def concise(row):
    cost, y, lr, e, rec = row
    A, S, Q = data(rec['U'])
    d = rec['d']
    result = {k: v for k, v in rec.items() if k not in ('y', 'c', 'E', 't', 'target')}
    result.update(retained_length=lr, seed_exponent=e, seed_formula=f'(2^{e}-{d * S})/{A}', seed_bits=y.bit_length(), endpoint_exponent=e - len(rec['U']), prefix_cost_bits=cost.bit_length(), signed_carry_sign=(rec['t'] > 0) - (rec['t'] < 0), signed_carry_formula=f"({rec['Z']}-seed)/{Q}", target=rec['target'])
    if y.bit_length() < 100:
        result.update(seed=y, prefix_cost=cost, carry=rec['t'])
    return result

def main():
    d = 233
    src = cycle(1663, d)
    r, b, tgt = construct(src, d)
    print('source-only-construction', dict(source=src, shift=r, rounded_gaps=b, target=tgt), flush=True)
    rows = certificates(src, tgt, d)
    print('priced-proper-arcs', len(rows), 'best', concise(rows[0]), flush=True)
    i = src.index(max(src))
    end = (i + 1) % len(src)
    rot = src[end:] + src[:end]
    j = tgt.index(min(tgt))
    w = word_of(tgt)[j:] + word_of(tgt)[:j]
    require(w[-1] == '0', "w[-1] == '0'")
    e, y, c = canonical_seed(w[:-1], d)
    rec = splice(d, rot, len(src) - 1, w[:-1], y)
    cost = y
    z = y
    for bit in w[:-1]:
        z = step(z, d)
        cost = max(cost, z)
    print('maximum-cut', concise((cost, y, 1, e, rec)), flush=True)
