"""Exact prefix, posterior, harmonic and source-geometry checks; no asymptotic inference."""

from fractions import Fraction as Q
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def v2(n):
    require(n != 0, "zero numerator has no finite fuel")
    n = abs(n)
    return (n & -n).bit_length() - 1


def orbit(y, limit=1000, m=3, sign=1, stop=True):
    xs, aa, cc = [y], [], [Q(1)]
    while len(aa) < limit and not (stop and m == 3 and sign == 1 and xs[-1] == 1):
        z = m * xs[-1] + sign
        a = v2(z)
        aa.append(a)
        xs.append(z >> a)
        cc.append(cc[-1] * Q(m, 2**a))
    return xs, aa, cc


def prefix_banks(y, limit=1000):
    xs, aa, cc = orbit(y, limit)
    ww = [(c / x)**2 for c, x in zip(cc, xs)]
    ff = [v2((3 - 2**a)*x + 1) for x, a in zip(xs, aa)]
    bank = occupation = variation = Q(0)
    total_a = 0
    first_bad = None
    for n in range(1, len(aa)):
        i = n - 1
        recharge = ff[n] - ff[i] + aa[i]
        bank += ww[n] * recharge
        occupation += ww[n] * aa[i]
        total_a += aa[i]
        variation += (ww[i] - ww[n])*ff[i]
        exact = occupation + ww[n]*ff[n] - ww[0]*ff[0] + variation
        require(bank == exact, "Abel identity")
        lower = ww[n]*(total_a + ff[n]) - ww[0]*ff[0]
        require(lower <= bank, "finite-prefix lower bound")
        # The current run's unused fuel must remain on the upper side.
        repair = Q(9, 2)*occupation + Q(9, 4)*ww[n]*ff[n]
        require(bank <= repair, "terminal-fuel repaired upper bound")
        if bank > Q(9, 2)*occupation and first_bad is None:
            first_bad = {
                "N": n, "B": str(bank), "O": str(occupation),
                "false_upper": str(Q(9, 2)*occupation),
                "terminal_fuel": ff[n], "endpoint": xs[n],
            }
    return {"source": y, "tested_prefixes": max(len(aa) - 1, 0),
            "first_false_upper": first_bad}


def unbounded_prefix_ratio():
    rows = []
    for h in (3, 11, 19, 35, 67, 131):
        y = (2**(h+2) - 5)//3
        require(3*y == 2**(h+2) - 5, "integral guarded family")
        xs, aa, cc = orbit(y, 3)
        require(aa[:2] == [2, 1] and xs[1] == 2**h - 1, "two valuations")
        f0 = v2((3 - 4)*y + 1)
        f1 = v2(xs[1] + 1)
        require(f0 == 3 and f1 == h, "old and new fuel")
        ratio = Q(f1 - f0 + 2, 2)
        require(ratio == Q(h-1, 2), "unbounded B(1)/O(1)")
        rows.append({"h": h, "source": y, "B1_over_O1": str(ratio)})
    return rows


def mass_factors():
    # Independent recursion on residue classes; exact sums over all a use
    # their period 2*3**(k-1). Haar mean is one for every k, by bijection.
    old = [Q(1)]
    rows = []
    for k in range(1, 6):
        q = 3**k
        period = 2*3**(k-1)
        new = [Q(0)]*q
        for a in range(1, period + 1):
            coeff = Q(9, 4**a)/(1 - Q(1, 4**period))
            mul = pow(2, a, q)
            for y in range(q):
                if (mul*y - 1) % 3 == 0:
                    z = ((mul*y - 1) % q)//3
                    new[y] += coeff*old[z]
        require(sum(new) == q, "all-depth Haar identity first test")
        rows.append({"k": k, "mean": str(sum(new)/q)})
        old = new
    return rows


