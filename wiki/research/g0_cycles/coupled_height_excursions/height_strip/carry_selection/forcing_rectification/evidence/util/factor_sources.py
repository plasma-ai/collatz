"""Factor sharpness: D-full and M-full changing-height 2t-words versus the unit cell.
For each cell (t,a): count positive 2t-words of total 2a with D|N, with M|N, both;
check |h| nonconstant and primitivity; check Cell(t,a) (D|N(v)) and the -3 cell (M|N^-(v))."""
import itertools
from util.arithmetic import require

def Nval(E, n, m3=3):
    return sum(m3 ** (n - 1 - i) * (1 << e) for i, e in enumerate(E))

def comps(t, s):
    for c in itertools.combinations(range(1, s), t - 1):
        yield (0,) + c

def word(E, s):
    E = list(E) + [s]
    return [E[i + 1] - E[i] for i in range(len(E) - 1)]

def canon(w):
    n = len(w)
    return min(tuple(w[i:] + w[:i]) for i in range(n))

def primitive(w):
    n = len(w)
    return all(w[d:] + w[:d] != w for d in range(1, n) if n % d == 0)

def heights(w, t, a):
    n = 2 * t
    return [sum(w[(i + j) % n] for j in range(t)) - a for i in range(n)]

def cell(t, a):
    D, M = 2 ** a - 3 ** t, 2 ** a + 3 ** t
    out = {"t": t, "a": a, "D": D, "M": M}
    out["unit_cell"] = sum(1 for E in comps(t, a) if Nval(E, t) % D == 0)
    out["minus3_cell"] = sum(1 for E in comps(t, a) if Nval(E, t, -3) % M == 0)
    res = {}
    for name, K in (("Dfull", D), ("Mfull", M)):
        words, necks, chg, both = 0, set(), 0, 0
        for a1 in range(t, 2 * a - t + 1):
            a2 = 2 * a - a1
            tab = {}
            for E2 in comps(t, a2):
                tab.setdefault(((1 << a1) * Nval(E2, t)) % K, []).append(E2)
            for E1 in comps(t, a1):
                r = (-(3 ** t) * Nval(E1, t)) % K
                for E2 in tab.get(r, ()):
                    w = word(E1, a1) + word(E2, a2)
                    words += 1
                    Nw = Nval(word_to_E(w), 2 * t)
                    require(Nw % K == 0, 'matched half words satisfy the full conductor congruence')
                    if Nw % (D * M) == 0:
                        both += 1
                    if not primitive(w):
                        continue
                    H = [abs(x) for x in heights(w, t, a)]
                    if len(set(H)) > 1:
                        cw = canon(w)
                        if cw not in necks:
                            necks.add(cw)
                            chg += 1
        res[name] = {"words": words, "changing_primitive_cycles": chg, "unit_sources": both,
                     "example": list(min(necks)) if necks else None}
    out.update(res)
    return out

def word_to_E(w):
    E, s = [], 0
    for x in w:
        E.append(s); s += x
    return E

EXPECTED = ((3,5,5,0), (5,8,41,0), (5,9,7,2), (7,12,50,8),
            (7,13,55,22), (9,15,217,46), (9,16,274,122), (9,17,519,290))

def check_factor_sources():
    rows = []
    for t, a, dc, mc in EXPECTED:
        row = cell(t, a)
        require(row['unit_cell'] == row['minus3_cell'] == 0, 'both half cells empty')
        require(row['Dfull']['changing_primitive_cycles'] == dc, 'complete D-full necklace count')
        require(row['Mfull']['changing_primitive_cycles'] == mc, 'complete M-full necklace count')
        require(row['Dfull']['unit_sources'] == row['Mfull']['unit_sources'] == 0,
                'no full ordinary unit source in the declared finite cells')
        rows.append(row)
    return rows
