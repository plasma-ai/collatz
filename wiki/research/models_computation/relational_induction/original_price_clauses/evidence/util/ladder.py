"""Corrected coverage, a paid terminal progression, and exact repair failures."""

from __future__ import annotations

from fractions import Fraction as Q
from itertools import combinations

from .common import PBAD, B, V, affine, crt_native, follow, require, step
from .escape import CORE, terminal_family


def word(x, length):
    out = []
    for _ in range(length):
        out.append('O' if x & 1 else 'E')
        x = step(x)
    return ''.join(out)


def exponent_lift(e0, period, residue, bits):
    require(
        period % 2 == 0 and period % 4 == 2 and (residue - e0) % 2 == 0,
        'compatible binary and ternary exponent constraints',
    )
    modulus = 2 ** (bits - 1)
    shift = ((residue - e0) // 2 * pow(period // 2, -1, modulus)) % modulus
    e = e0 + period * shift
    require(
        (e - e0) % period == 0 and (e - residue) % 2**bits == 0,
        'exact full-provenance exponent lift',
    )
    return e


def ladder_checks():
    H = 'OOE' * 16 + CORE
    AH, CH, DH = affine(H)
    W38 = 'OOE' + V * 38 + B * 7 + PBAD
    AW, CW, DW = affine(W38)
    alpha = Q(2 * AW * DH, AH * DW)
    beta = Q(DH * (2 * CW + DW) - CH * DW, AH * DW)
    require(
        alpha == Q(3**449, 2**713) < 1 and 0 < beta / (1 - alpha) < 2**418,
        'whole L8268 family is paid by L8270',
    )
    for s in (2, 3, 4, 5):
        n = crt_native(W38 + 'O' * s + 'EO' + 'OEO' * 20)
        k = follow(n, W38)
        helper = Q(DH * (2 * k + 1) - CH, AH)
        require(
            helper.denominator == 1 and 0 < helper < n,
            'full-source paid complement fixture',
        )
        require(
            follow(helper.numerator, H + 'O' * (s + 1) + 'EE')
            == follow(n, W38 + 'O' * s + 'EO'),
            'native asynchronous join',
        )
    AS, CS, DS = affine('OOEO')
    AJ, CJ, DJ = affine('OOOEE')
    require(
        Q(AS, DS) == Q(2 * AJ, DJ) and Q(CS, DS) == Q(AJ + CJ, DJ),
        'complementary join identity',
    )

    family = terminal_family(r=53)
    e0 = int(family['e'])
    AN, BN, DN = (int(family[k]) for k in ('n_coeff', 'n_const', 'n_denom'))
    W53 = 'OOE' + V * 53 + B * 7 + PBAD
    AW, CW, DW = affine(W53)
    alpha53 = Q(2 * AW * DH, AH * DW)
    beta53 = Q(DH * (2 * CW + DW) - CH * DW, AH * DW)
    require(
        alpha53 == Q(3**554, 2**878) > 1 and beta53 > 0,
        'first genuine fixed-core price boundary',
    )
    require(
        128 * AN > DN > 64 * AN and e0 > abs(BN).bit_length() + 610,
        'r=53 original lies strictly between 2**(e-7) and 2**(e-6)',
    )
    J, d = 49, 6
    modulus = 2**J
    Y = pow(3, e0 - 3, modulus)
    F = word((Y - 1) % modulus, J)
    G = word((Y * pow(3**d, -1, modulus) - 1) % modulus, J)
    require(
        F == 'EEEOOOOOEOOEOEOOEEEEOEEEOOOEEEEEEOEEEEEEOEEEEOOEO'
        and G == 'EEEEEOEOOEOEOEOOEOOEEOOEOOEOOOOEEEEOOOOEEOEEOOOEE',
        'literal paid ladder word pair',
    )
    AF, CF, DF = affine(F)
    AG, CG, DG = affine(G)
    require(
        AF * 3**d == AG and DF == DG == 2**49 and CF - AF == CG - AG,
        'uniform ladder merger identity',
    )
    require(
        int(family['period']) == 2 * 3**677 and pow(3, 2**47, 2**49) == 1,
        'full exponent progression and native binary refinement',
    )
    # This check is modular; it never allocates 2**e0 or 3**e0.
    require(
        follow((Y - 1) % modulus, F) is not None
        and follow((Y * pow(3**d, -1, modulus) - 1) % modulus, G) is not None,
        'both words obey the residue guards',
    )

    _AT, CT, DT = affine(B * 7 + PBAD)
    k_residue = CT * pow(DT, -1, 3**82) % 3**82
    require(
        (DH * (2 * k_residue + 1) - CH) % 3**80 == 0,
        'fixed H helper is divisible by 3 on every full guard',
    )
    AK, BK, DK = 2**64, 2**64 - 5 * 3**43, 3**43
    coefficient = Q(2 * DH * AK, AH * DK)
    constant = Q(DH * (2 * BK + DK) - CH * DK, AH * DK)
    letters = []
    for clock in range(192):
        lead, carry = coefficient - Q(AN, DN), constant - Q(BN, DN)
        require(
            lead > 0
            and e0
            > lead.denominator.bit_length() + abs(carry.numerator).bit_length() + 4,
            'every fixed-core excursion prefix remains overpriced',
        )
        if clock == 191:
            break
        odd = constant.numerator & 1
        require(constant.denominator & 1, 'native rational excursion')
        letters.append('O' if odd else 'E')
        constant = (3 * constant + 1) / 2 if odd else constant / 2
        coefficient *= Q(3 if odd else 1, 2)
    require(
        coefficient == Q(3, 16) and constant == -1,
        'overpriced excursion returns to a Mersenne entry',
    )

    AV, CV, DV = affine(V)
    required_carry = 2 * CV + DV - AV
    require(required_carry == 4587, 'companion conjugacy required carry')
    for positions in combinations(range(11), 7):
        candidate = ''.join('O' if i in positions else 'E' for i in range(11))
        require(
            affine(candidate)[1] != required_carry,
            'complete fixed-block conjugacy test',
        )

    # A native post-deflation refill in the actual r=53 exponent class.
    N, M, residue = 5, 20, 1
    for bits in range(2, M + 2):
        modulus = 2 ** (N + 2 + bits)
        candidates = (residue, residue + 2 ** (bits - 1))
        candidates = [
            q
            for q in candidates
            if ((pow(3, 2**N * q, modulus) - 1) // 2 ** (N + 2)) % 2**bits
            == (2**M - 1) % 2**bits
        ]
        require(len(candidates) == 1, 'unique exact post-deflation digit lift')
        residue = candidates[0]
    require(residue == 1756587, 'retained refill residue')
    refill_e = exponent_lift(e0, int(family['period']), 3 + 2**N * residue, N + M + 1)
    p = refill_e - 3
    deflated = (pow(3, p, 2 ** (N + M + 3)) - 1) // 2 ** (N + 2)
    require(
        p % 2 ** (N + 1) == 2**N and (deflated + 1) % 2 ** (M + 1) == 2**M,
        'exact E**7 O**20 refill',
    )
    require(
        p > 2 * (N + M + 10), 'all immediate refill helpers are above original price'
    )

    # Literal low-exponent checks support, but do not replace, the
    # general carry proof that 3**(-d)-1 never reaches zero for d>=2.
    for d in range(2, 251):
        require(
            2 * (3**d - 2**d) > 3**d - 1, 'zero-shadow carry inequality calibration'
        )
        x = Q(1, 3**d) - 1
        for _ in range(128):
            require(x != 0 and x.denominator & 1, 'bounded zero-shadow calibration')
            x = (3 * x + 1) / 2 if x.numerator & 1 else x / 2
    # Retain the redundant r=38 calibration and three long finite repairs.
    old_family = terminal_family()
    old_e, old_period = int(old_family['e']), int(old_family['period'])
    calibrations = [(old_e, 3, 26)]
    for bits, rung, depth in ((107, 60, 1065), (151, 66, 1655), (160, 64, 1066)):
        calibrations.append((exponent_lift(old_e, old_period, 3, bits), rung, depth))
    calibration_rows = []
    for ee, rung, depth in calibrations:
        modulus = 2**depth
        YY = pow(3, ee - 3, modulus)
        FF = word((YY - 1) % modulus, depth)
        GG = word((YY * pow(3**rung, -1, modulus) - 1) % modulus, depth)
        AA, CC, DD = affine(FF)
        BB, EE, NN = affine(GG)
        require(
            BB == AA * 3**rung and DD == NN and CC - AA == EE - BB,
            'retained full-native finite ladder repair',
        )
        calibration_rows.append(dict(e=str(ee), rung=rung, local_clock=depth))
    clock_rows = []
    for n, helpers, descent, meetings in (
        (7, (3, 1), 7, (7, 10)),
        (27, (13, 6), 59, (64, 66)),
    ):
        source_path, x = [n], n
        while x != 1:
            x = step(x)
            source_path.append(x)
        require(
            next(i for i, x in enumerate(source_path) if x < n) == descent,
            'physical first-descent clock',
        )
        for helper, expected in zip(helpers, meetings):
            path, x = {helper}, helper
            while x != 1:
                x = step(x)
                path.add(x)
            path.add(2)
            require(
                next(i for i, x in enumerate(source_path) if x in path) == expected,
                'actual merger clock includes every macro',
            )
        clock_rows.append(dict(n=n, first_descent=descent, mergers=list(meetings)))
    return dict(
        full_l8268_closure=dict(
            source_clock=840, helper_clock=127, alpha=str(alpha), beta=str(beta)
        ),
        terminal_family=family,
        paid_ladder=dict(
            d=6,
            length=49,
            source_word=F,
            helper_word=G,
            shared_carry=CF - AF,
            refined_period=str(2**47 * 3**677),
        ),
        core_excursion=''.join(letters),
        refill=dict(e=str(refill_e), N=N, M=M, residue=residue),
        physical_clocks=clock_rows,
        r38_calibrations=calibration_rows,
    )
