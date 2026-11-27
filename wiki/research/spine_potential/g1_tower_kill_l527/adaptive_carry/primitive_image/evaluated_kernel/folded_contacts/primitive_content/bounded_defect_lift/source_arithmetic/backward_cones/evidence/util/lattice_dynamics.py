"""Exact first-minimum transitions, rational locking, and paid switch gains.

The exhaustive short-word test and longer formal examples check identities;
none infers an infinite integer orbit from finite realizers.
"""
import json
import math
import sys
from fractions import Fraction
from pathlib import Path
from proof_checks import checker
OUTPUT=Path(__file__).resolve().parents[1]/"output"
OUTPUT.mkdir(exist_ok=True)

HERE = Path(__file__).resolve().parent

from backward_cone import gauss
from cone_other_words import tape

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)


def require(ok, message):
    if not checker.check(message, bool(ok)):
        raise AssertionError(message)


def sign_normal(pair):
    a, v = pair
    g = math.gcd(a, v)
    a, v = a // g, v // g
    if a < 0 or (a == 0 and v < 0):
        a, v = -a, -v
    return a, v


def state(c, s, t):
    D, B = 3**s, 2**t
    residue = c * pow(B, -1, D) % D if D != 1 else 0
    z1, z2 = gauss((D, 0), (-residue, 1))
    b, a = z1
    n = a*a + b*b
    require(abs(z1[0]*z2[1] - z1[1]*z2[0]) == D, "lattice determinant")
    require(n <= sum(x*x for x in z2), "reduced basis order")
    require(2*abs(sum(x*y for x, y in zip(z1, z2))) <= n, "reduced angle")
    require((a*c + B*b) % D == 0, "complete original integrality")
    v = (a*c + B*b) // D
    Knum = D+c+B
    require(Knum <= 2**(t-s+1)*D, "K <= 2(3/2)^s")
    return dict(c=c, s=s, t=t, D=D, B=B, Knum=Knum,
                a=a, b=b, n=n, v=v, direction=sign_normal((a, v)))


def advance(st, w):
    c, s, t = st["c"], st["s"], st["t"]
    return state(3*c+2**t if w else c, s+w, t+1)


def transition(st, nxt, w):
    ap, bp = nxt["a"], nxt["b"]
    if w:
        require((ap+2*bp) % 3 == 0, "odd pullback of lattice direction")
        pulled = (ap, (ap+2*bp)//3)
        require(2*nxt["Knum"] == 6*st["Knum"], "odd K numerator update")
    else:
        pulled = (ap, 2*bp)
        require(nxt["Knum"] == st["Knum"]+st["B"], "even K numerator update")
    require((pulled[0]*st["c"]+st["B"]*pulled[1]) % st["D"] == 0,
            "pulled vector belongs to previous lattice")
    require(sum(x*x for x in pulled) <= 4*nxt["n"], "transition operator norm")
    det = st["a"]*pulled[1]-st["b"]*pulled[0]
    require(det % st["D"] == 0, "area is a multiple of index")
    changed = st["direction"] != nxt["direction"]
    require(changed == (det != 0), "switch exactly changes original direction")
    if changed:
        require(st["D"]**2 <= 4*st["n"]*nxt["n"], "switch first-minimum product")
        # max Theta^2 >= (4/3)^s / 12, checked with integers.
        require(any(12*z["n"]*z["B"]**2*3**st["s"] >=
                    z["Knum"]**2*4**st["s"] for z in (st, nxt)),
                "switch has exponential cone criterion")
    return changed


def inspect_word(name, word):
    st = state(0, 0, 0)
    switches, snapshots = [], []
    for w in map(int, word):
        nxt = advance(st, w)
        if transition(st, nxt, w):
            switches.append(st["t"])
        st = nxt
        if st["t"] % 100 == 0 or st["t"] == len(word):
            snapshots.append(dict(t=st["t"], s=st["s"],
                                  theta_log=0.5*math.log2(st["n"])+st["t"]-math.log2(st["Knum"]),
                                  original_direction=[str(x) for x in st["direction"]]))
    return dict(name=name, t=len(word), s=st["s"], switches=len(switches),
                last_switches=switches[-12:], snapshots=snapshots)


def rational_test(p, q, cut):
    require(q > 0 and q % 2 == 1 and math.gcd(p, q) == 1, "reduced two-adic rational")
    x = Fraction(p, q)
    st = state(0, 0, 0)
    C = max(abs(p), q)
    last_mismatch = -1
    locks = 0
    samples = []
    for _ in range(cut):
        w = x.numerator % 2
        x = (3*x+1)/2 if w else x/2
        nxt = advance(st, w)
        transition(st, nxt, w)
        st = nxt
        require((q*x).denominator == 1, "original denominator remains valid")
        root_b = -(st["D"]*p+q*st["c"])//st["B"]
        require(st["D"]*p+q*st["c"] == -st["B"]*root_b,
                "rational direction is integral at endpoint")
        require(root_b == -q*x, "literal rational orbit agrees with complete prefix")
        root_n = q*q+root_b*root_b
        require(root_n*st["B"]**2 <= C*C*st["Knum"]**2,
                "root length <= C K")
        require(st["n"]*st["B"]**2 <= C*C*st["Knum"]**2,
                "rational source bounds Theta")
        if st["direction"] != (q, -p):
            last_mismatch = st["t"]
        if 4*C*C*3**st["s"] < 4**st["s"]:
            locks += 1
            require(st["direction"] == (q, -p), "explicit rational-lock threshold")
            require(st["n"] == root_n, "unique shortest primitive rational direction")
        if st["t"] in (50, 100, 200, cut):
            samples.append(dict(t=st["t"], s=st["s"],
                                theta_log=0.5*math.log2(st["n"])+st["t"]-math.log2(st["Knum"])))
    return dict(p=p, q=q, cut=cut, last_direction_mismatch=last_mismatch,
                certified_lock_times=locks, samples=samples)


def exhaustive(depth):
    stack = [state(0, 0, 0)]
    checks = switches = 0
    while stack:
        st = stack.pop()
        if st["t"] == depth:
            continue
        for w in (0, 1):
            nxt = advance(st, w)
            switches += transition(st, nxt, w)
            checks += 1
            stack.append(nxt)
    return dict(depth=depth, edges=checks, switches=switches)


def main():
    rows = dict(exhaustive=exhaustive(11))
    rows["rational"] = [rational_test(p, q, 240) for p, q in
                         ((1,1), (7,1), (27,1), (-1,1), (-5,1),
                          (1,3), (5,3), (-1,5), (11,7), (17,9))]
    tm = "1110" + "".join("1"*(7+5*i+i.bit_count()%2)+"0"+"11010"*(5+i)
                          for i in range(12))
    rows["formal"] = [inspect_word("tm", tm)]
    rows["formal"] += [inspect_word(name, tape(name,20)) for name in ("diffuse", "burst")]
    rows["formal"].append(inspect_word("ramp", "".join("1"*(2*i)+"0"*i for i in range(1,26))))
    OUTPUT.joinpath("lattice_dynamics.json").write_text(json.dumps(rows, indent=2)+"\n")
    print(json.dumps({"exhaustive": rows["exhaustive"],
                      "rational": [{k:v for k,v in r.items() if k != "samples"} for r in rows["rational"]],
                      "formal": [{k:v for k,v in r.items() if k != "snapshots"} for r in rows["formal"]]}, indent=2))


if __name__ == "__main__":
    main()
