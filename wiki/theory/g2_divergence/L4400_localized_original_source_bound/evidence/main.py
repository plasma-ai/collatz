"""Exact finite controls for the localized original-source bound.

Run from the repository root with uv run --no-sync python -O followed by
this path. Integer and Fraction arithmetic only; no external data files.
Checks quadratic transfer, complete-orbit source balance with terminal
energy, and nonzero integer return-precision bounds. Expected runtime:
a few seconds. Finite checks do not prove the infinite Fourier estimate.
The --quick option runs the same inexpensive domain.
"""

from fractions import Fraction as Q

from tools import Checker, evidence_parser


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def valuation2(n):
    require(n != 0, "valuation at zero must be handled separately")
    n = abs(n)
    return (n & -n).bit_length() - 1


def shortcut(n, a=3, c=1):
    return (a*n+c)//2 if n % 2 else n//2


def prefix_residue(bits, start, length):
    modulus = 1 << length
    inverse3 = pow(3, -1, modulus)
    residue = 0
    for bit in reversed(bits[start:start+length]):
        residue = ((2*residue-1)*inverse3 if bit else 2*residue) % modulus
    return residue


def genuine_controls():
    controls = []
    cases = [(1, 3, 1), (5, 3, -1), (17, 3, -1)]
    cases += [((4**j-1)//3, 3, 1) for j in range(1, 7)]
    for n, a, c in cases:
        seen, xs = {}, []
        x = n
        while x not in seen and len(xs) < 10000:
            seen[x] = len(xs)
            xs.append(x)
            x = shortcut(x, a, c)
        require(x in seen, "control is complete")
        tail_start = seen[x]
        successors = xs[1:]+[x]
        require(all(y == shortcut(z, a, c) for z, y in zip(xs, successors)),
                "actual orbit has zero source defect")
        controls.append({"seed": n, "a": a, "c": c, "preperiod": tail_start,
                         "period": len(xs)-tail_start, "defect": 0})
    x = 7
    for _ in range(24):
        x = shortcut(x, 5, 1)
    require(x == 68354, "finite quinary endpoint preserved")
    return {"complete": controls, "quinary_seed": 7, "quinary_steps": 24,
            "quinary_endpoint": x, "no_infinite_quinary_assertion": True}


def quadratic_transfer_tests():
    cases = 0
    for seed, a, c in ((27, 3, 1), (5, 3, -1), (7, 5, 1)):
        xs, x = [], seed
        for _ in range(40):
            xs.append(x)
            x = shortcut(x, a, c)
        s = Q(2, 5)
        for q in range(1, 8):
            modulus = 1 << (q+1)
            half = modulus//2
            fine, image = [Q(0)]*modulus, [Q(0)]*half
            for t, n in enumerate(xs):
                fine[n % modulus] += s**t
                image[shortcut(n, a, c) % half] += s**t
            inverse = pow(a, -1, modulus)
            cross = sum(fine[2*k]*fine[((2*k-c)*inverse) % modulus]
                        for k in range(half))
            require(sum(x*x for x in image) == sum(x*x for x in fine)+2*cross,
                    "exact one-source quadratic transfer identity")
            cases += 1
    # The unrestricted mixed term has both signs even at depths <=1.
    require(shortcut(1) == shortcut(4) == 2, "low-depth collision control")
    return {"exact_cases": cases, "collision_pair": [1, 4],
            "input_squared_norm": 2, "plus_image_squared_norm": 4,
            "minus_image_squared_norm": 0,
            "scope": "The two-monomial controls test a free quadratic absorption, not a divergent orbit."}


def source_balance_tests():
    balance_cases = 0
    for seed, a, c in ((1, 3, 1), (3, 3, 1), (27, 3, 1),
                       (5, 3, -1), (1, 5, 1)):
        seen, xs, x = {}, [], seed
        while x not in seen and len(xs) < 1000:
            seen[x] = len(xs)
            xs.append(x)
            x = shortcut(x, a, c)
        require(x in seen, "source-balance control is complete")
        tail = seen[x]
        period = len(xs)-tail
        for s in (Q(2, 5), Q(-2, 5)):
            coefficients = [s**t if t < tail else s**t/(1-s**period)
                            for t in range(len(xs))]
            def groups(q):
                vector = [Q(0)]*(1 << q)
                for n, coefficient in zip(xs, coefficients):
                    vector[n % len(vector)] += coefficient
                return vector
            def energy(q):
                return sum(z*z for z in groups(q))
            accumulated = Q(0)
            for q in range(1, 7):
                fine = groups(q+1)
                inverse = pow(a, -1, len(fine))
                cross = sum(fine[2*k]*fine[((2*k-c)*inverse) % len(fine)]
                            for k in range(1 << q))
                source = sum(coefficient for n, coefficient in zip(xs, coefficients)
                             if (shortcut(n, a, c)-seed) % (1 << q) == 0)
                require(energy(q) == 1+s*s*energy(q+1)+2*s*s*cross+2*s*source,
                        "quadratic balance retains exact original source")
                accumulated += s**(2*(q-1))*(2*s*s*cross+2*s*source)
                rhs = sum(s**(2*j) for j in range(q))+s**(2*q)*energy(q+1)+accumulated
                require(energy(1) == rhs, "finite dyadic telescope retains terminal energy")
                balance_cases += 1
    nonreturn_checks = 0
    for seed, a, c, length in ((3, 3, 1, 200), (27, 3, 1, 200),
                                (85, 3, 1, 200), (7, 5, 1, 24)):
        x = seed
        for t in range(1, length+1):
            x = shortcut(x, a, c)
            require(x != seed, "nonreturn control must not return to its original seed")
            v = valuation2(x-seed)
            require((1 << (v+t)) <= 2*(seed+1)*a**t,
                    "exact height bound on original-source return precision")
            nonreturn_checks += 1
    return {"exact_balance_cases": balance_cases,
            "exact_nonreturn_precision_bounds": nonreturn_checks,
            "periodic_sources_used_only_for_balance_not_nonreturn_bound": True}


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    try:
        controls = genuine_controls()
        checker.check('complete positive and signed controls; finite quinary endpoint',
                      len(controls['complete']) == 9 and controls['quinary_endpoint'] == 68354)
        quadratic = quadratic_transfer_tests()
        checker.check('quadratic transfer on three maps and seven dyadic levels',
                      quadratic['exact_cases'] == 21)
        balance = source_balance_tests()
        checker.check('complete-orbit source balances and finite telescopes',
                      balance['exact_balance_cases'] == 60)
        checker.check('nonzero integer source-precision bounds',
                      balance['exact_nonreturn_precision_bounds'] == 624)
    except (RuntimeError, ValueError, ZeroDivisionError) as error:
        checker.check(str(error), False)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
