"""Exact rows, native controls and portable inputs for sparse cyclic minors."""
from fractions import Fraction as F
from pathlib import Path
import json

WIKI = Path(__file__).resolve().parents[6]
ASSETS = Path(__file__).resolve().parents[1] / "assets"
L2171 = json.loads((WIKI / "theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/assets/fixture.json").read_text())
if isinstance(L2171, dict):
    L2171 = L2171.get("word", L2171.get("exponents", L2171.get("a")))

def req(cond, msg):
    if not cond:
        raise RuntimeError(msg)


def v2(n):
    n = abs(n)
    req(n != 0, "v2(0)")
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def tree(word, mult=3, c=1):
    """Residue tree along `word` for rows mult*x+c = 2^e x'.
    Returns per-node dicts with j, B, S, r (least positive odd lift mod 2^(B+1)),
    y (its label after j rows), u (wrap appended at node j), v (natural valuation of mult*y+c)."""
    r, y, B, S = 1, 1, 0, 0
    nodes = []
    for j, e in enumerate(word):
        val = mult * y + c
        nat = v2(val) if val != 0 else 10**9
        # solve u in [0,2^e): (val + 2*mult^(j+1)*u) / 2^e odd
        g = 2 * mult ** (j + 1)
        sol = [u for u in range(1 << e) if (val + g * u) % (1 << e) == 0 and ((val + g * u) >> e) % 2 == 1]
        req(len(sol) == 1, "unique wrap")
        u = sol[0]
        # wrap rule
        if nat == e:
            req(u == 0, "no wrap when natural valuation matches")
        else:
            req(u != 0 and v2(u) == min(nat, e) - 1, "wrap valuation rule")
        nodes.append(dict(j=j, B=B, S=S, r=r, y=y, u=u, v=nat, e=e))
        r = r + (1 << (B + 1)) * u
        y = (val + g * u) >> e
        S = mult * S + (1 << B)
        B += e
    nodes.append(dict(j=len(word), B=B, S=S, r=r, y=y, u=None, v=None, e=None))
    # consistency: y_j = (mult^j r_j + c S_j)/2^B_j, r_j least positive odd in class
    for nd in nodes:
        num = mult ** nd["j"] * nd["r"] + c * nd["S"]
        req(num % (1 << nd["B"]) == 0 and (num >> nd["B"]) == nd["y"] and nd["y"] % 2 == 1, "label of least lift")
        req(0 < nd["r"] < (1 << (nd["B"] + 1)), "least lift range")
    return nodes


def cycle_of(word, mult=3, c=1):
    S, A = 0, 0
    for a in word:
        S = mult * S + (1 << A)
        A += a
    D = (1 << A) - mult ** len(word)
    x = F(c * S, D)
    labs = []
    for a in word:
        labs.append(x)
        x = (mult * x + c) / (1 << a)
    req(x == labs[0], "closure")
    return D, c * S, labs


def rotate_to_min(word, mult=3, c=1):
    _, _, labs = cycle_of(word, mult, c)
    i = min(range(len(word)), key=lambda k: labs[k])
    return word[i:] + word[:i], labs[i]


def first_contraction(word, mult=3):
    B = 0
    for j, e in enumerate(word, 1):
        B += e
        if (1 << B) > mult ** j:
            return j, B
    return None, None


def orbit_cycle(seed, mult=3, c=1, cap=100000):
    orb, word, x = [], [], seed
    while x not in orb and len(orb) < cap:
        orb.append(x)
        val = mult * x + c
        e = v2(val)
        word.append(e)
        x = val >> e
    if x != seed:
        return None
    return orb, word

def core6(n):
    n = abs(n)
    if not n:
        return 0
    n >>= (n & -n).bit_length() - 1
    while n % (3**64) == 0:
        n //= 3**64
    for e in (32,16,8,4,2,1):
        p=3**e
        if n % p == 0:
            n //= p
    return n


def norm(z):
    z = F(z)
    return F(core6(z.numerator), core6(z.denominator))


def blocks(word, t, mult=3):
    out = []
    for i in range(len(word)):
        s = e = 0
        for j in range(t):
            s = mult * s + (1 << e)
            e += word[(i + j) % len(word)]
        out.append((e, s))
    return out


def fixtures():
    yield "306", L2171, 3, 1
    p = WIKI / "research/g0_cycles/cyclic_lag_minors/minimum_rooted_repairs/evidence/assets/modified_cycle.json"
    obj = json.loads(p.read_text())
    if isinstance(obj, dict):
        obj = obj.get("word", obj.get("exponents"))
    yield "modified306", obj, 3, 1
    yield "19/5", [1, 1, 3], 3, 1
    yield "5/7", [1, 3], 3, 1
    yield "clear19/5", [1, 1, 3], 3, 5
    yield "clear5/7", [1, 3], 3, 7
    for mult, c, seed in ((3,-1,5), (3,-1,17), (3,1,-5), (3,1,-17), (5,1,13), (5,1,17)):
        o, w = orbit_cycle(seed, mult, c)
        yield f"native_{mult}_{c}_{seed}", w, mult, c
