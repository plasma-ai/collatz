"""Exact author checks for the class-barrier attack; no theorem from sampling.

Default: short counterexamples and saved-class same-count target construction.
--classes: complete integer-only verification of the two saved class controls.
Inputs are retained mathematical words and an explicit descent certificate.
"""
import json
import sys
from fractions import Fraction as Q
from math import gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = ROOT / "output"
HERE.mkdir(exist_ok=True)
WORDS = {(row["K"], row["A"]): row["word"]
         for row in json.loads((ROOT / "assets/class_words.json").read_text())}


def check(ok, message):
    if not ok:
        raise RuntimeError(message)


def carry(w):
    c, t = 0, 1
    for e in w:
        c, t = 3*c+t, t*2**e
    return c


def cycle(w, m=3, forcing=1):
    c, t = 0, 1
    for e in w:
        c, t = m*c+forcing*t, t*2**e
    D = t-m**len(w)
    x = Q(c, D)
    values = []
    for e in w:
        values.append(x)
        check(x.numerator % 2 and x.denominator % 2, "not odd")
        x = (m*x+forcing)/2**e
    check(x == values[0], "closure")
    return D, values


def primitive(w):
    return next(n for n in range(1, len(w)+1)
                if len(w) % n == 0 and tuple(w) == tuple(w[:n])*(len(w)//n))


def verify_class(K, A, word):
    w = tuple(map(int, word))
    check(len(w) == K and sum(w) == A, "word counts")
    D, xs = cycle(w)
    d = xs[0].denominator
    check(D > 0 and d > 1, "positive noninteger class")
    check(primitive(w) == K, "primitive source")
    # bit_length computes both endpoints with no logarithm rounding.
    upper = ((3+d)**K).bit_length()-1
    powers = [1]
    for _ in range(upper):
        powers.append(2*powers[-1] % d)
    p3, growth, count = 1, 1, 0
    integer_min_bound = 0
    for k in range(1, K+1):
        p3 *= 3
        growth *= 3+d
        lo, hi = p3.bit_length(), growth.bit_length()-1
        for a in range(lo, hi+1):
            if (k, a) == (K, A):
                continue
            count += 1
            check(gcd(powers[a]-p3 % d, d) == 1, (k, a))
        # log(r) >= (r-1)/r gives min <= k*2^lo / (3*(2^lo-3^k)).
        n, den = k*2**lo, 3*(2**lo-p3)
        integer_min_bound = max(integer_min_bound, n//den)
    for n in range(3, integer_min_bound+1, 2):
        x, seen = n, set()
        while x >= n:
            check(x not in seen, ("integer cycle", n, x))
            seen.add(x)
            x = 3*x+1
            while x % 2 == 0:
                x //= 2
    lower = Q(3**K-2**K, D)
    result = {"K": K, "A": A, "class": str(d), "pairs": count,
              "integer_min_bound": integer_min_bound,
              "all_word_minimum_lower_bound": str(lower),
              "lower_bound_decimal_display_only": float(lower),
              "saved_word_maximum": str(max(xs))}
    print(json.dumps(result), flush=True)
    return result


def same_class_target():
    w = tuple(map(int, WORDS[41, 65]))
    D, xs = cycle(w)
    d, max_source = xs[0].denominator, max(xs)
    saved = json.loads((ROOT / "assets/same_class_descent.json").read_text())
    check(tuple(saved["source"]) == w, "saved source")
    target = tuple(saved["target"])
    _, ys = cycle(target)
    max_target = max(ys)
    check(len(target) == 41 and sum(target) == 65, "target counts")
    check(primitive(target) == 41 and ys[0].denominator == d, "target class and period")
    check(max_target < max_source, "strict original maximum")
    # Same D and (K,A) make a closed dyadic-affine state walk.
    lam = Q((ys[0].numerator*pow(xs[0].numerator, -1, d)) % d)
    check(lam != 0, "invertible slope")
    initial = lam
    states = []
    for i, (e, f) in enumerate(zip(w, target)):
        mu = ys[i]-lam*xs[i]
        check(mu.denominator & (mu.denominator-1) == 0, "constant not dyadic")
        check(lam.denominator & (lam.denominator-1) == 0, "slope not dyadic")
        check((ys[i]-mu)/lam == xs[i], "inverse")
        nl = lam*Q(2)**(e-f)
        nm = (3*mu+1-lam)/2**f
        check(nl*xs[(i+1) % 41]+nm == ys[(i+1) % 41], "affine edge")
        states.append([str(lam), str(mu)])
        lam = nl
    check(lam == initial, "state slope seam")
    result = {"source": list(w), "target": list(target), "class": str(d),
              "source_maximum": str(max_source), "target_maximum": str(max_target),
              "primitive_periods": [primitive(w), primitive(target)],
              "states": states}
    check(states == saved["states"], "saved affine states")
    check(str(max_source) == saved["source_maximum"], "saved source maximum")
    check(str(max_target) == saved["target_maximum"], "saved target maximum")
    (HERE / "same_class_descent.json").write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({k: v for k, v in result.items() if k != "states"}), flush=True)


def direct_counterexamples():
    _, x = cycle((3,))
    _, y = cycle((4,))
    check(y[0] == Q(5, 13)*x[0], "nonunit affine example")
    _, z = cycle((7,))
    check(z[0] == x[0]**3, "polynomial example")
    print("exact fixed examples: 1/5 -> 1/13 by 5x/13; 1/5 -> 1/125 by x^3")
    # A source-dependent quotient is an affine relation after choosing its residue.
    for n in (-17, -25, -37, 3, 141, 283):
        r = n % 139
        yq = Q(n-r, 139)
        check(yq.denominator == 1 and 139*yq+r == n, "integer residue map")
    for n in (1, 3, 11, 139+3):
        if n % 139:
            for r in range(139):
                check((Q(n, 139)-r).denominator == 139, "class pole")
                check(((Q(n, 139)-r)/139).denominator == 139**2, "quotient pole")
    print("residue quotient distinguishes 139-integral sources within affine relations")


def first_tests():
    for start, w in ((13, (1,1,5)), (17, (1,3,3))):
        det, values = cycle(w, m=5)
        check(det == 3 and values[0] == start, "native multiplier5 cycle")
        for i, x in enumerate(values):
            c, S = 0, 0
            for j in range(6):
                c, S = 5*c+2**S, S+w[(i+j) % len(w)]
            mod = 2**(S+1)
            r = (2**S-c)*pow(5**6, -1, mod) % mod
            check(x >= r and (x-r).numerator % mod == 0, "native prefix admission")
        print("native multiplier5 control", start, "passes integer-prefix bounds; D'=3")
    # Natural residue-quotient seed rule, including arbitrary source phase and lift -1,0,1.
    w = (1, 1, 1, 2, 1, 1, 4)
    D, xs = cycle(w)
    check(D == -139 and xs[0] == -17, "negative control")
    seeds = sorted({int((x-int(x) % 139)/139)-h for x in xs for h in (-1, 0, 1)})
    check(seeds == [-2, -1, 0], ("residue seeds", seeds))
    # Exact target-aware rows show domain discrimination is possible but is no supplier.
    rs = [-17-139*(-5), -25-139*(-7)]
    check(rs == [678, 948], "target-aware residues")
    check(Q(-17-rs[0],139) == -5 and Q(-25-rs[1],139) == -7, "target-aware quotient")
    print("determinant-residue first test: canonical lifts yield only", seeds,
          "; target-aware residues", rs, "import (-5,-7)")
    # Positive class-139 cycle is constructed literally, not claimed least.
    n, orbit, seen = 11, [], {}
    while n not in seen:
        seen[n] = len(orbit)
        orbit.append(n)
        n = 3*n+139
        while n % 2 == 0:
            n //= 2
    cyc = orbit[seen[n]:]
    check(all(gcd(v, 139) == 1 for v in cyc), "class139 cycle")
    print("positive class139 control: primitive odd period", len(cyc),
          "minimum numerator", min(cyc), "; leastness unproved")
    # Proposed next convergent: bounded factoring test only, no huge pair census.
    D = 2**1539-3**971
    residual, small = D, []
    for p in range(5, 100000, 2):
        exponent = 0
        while residual % p == 0:
            residual //= p
            exponent += 1
        if exponent:
            small.append([p, exponent])
    check(D > 0, "next determinant sign")
    print("(971,1539) trial factors below100000", small,
          "residual bits", residual.bit_length(),
          "; no clean-class or word certificate inferred")
    dirty = [(k, a) for k in range(1, 8) for a in range(1, 8*k+1)
             if 2**a > 3**k and pow(2, a, 167) == pow(3, k, 167)]
    print("factor167 lower-pair witnesses", dirty[:4])


def prefix_bounds():
    cases = {f"saved{K}": tuple(map(int, s)) for (K, A), s in WORDS.items()}
    cases.update({"long186793": (1,)*12+(2, 3, 7),
                  "minimum14303": (2,2,1,3,1,1,2,2,1,1,3,1,1,2,1,2,1),
                  "true1631": (1,1,2,2,1,2,2,2),
                  "denominator233": (1,1,1,1,1,1,5,2),
                  "short_rational": (1,3), "ordinary_one": (2,)})
    results = []
    for name, w in cases.items():
        D, xs = cycle(w)
        failures = []
        run_failures = []
        for i, x in enumerate(xs):
            c, S, length = 0, 0, 0
            for j in range(3*len(w)):
                e = w[(i+j) % len(w)]
                c, S = 3*c+2**S, S+e
                mod = 2**(S+1)
                residue = (2**S-c)*pow(3**(j+1), -1, mod) % mod
                check(residue % 2 == 1, "odd prefix residue")
                check((x-residue).numerator % mod == 0, "rational prefix congruence")
                if x < residue:
                    failures.append({"phase": i, "depth": j+1, "x": str(x),
                                     "residue": residue})
                    break
            while w[(i+length) % len(w)] == 1 and length < len(w):
                length += 1
            if x+1 < 2**(length+1):
                run_failures.append(i)
        if name == "ordinary_one":
            check(not failures, "ordinary prefix guard")
        else:
            check(len(failures) == len(w), "declared controls not rejected")
        item = {"source": name, "class": str(xs[0].denominator),
                "first_failure": min(failures, key=lambda f: f["depth"]) if failures else None,
                "maximum_phase_depth": max((f["depth"] for f in failures), default=0),
                "unit_run_bound_failed_phases": run_failures}
        results.append(item)
        print(json.dumps(item), flush=True)
    (HERE / "prefix_bounds.json").write_text(json.dumps(results, indent=2)+"\n")


if __name__ == "__main__":
    if "--classes" in sys.argv:
        results = [verify_class(K, A, w) for (K, A), w in WORDS.items()]
        d41 = int(results[0]["class"])
        check(all(d41 % p for p in range(2, isqrt(d41)+1)), "class41 primality")
        (HERE / "exact_class_results.json").write_text(json.dumps(results, indent=2)+"\n")
    else:
        direct_counterexamples()
        same_class_target()
        first_tests()
        prefix_bounds()