def dual_finite_tests():
    rows = []
    for y, m, sign in ((27, 3, 1), (703, 3, 1), (7, 5, 1), (5, 3, -1)):
        xs, aa, cc = orbit(y, 40, m, sign, stop=False)
        terminal = Q(xs[-1])/cc[-1]
        theta = [c*terminal-x for c, x in zip(cc, xs)]
        for i, a in enumerate(aa):
            require(theta[i+1] == (m*theta[i]-sign)/2**a, "finite dual recurrence")
        rows.append({"source": y, "m": m, "sign": sign,
                     "terminal_theta": str(theta[-1])})
    # Exact formal-word control: blocks 1**(4j), 2**j. The completed-block
    # clock ratio is (243/64)**j, so the whole completion series converges.
    # At the beginning of each long 2-run, its own contribution to theta
    # is (4/3)**j - 1, which is unbounded. This is NOT one integer orbit.
    formal = []
    word = []
    for j in range(1, 11):
        word.extend([1]*(4*j))
        formal.append({"j": j, "start_of_2_run": len(word),
                       "theta_run_lower": str(Q(4, 3)**j-1)})
        word.extend([2]*j)
    x, first_guard_failure = Q(3), None
    for i, a in enumerate(word):
        if first_guard_failure is None and (x.denominator != 1 or x.numerator % 2 != 1
                or v2(3*x.numerator+1) != a):
            first_guard_failure = i
        x = (3*x+1)/2**a
    require(first_guard_failure == 1, "formal word explicitly fails fixed integer guard")
    return {"finite_recursions": rows, "formal_control": formal,
            "formal_source_3_first_guard_failure": first_guard_failure}


def cycle_controls():
    rows = []
    for m, sign, y, period in ((3, -1, 5, 2), (5, 1, 1, 2)):
        xs, aa, cc = orbit(y, period, m, sign, stop=False)
        require(xs[-1] == y, "ordinary control cycle retained")
        rows.append({"map": [m, sign], "odd_cycle": xs[:-1],
                     "clock": str(cc[-1]), "weight_multiplier": str(cc[-1]**2)})
    require(Q(1, 4) + Q(25, 20) == Q(3, 2), "five-map squared diagonal")
    return rows


def geometry():
    rows = []
    for y in (19, 56, 18):
        x, p, b, q = y, 1, 0, 1
        path = [y]
        at_four = None
        for j in range(6):
            if x % 2:
                p, b, x = 3*p, 3*b+q, (3*x+1)//2
            else:
                x //= 2
            q *= 2
            require(q*x == p*y+b, "complete affine coordinates")
            path.append(x)
            if j == 3:
                at_four = (p, b, q, x)
        r = (-b*pow(p, -1, q)) % q
        require([t for t in range(1, 65) if t % q == r] == [y], "singleton full guard")
        rows.append({"source": y, "path": path, "four": at_four,
                     "weight": str(Q(1, y*y))})
    a, b = rows[0]["four"], rows[1]["four"]
    overlap_real = min(Q(u[1]+u[0], u[2]) for u in (a, b))-max(Q(u[1], u[2]) for u in (a, b))
    require(overlap_real*Q(1, 9) == Q(1, 48), "19/56 physical overlap")
    for n in (1, 3, 19, 27, 703):
        xs = [n, 3*n+1]
        cs = [Q(1), Q(1)]
        for _ in range(20):
            for j in (0, 1):
                odd = xs[j] % 2
                xs[j] = (3*xs[j]+1)//2 if odd else xs[j]//2
                cs[j] *= Q(3 if odd else 1, 2)
            require(xs[0] == xs[1] and cs[0] == 3*cs[1], "persistent actual source pair")
    return rows


