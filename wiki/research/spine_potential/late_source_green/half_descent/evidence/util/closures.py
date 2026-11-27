"""Exact row-closure witnesses and paid half-head window checks.

The universal arguments are recorded with L8953--L8956. This script reconstructs
native finite witnesses and checks the rational inequalities used by them.
It reads no cached successes and assumes no eventual orbit termination for
the large constructed sources. Only the explicitly constructed finite paths are checked here.
"""

from fractions import Fraction
import json

from heads import finite_inventory, half_descent, need, orbit, step


def even_resolvent_family():
    # J=3 mod32 gives E O E E O E E. These are three complete half descents.
    need(3**32 > 2**43, "propagation of the finite tail cutoff")
    need(141 * 2**(4*35//3) < 3**37, "tail cutoff base")
    need(141**2 < 28**3, "141^(2/3)<28")
    need(3**4 < 16**3, "3^(4/3)/16<1")
    need(3**6 < 2**10, "decaying high even tower")
    need(7**6 < 32*4**6, "2^(-5/6)<4/7")
    rows = []
    for J in (3, 35, 67, 99, 131):
        m = 3**J - 1
        path, odds = [m], 0
        for _ in range(7):
            odds += path[-1] % 2
            path.append(step(path[-1]))
        need([x % 2 for x in path[:-1]] == [0, 1, 0, 0, 1, 0, 0],
             ("native fixed word", J))
        y = (3**(J+2) + 13)//128
        need(128*y == 3**(J+2)+13 and path[-1] == y, ("new center", J))
        need(odds == 2, ("coefficient", J))
        starts, ends = [0, 1, 4], [1, 4, 7]
        for a, b in zip(starts, ends):
            need(all(2*x > path[a] for x in path[a+1:b]), ("premature reset", J, a))
            need(2*path[b] <= path[a], ("reset missing", J, a))
        if J >= 35:
            R = 4*J//3
            need(141*2**R < 3**(J+2), ("full low-tower range", J))
            # Directly check every valuation in the low part of the complete
            # even resolvent; the high part has the analytic geometric bound.
            for r in range(R+1):
                a, b = 2**r*y+1, 13*2**r+128
                va = vb = 0
                while a % 3 == 0:
                    va += 1
                    a //= 3
                while b % 3 == 0:
                    vb += 1
                    b //= 3
                need(va == vb < J+2, ("fixed low-tower valuation", J, r))
        # b(y) >= v(m)*(9/128)^(1/4), W_E(y)<=70*y^(-5/4).
        # The lower bound on the fourth power of b(y)/W_E(y) is rational.
        ratio_lower_fourth = Fraction(2**(4*J), 70**4) * Fraction(9, 128)**6
        if J >= 35:
            need(ratio_lower_fourth > 10**24, ("complete-resolvent comparison", J))
        rows.append({"J": J, "source": str(m), "endpoint": str(y),
                     "time": 7, "odds": 2, "reset_times": [1, 4, 7],
                     "ratio_lower_fourth": str(ratio_lower_fourth)})
    print(json.dumps({"test": "even_resolvent_new_center", "rows": rows}), flush=True)


def parity_residue(word):
    """Build the unique source residue modulo 2^len(word), with affine checks."""
    residue, scale, multiplier, offset = 0, 1, 1, 0
    for bit in word:
        need((multiplier*residue+offset) % scale == 0, "affine residue")
        if ((multiplier*residue+offset)//scale) % 2 != bit:
            residue += scale
        if bit:
            offset = 3*offset + scale
            multiplier *= 3
        scale *= 2
    return residue, scale


def coasting_row(A, B, J):
    # A odd steps then B-A even steps, repeated J times, then an even exit.
    q = Fraction(3**A, 2**B)
    need(0 < q < 1 and 2*q**J > 1, ("coasting multiplier", A, B, J))
    block = [1]*A + [0]*(B-A)
    word = block*J + [0]
    residue, modulus = parity_residue(word)
    affine_offset = Fraction(3**A-2**A, 2**B)
    fixed_point = affine_offset/(1-q)
    lift = max(1, fixed_point.numerator//(fixed_point.denominator*modulus)+2)
    m = residue + lift*modulus
    need(m > fixed_point, "decreasing affine-block endpoints")
    x, values, odd = m, [], 0
    checkpoints = []
    for t, bit in enumerate(word):
        need(x % 2 == bit, ("parity realization", A, B, J, t))
        if t % B == 0 and t <= J*B:
            checkpoints.append((t, x, odd))
        values.append(x)
        odd += bit
        x = step(x)
    y = x
    need(len(checkpoints) == J+1, "all distinct row sources")
    need(len({v for _, v, _ in checkpoints}) == J+1, "distinct source labels")
    need(checkpoints[-1][1] == 2*y, "last even exit")
    for t, n, o in checkpoints:
        need(2*y <= n < 4*y, ("row source band", t))
        need(all(2*z > n for z in values[t+1:]), ("first half guard", t))
        lam = Fraction(3**(odd-o), 2**(len(word)-t))
        need(Fraction(1, 4) < lam <= Fraction(1, 2), ("whole reset coefficient", t))
    # For h(n)=n^(-5/4), each row term is > 4^(-3/2)h(y)=h(y)/8.
    row_lower = Fraction(J+1, 8)
    need(row_lower > 1, "power-profile supersolution refuted")
    print(json.dumps({"test": "coasting_half_descent_row", "odd_steps_per_block": A,
                      "length_per_block": B, "blocks": J,
                      "source_count": J+1, "ordinary_time": len(word),
                      "source_bit_length": m.bit_length(),
                      "endpoint_bit_length": y.bit_length(),
                      "row_ratio_lower": str(row_lower),
                      "source_construction": "canonical parity residue plus positive modulus lift",
                      "small_source": str(m) if m.bit_length()<200 else None,
                      "small_endpoint": str(y) if y.bit_length()<200 else None}), flush=True)


def head_windows():
    # Rational constants used for the uniform paid window.
    need(Fraction(11, 10)**4 < Fraction(3, 2), "c-1>1/10")
    need(3**5 < 2**8, "log_2(3)<8/5")
    controls = [1, 2, 13, 20, 27, 31, 703, 63728127, 193750432677795965819]
    controls += [2**r-1 for r in (8, 16, 32, 64, 96, 128)]
    for m in controls:
        n, incoming_t, incoming_o, windows = m, 0, 0, 0
        while True:
            p, _ = orbit(n)
            sigma = next((t for t, x in enumerate(p) if t and 2*x<=n), None)
            if n == 1:
                break  # the whole actual 1,2 tail is separately paid
            h = n.bit_length()-1
            x, o = n, 0
            for _ in range(h):
                o += x % 2
                x = step(x)
            # lambda_h^(1/4)<=n^(3/20), checked after raising to power 20.
            need(3**(5*o) <= (1 << (5*h))*n**3, ("paid outgoing atom", n))
            if sigma is None or sigma > h:
                need(2*x > n, ("late-head threshold", n))
            if sigma is None:
                break
            y = p[sigma]
            odds = sum(z % 2 for z in p[:sigma])
            # The n^(3/20) weighted-Q coefficient contracts by 2^(-2/5).
            # Raise [lambda^(1/4)*(y/n)^(3/20)] to power 20.
            need(3**(5*odds)*y**3*(1 << 8) <= (1 << (5*sigma))*n**3,
                 ("weighted source moment", n))
            incoming_t += sigma
            incoming_o += odds
            n, windows = y, windows+1
        finite_inventory(m, min(500, incoming_t+10))
    # The tail-space extremal input uses actual all-odd integer sources.
    for j in range(2, 81):
        n, h = 2**j-1, j-1
        x = n
        for _ in range(h):
            need(x % 2 == 1, ("tail extremizer", j))
            x = step(x)
        need(x == 2*3**(j-1)-1 and x > n//2, ("late atom retained", j))
    print(json.dumps({"test": "head_windows", "controls": len(controls),
                      "weighted_moment": "3/20", "paid_band_decay": "2^(-k/10)",
                      "late_bound": "open"}), flush=True)


def survivor_counterexample():
    records = {}
    for n in range(16, 32):
        p, _ = orbit(n)
        sig = next(t for t, x in enumerate(p) if t and 2*x<=n)
        records[n] = p[:sig]
    witness = None
    for t in range(1, max(map(len, records.values()))):
        active = [(n, p[t]) for n, p in records.items() if t < len(p)]
        if active and all(x % 2 for _, x in active):
            witness = {"time": t, "active_sources_and_states": active}
            break
    need(witness == {"time": 11, "active_sources_and_states": [(27, 91), (31, 103)]},
         "exact complete-band survivor control")
    # Every active column grows by (3/2)^(1/4), and no odd step can half-descend.
    print(json.dumps({"test": "survivor_contraction_failure", **witness,
                      "next_mass_factor_fourth": "3/2"}), flush=True)


def main():
    even_resolvent_family()
    coasting_row(5, 8, 13)
    coasting_row(41, 65, 60)
    head_windows()
    survivor_counterexample()
    print(json.dumps({"exact_checks": "passed", "complete_head_norm": "open"}), flush=True)


if __name__ == "__main__":
    main()
