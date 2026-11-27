"""Exact original-source tests for mixed A/B renewals; author evidence.

No infinite extinction statement is inferred. All assertions which matter
use require(), and failures exit nonzero under normal and optimized Python.
"""

from fractions import Fraction
import itertools
import random

B0 = 11510083621168371418028231
V0 = 42675344813797108805051237
M3 = 3**56
CHECKS = 0
CHECKER = None
SEEN = {}


def require(ok, message):
    global CHECKS
    CHECKS += 1
    if CHECKER is None:
        raise RuntimeError("evidence Checker is not bound")
    if not CHECKER.check(message, bool(ok)):
        raise RuntimeError(message)


def vp(x, p):
    require(x != 0, "finite valuation")
    e = 0
    while x % p == 0:
        x //= p
        e += 1
    return e


def step(n, multiplier=3, offset=1):
    return (multiplier*n+offset)//2 if n % 2 else n//2


def iterate(n, count):
    for _ in range(count):
        n = step(n)
    return n


def canonical(n):
    n >>= vp(n, 2)
    x = n+1
    k = vp(x, 2)
    x >>= k
    s = vp(x, 3)
    return (x//3**s << (k+s))-1


def qnext(h):
    x = h+1
    j = vp(x, 2)
    v = x >> j
    return canonical(3**j*v-1)


def make_source(rs, bs, lift=0):
    require(len(rs) == len(bs)+1 and min(rs) >= 2, "word lengths")
    a, c, e = 1, 0, 0
    for r, s, b in zip(rs, rs[1:], bs):
        g, d, cost = (3*9**r, 3, 3) if b == "A" else (81*9**r, 129, 8)
        a, c, e = g*a, g*c+d*2**e, e+3*s+cost
    mod2 = 2**(e+3)
    t2 = (7*2**e-c)*pow(a, -1, mod2) % mod2
    t3 = (9*V0+1)*pow(2, -(3*rs[0]+1), M3) % M3
    t0 = t3+M3*((t2-t3)*pow(M3, -1, mod2) % mod2)
    t0 += lift*M3*mod2
    require(t0 % 8 == 7 and t0 % 3 != 0, "initial mixed CRT guards")
    v, rem = divmod(2**(3*rs[0]+1)*t0-1, 9)
    require(rem == 0 and (v-V0) % (2*3**54) == 0, "unchanged source ternary guard")
    u, rem = divmod(1+4*v, 9)
    require(rem == 0, "original u integral")
    n, rem = divmod(2**78*(32*u-5)-B0, 3**51)
    require(rem == 0 and n > 0, "original source integral and positive")
    require((3*n+11) % 4 == 0, "prescribed companion integral")
    m = (3*n+11)//4
    delta = 3*2**(89+3*sum(rs)+3*len(bs)+5*bs.count("B"))
    require(0 < n-lift*delta < delta, "complete least-positive progression")
    ts = [t0]
    for r, s, b in zip(rs, rs[1:], bs):
        old = ts[-1]
        if b == "A":
            nxt, rem = divmod(3*(9**r*old+1), 2**(3*s+3))
        else:
            nxt, rem = divmod(3*(27*9**r*old+43), 2**(3*s+8))
            hh = 9**r*old+1
            require(vp(hh, 2) == 4 and (hh//16) % 16 == 13, "literal B guard")
        require(rem == 0 and nxt % 8 == 7 and vp(nxt, 3) == 1,
                "all intermediate coupled guards")
        ts.append(nxt)
    require(ts[-1]*2**e == a*t0+c, "composed mixed affine formula")
    return dict(n=n, R=n+1, m=m, t0=t0, ts=ts, delta=delta, a=a, c=c, e=e, v=v, u=u)


def inverse_section(y):
    if y % 3 == 2:
        d = vp(8*y-1, 3)
        if d >= 5 and d % 2:
            return "A", (d-1)//2, (8*y-1)//3**d
    elif y % 3 == 1:
        d = vp(256*y-43, 3)
        if d >= 8 and d % 2 == 0:
            return "B", (d-4)//2, (256*y-43)//3**d
    return None


def replay(rs, bs, lift=0):
    src = make_source(rs, bs, lift)
    n, R, m, ts = (src[k] for k in ("n", "R", "m", "ts"))
    require(iterate(n, 81) == 16*src["v"]-1, "source clock 81")
    require(iterate(m, 78) == 24*src["u"]+1, "unchanged companion clock 78")
    x = iterate(n, 86)
    require(x == 9*8**rs[0]*ts[0]-5, "source clock 86")
    q = canonical(n)
    require(vp(q+1, 2) == 2 and q+1 == R, "original source weight 4/R^2")
    for _ in range(23):
        q = qnext(q)
    require(q == x, "source Q clock 23")
    states = []
    min_rank = R
    for phase, (r, t) in enumerate(zip(rs, ts)):
        require(x == 9*8**r*t-5, "literal section entry")
        for j in range(r):
            h = 9**(j+1)*8**(r-j)*t-5
            require(x == h and canonical(x) == h, "canonical internal chain state")
            require(vp(h+5, 2) == 3*(r-j), "internal binary signature")
            require(vp(h+5, 3) == 2*j+(2 if phase == 0 else 3), "internal ternary signature")
            states.append(h)
            for _ in range(3 if j < r-1 else 4):
                x = step(x)
                min_rank = min(min_rank, canonical(x)+1)
        ex = 3*9**r*t-2
        require(canonical(x) == ex, "completed-chain Q exit")
        require(vp(ex+5, 3) == 1 and vp(ex+2, 3) == 2*r+(1 if phase == 0 else 2),
                "exit signature")
        states.append(ex)
        if phase == len(bs):
            break
        b = bs[phase]
        x = iterate(x, 2)
        if b == "B":
            w = (9**r*t+1)//16
            h1, h2 = 54*w-5, (81*w-7)//2
            require(x == h1 and canonical(x) == h1, "B1 canonical literal state")
            require(vp(h1+5, 2) == 1 and vp(h1+5, 3) == 3, "B1 signature")
            require(vp(h2+5, 3) == vp(h2+2, 3) == 1, "B2 signature")
            require((h1+5)//54 == (2*(h2+5)//3-1)//27 == w, "both B decoders")
            d = vp(16*w-1, 3)
            require(d == 2*r+(0 if phase == 0 else 1), "B source-type ternary decoder")
            word = "OEOOE"
            for letter in word:
                require((x % 2 == 1) == (letter == "O"), "literal five-letter B guard")
                x = step(x)
                min_rank = min(min_rank, canonical(x)+1)
            require(x == (729*w-53)//16, "literal B endpoint")
            states.extend([h1, h2])
        nextz = 8**rs[phase+1]*(ts[phase+1]//3)
        require(x == 27*nextz-5, "next mixed section")
        inv = inverse_section(nextz)
        if phase == 0:
            require(inv is None, "initial A or B marker has no later predecessor")
            d = vp(8*nextz-1, 3) if b == "A" else vp(256*nextz-43, 3)
            require(d == 2*r+(0 if b == "A" else 3), "initial marker exact valuation")
        else:
            require(inv == (b, r, t//3), "later section inverse recovers its predecessor")
    require(len(states) == sum(r+1 for r in rs)+2*bs.count("B"), "exact mixed Q length")
    require(len(set(states)) == len(states), "no self-merger")
    for h, hn in zip(states, states[1:]):
        require(qnext(h) == hn, "every Q edge replayed independently")
    for h in states:
        require(h not in SEEN or SEEN[h] == n, "no unequal-time merger of distinct originals")
        SEEN[h] = n
    return {"reserves": rs, "returns": "".join(bs), "lift": lift,
            "source": str(n), "R": str(R), "companion": str(m), "t0": str(ts[0]),
            "source_bits": n.bit_length(), "modulus": str(src["delta"]),
            "states": len(states), "min_rank_ratio": str(Fraction(min_rank, R))}


def run():
    rng = random.Random(126042)
    words = [([2, 2], ["B"]), ([32, 33], ["B"]),
             ([9]*12, ["A"]*11), ([32]*12, ["B"]*11),
             ([9, 10]*24, ["A", "B"]*23+["B"]),
             (list(range(32, 55)), ["B", "A"]*11)]
    words += [(list(rs), list(bs)) for rs in itertools.product((2, 9, 32), repeat=3)
              for bs in itertools.product("AB", repeat=2)]
    for _ in range(240):
        size = rng.randint(2, 16)
        words.append(([rng.randint(2, 24) for _ in range(size)],
                      [rng.choice("AB") for _ in range(size-1)]))
    rows = [replay(rs, bs, lift) for rs, bs in words for lift in (0, 1, 4)]
    for rs, bs in words:
        parent, child = make_source(rs[:-1], bs[:-1]), make_source(rs, bs)
        d, rem = divmod(child["n"]-parent["n"], parent["delta"])
        factor = 2**(3*rs[-1]+(3 if bs[-1] == "A" else 8))
        require(rem == 0 and 0 <= d < factor, "nested original least digits")
        require(child["delta"] == factor*parent["delta"], "mixed progression refinement")
    theta = {}
    for p in (1, 2):
        q = Fraction(1, 8**(2*p))
        s = q*q/(1-q)
        th = (Fraction(1, 2**(6*p))+Fraction(1, 2**(16*p)))*s
        require(th < 1, "mixed nonleast geometric factor")
        theta[str(p)] = str(th)
    result = {"standing": "author exact finite tests; no extinction claim",
              "cases": len(rows), "checks": CHECKS, "distinct_states": len(SEEN),
              "theta": theta, "fixtures": rows[:18],
              "max_source_bits": max(row["source_bits"] for row in rows)}
    base = make_source([9], [])
    base_rows = [replay([9], [], lift) for lift in range(4)]
    require(base["delta"] == 3*2**116, "fixed all-forest source progression modulus")
    for lift, row in enumerate(base_rows):
        require(int(row["source"]) == base["n"]+lift*base["delta"],
                "all members of the fixed progression enter the initial forest")
    result["fixed_progression"] = {
        "least_source": str(base["n"]), "modulus": str(base["delta"]),
        "Q_boundary_clock": 23, "literal_boundary_clock": 86,
        "initial_reserve": 9, "checked_lifts": 4,
    }
    result["checks"] = CHECKS
    result["distinct_states"] = len(SEEN)
    return result