def posterior_escrow():
    """An exact nonlinear full-cylinder proposal and its actual failure.

    At an exhausted prefix, U is the prior mass of the other sources
    divided by the original source's mass. A payment C*w0*U cannot fund
    the next recharge for any universal C. A Shannon-entropy variant has
    the same failure; its analytic bound is in attack.md.
    """
    y, aa_back = 11, []
    rows = []
    for k in range(1, 41):
        choices = []
        for a in range(2, 8):
            numerator = 2**a*y-1
            if numerator % 3 == 0 and (numerator//3) % 3 != 0:
                choices.append((a, numerator//3))
        require(bool(choices), "actual nonterminal inverse predecessor")
        a, z = choices[0]
        require(z > y and z % 2 == 1, "strictly growing odd inverse chain")
        aa_back.append(a)
        y = z
        if k not in (2, 4, 8, 16, 24, 40):
            continue
        vals = tuple(reversed(aa_back))
        xs, actual, cc = orbit(y, k+2)
        require(tuple(actual[:k]) == vals and xs[k:k+3] == [11, 17, 13], "whole original path and next guards")
        A = sum(vals)
        D = 2**(A+1)
        require(y < D, "unique least source in complete odd cylinder")
        t = Q(y, D)
        uncertainty_upper = 2*t*t
        recharge = 3*(cc[k+1]/17)**2
        original_weight = Q(1, y*y)
        ratio_lower = recharge/(original_weight*uncertainty_upper)
        require(recharge/original_weight > Q(675, 289), "original-price recharge does not vanish")
        require(uncertainty_upper < Q(121, 2*9**k), "uncertainty vanishes with depth")
        # Full affine residue and positive cylinder members, not a volume.
        p, b, q = 1, 0, 1
        for a in vals:
            p, b, q = 3*p, 3*b+q, q*2**a
        require(q*11 == p*y+b, "full affine coordinates at 11")
        r = ((q-b)*pow(p, -1, 2*q)) % (2*q)
        require(r == y, "terminal oddness bit in full source congruence")
        for j in (0, 1, 2):
            lifted = y+j*D
            zz, av, _ = orbit(lifted, k)
            require(tuple(av) == vals and zz[-1] == 11+2*3**k*j, "actual lift and moving physical interval")
        rows.append({"k": k, "source": y, "valuations": vals,
                     "A": A, "conductor": D, "source_residue": r,
                     "endpoint": 11, "next_recharge": 3,
                     "normalized_charge": str(recharge/original_weight),
                     "uncertainty_upper": str(uncertainty_upper),
                     "charge_over_uncertainty_lower": str(ratio_lower)})
    # Test the repair that retains past information instead of spending
    # only remaining uncertainty. It is not covered by the family above.
    # On source 27 the natural proposed budget (9/2)*w0*(-log2 pi(y))
    # fails: pi(y)=(1/y^2)/(sum odd 1/n^2), and sum odd 1/n^2 < 2.
    # Hence -log2 pi(27) < log2(2*27^2) < 11, so a rational
    # B(N)*27^2 > (9/2)*11 is an exact counterexample.
    xs, aa, cc = orbit(27)
    ff = [v2((3-2**a)*x+1) for x, a in zip(xs, aa)]
    b = sum((cc[i+1]/xs[i+1])**2*(ff[i+1]-ff[i]+aa[i])
            for i in range(len(aa)-1))
    require(ff[0] == 2 and b*27**2 > 60, "retained-information exact lower certificate")
    require(b*27**2 > ff[0]+Q(9, 2)*11, "retained-information coefficient 9/2 fails, even with initial fuel")
    repair = {"source": 27, "N": len(aa)-1,
              "normalized_bank": str(b*27**2),
              "proposed_budget_strict_upper": str(ff[0]+Q(9, 2)*11),
              "scope": "coefficient 9/2 only; arbitrary source-dependent credit is open"}
    return {"remaining_uncertainty_family": rows, "past_information_repair": repair}


def main():
    sources = (3, 7, 27, 703, 2**20-1, 2**40-1)
    result = {
        "prefix_banks": [prefix_banks(y) for y in sources],
        "unbounded_prefix_ratio": unbounded_prefix_ratio(),
        "mass_factors": mass_factors(),
        "dual": dual_finite_tests(),
        "controls": cycle_controls(),
        "geometry": geometry(),
        "posterior_escrow": posterior_escrow(),
    }
    out = Path(__file__).resolve().parent/"output"/"history_checks.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"output": str(out), "prefixes": sum(row["tested_prefixes"] for row in result["prefix_banks"]),
                      "small_counterexample": result["prefix_banks"][0],
                      "checks": "passed; all finite or explicitly scoped"}))


if __name__ == "__main__":
    main()
