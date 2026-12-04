"""Exact periodic carries, residue phases, and a finite monomial box."""

from itertools import product

from tools import Checker, evidence_parser

from monomial import cycle_forms, cycles, gauge, rate


def transport(checker):
    exact = True
    count = 0
    for t in range(2, 11):
        block_base = 1 << t
        modulus = block_base - 1
        for a in range(1, modulus):
            if 3*a % modulus == 0:
                continue
            expected_carry, image = divmod(3*a, modulus)
            for bottom in ('', '0', '1', '01', '110', '1011'):
                b = len(bottom)
                u = int(bottom, 2) if bottom else 0
                bottom_base = 1 << b
                carry, low = divmod(3*u+2, bottom_base)
                shift = bottom_base
                for _ in range(2):
                    carry, digit = divmod(3*a+carry, block_base)
                    low += shift * digit
                    shift *= block_base
                exact = exact and carry == expected_carry
                for prefix in (1, 2, 3, 7, 13):
                    for k in (2, 5):
                        power = block_base ** k
                        n = (prefix*power + a*(power-1)//modulus)*bottom_base + u
                        tail_power = block_base ** (k-2)
                        target = ((3*prefix+carry)*tail_power + image*(tail_power-1)//modulus)*shift + low
                        exact = exact and 3*n+2 == target
                        count += 1
    checker.check('complete integer transport identities', exact and count > 100000)
    # At t=2, a=1, both carries 0 and 1 are fixed, with outputs 3 and 0.
    checker.check('excluded zero-residue boundary has two fixed carries',
                  [divmod(3+j, 4) for j in (0, 1)] == [(0, 3), (1, 0)])
    boundary = True
    for prefix in (1, 2, 3, 7, 13):
        for k in range(1, 65):
            repeated = prefix * 4**k + (4**k-1)//3
            boundary = boundary and 3*(4*repeated)+2 == (3*prefix)*2**(2*k+2)+(2**(2*k)-1)*4+2
            boundary = boundary and 3*(2*repeated)+2 == (3*prefix+1)*2**(2*k+1)
    checker.check('literal alternating-boundary transports with both carries', boundary)
    annihilator = [[0, 0], [0, 1]]
    checker.check('a singular prefix can erase an expanding direction',
                  [sum(row[i]*([2**8, 0][i]) for i in range(2)) for row in annihilator] == [0, 0])


def residue_checks(checker):
    dimensions = []
    transition = True
    for exponent in range(5):
        modulus = 3 ** exponent
        sets = []
        # Congruence compatibility describes these basis supports exactly.
        for residue in range(modulus):
            divisor = min(modulus, 9)
            support = {r for r in range(9) if r % divisor == residue % divisor}
            sets.append(support)
        dimensions.append(len(sets[0]))
        for c, support in enumerate(sets):
            for bit in (0, 1):
                transition = transition and {(2*r+bit) % 9 for r in support} == sets[(2*c+bit) % modulus]
    checker.check('modulo-nine counterexample phase dimensions', dimensions == [9, 3, 1, 1, 1])
    checker.check('exact digit transport of every tested phase', transition)


def monomial_checks(checker):
    candidates = list(product(range(-1, 2), repeat=6))
    totals = []
    for length in (3, 5, 7, 8, 10, 12):
        components = cycles(length)
        forms = {n: cycle_forms(length, n) for component in components for n in component}
        retained = []
        for weights in candidates:
            if all(len({rate(forms[n], weights) for n in component}) == 1 for component in components):
                retained.append(weights)
        candidates = retained
        totals.append(len(candidates))
    checker.check('complete unclipped 729-pair enumeration', totals == [171, 34, 11, 11, 11, 11])
    checker.check('every final survivor has a common scalar gauge', all(gauge(w) for w in candidates))
    # Every weight shifts by 2, so every length-t log rate shifts by 2t.
    # The helper returns six times the log radius to clear cycle denominators.
    rescaling = True
    for weights in candidates:
        shifted = [w+2 for w in weights]
        for length in (3, 5):
            for component in cycles(length):
                for n in component:
                    forms = cycle_forms(length, n)
                    rescaling = rescaling and rate(forms, shifted) == rate(forms, weights)+12*length
                    rescaling = rescaling and rate(forms, shifted) > 0
    checker.check('common expansion removes clipping without changing equalities', rescaling)


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker(quiet=True)
    transport(checker)
    residue_checks(checker)
    monomial_checks(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
