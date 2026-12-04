"""Short finite certificate for the conditional R2 K1 exclusion.

This checks only the finite local word implication and the five eight-bit
initial residues. The mathematical proof and exact hypotheses are in
resonance.md. It is author evidence, not an independent review.
"""
from tools import Checker
_CHECKER = Checker(quiet=True)

def require(condition, message):
    if not _CHECKER.check(str(message), bool(condition)):
        raise ArithmeticError(str(message))
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import json
BASE = Path(__file__).resolve().parents[1] / 'output'

def affine(word):
    p, c = (Q(1), Q(0))
    for e in word:
        p, c = (3 * p / 2 ** e, (3 * c + 1) / 2 ** e)
    return (p, c)

def val2(q):
    require(q, 'q')
    n, d = (abs(q.numerator), q.denominator)
    return (n & -n).bit_length() - (d & -d).bit_length()

def admissible(word):
    if any((e not in (1, 3) for e in word)):
        return False
    for phase in range(4):
        blocks = [(i + phase) // 4 for i, e in enumerate(word) if e == 3]
        if len(blocks) == len(set(blocks)):
            return True
    return False

def mod2(q, bits):
    require(q.denominator % 2, 'q.denominator % 2')
    return q.numerator * pow(q.denominator, -1, 2 ** bits) % 2 ** bits

def x_class(word):
    y, bits = (1, 1)
    for e in reversed(word):
        bits += e
        modulus = 2 ** bits
        y = (2 ** e * y - 1) * pow(3, -1, modulus) % modulus
    return (y, bits)

def forced_word(y, bits):
    out = []
    used = 0
    while bits > 0:
        t = (3 * y + 1) % 2 ** bits
        if not t:
            return (out, 'bad' if bits >= 4 else 'open', None)
        e = val2(Q(t))
        if e not in (1, 3):
            return (out + [e], 'bad', used + min(e + 1, 4))
        out.append(e)
        if not admissible(out):
            return (out, 'bad', used + e + 1)
        used += e
        bits -= e
        y = t // 2 ** e
    return (out, 'open', None)

def shadow(y, cap=8):
    word = []
    S = 0
    has3 = False
    for index in range(cap):
        t = 3 * y - 1
        e = val2(t)
        if e not in (1, 3) or (e == 3 and has3):
            return dict(word=word, failed_exponent=e, letters=index + 1, precision=S + min(e + 1, 4), reason='letter' if e not in (1, 3) else 'block')
        word.append(e)
        S += e
        has3 = has3 or e == 3
        if (index + 1) % 4 == 0:
            has3 = False
        y = t / 2 ** e
    raise RuntimeError('no forbidden prefix found')

def control_cycle(a, c, start):
    x = start
    values = []
    word = []
    while x not in values:
        values.append(x)
        t = a * x + c
        e = val2(Q(t))
        x = t // 2 ** e
        word.append(e)
    require(x == start, 'x == start')
    shift = Q(c, a - 2)
    for z in values:
        require(Q(a * z + c, 2) + shift == Q(a, 2) * (z + shift), 'Q(a * z + c, 2) + shift == Q(a, 2) * (z + shift)')
    return dict(a=a, c=c, start=start, values=values, word=word, shift=str(shift))

def direct_accept(g):
    word = (1, 3) + tuple(g)
    if not admissible(word):
        return False
    x, bits = x_class(word)
    y = mod2(Q(25, 6) * (x + 1) - 1, bits - 1)
    output, status, _ = forced_word(y, bits - 1)
    return status == 'open'

def main():
    require(780 * 3 ** 6 < 2 ** 20 and 3 ** 18 > 192 * 2 ** 20, '780 * 3 ** 6 < 2 ** 20 and 3 ** 18 > 192 * 2 ** 20')
    require(3 ** 200 < 2 ** 317, '3 ** 200 < 2 ** 317')
    require(29 * Q(117, 200) + Q(101, 100) < 18, '29 * Q(117, 200) + Q(101, 100) < 18')
    leaf_rows = []
    for leading in range(7):
        todo = [(1,) * leading + (3,)]
        leaves = []
        open_prefixes = []
        while todo:
            g = todo.pop()
            if not direct_accept(g):
                leaves.append(''.join(map(str, g)))
                continue
            require(len(g) < 14, 'len(g) < 14')
            open_prefixes.append(''.join(map(str, g)))
            todo.extend((g + (e,) for e in (1, 3)))
        leaf_rows.append(dict(leading_ones=leading, open_prefixes=open_prefixes, rejecting_leaves=leaves))
    require(sum((len(r['rejecting_leaves']) for r in leaf_rows)) == 11, "sum((len(r['rejecting_leaves']) for r in leaf_rows)) == 11")
    tested = 0
    survivors = []
    for g in product((1, 3), repeat=14):
        if g[:7] == (1,) * 7:
            continue
        tested += 1
        if direct_accept(g):
            survivors.append(g)
    require(not survivors, 'not survivors')
    require(direct_accept((1,) * 14), 'direct_accept((1,) * 14)')
    require(direct_accept((1,) * 6 + (3, 3, 1)), 'direct_accept((1,) * 6 + (3, 3, 1))')
    rows = []
    for q in (8, 10, 12, 14, 16):
        y = -Q(3) ** (1 - q)
        residue = mod2(y, 8)
        result = shadow(y)
        require(result['letters'] <= 3 and result['precision'] <= 8, "result['letters'] <= 3 and result['precision'] <= 8")
        for high in range(256):
            yy = Q(residue + 256 * high)
            if not yy:
                continue
            other = shadow(yy, cap=3)
            require(other['reason'] == result['reason'], "other['reason'] == result['reason']")
            require(other['letters'] == result['letters'], "other['letters'] == result['letters']")
            require(other['word'] == result['word'], "other['word'] == result['word']")
        rows.append(dict(q=q, residue_mod_256=residue, **result))
    identities = 0
    for length in range(7):
        for v in product((1, 3), repeat=length):
            pv, cv = affine(v)
            nv = int(cv * 2 ** sum(v))
            for L in (7, 11):
                g = (1,) * L + v
                pg, cg = affine(g)
                mg = (cg - pg / 4) * 2 ** (sum(g) + 2)
                require(mg == 3 ** (len(g) + 1) + 2 ** (L + 2) * (nv - 3 ** len(v)), 'mg == 3 ** (len(g) + 1) + 2 ** (L + 2) * (nv - 3 ** len(v))')
                identities += 1
    out = dict(direct_fourteen_letter_cylinders=tested, early_defect_survivors=0, local_prefix_cover=leaf_rows, auxiliary_residues=rows, residue_extensions=1280, exact_numerator_identities=identities, native_controls=[control_cycle(a, c, s) for a, c, s in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17))], scope='conditional R2 local exclusion; no integer supplier claim')
    (BASE / 'r2_modular_certificate.json').write_text(json.dumps(out, indent=2))
    print(json.dumps(out))
if __name__ == '__main__':
    main()
