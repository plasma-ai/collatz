"""Exact checks for the real and three-adic limits of inverse chains.

All arithmetic is integer or rational. The universal statements are
proved in real_ternary_limit.md; these checks replay the chain
identities on literal positive integer chains, the coincidence of the
two limits at the trivial cycle and at two rational cycles, the scaling
to 3x+q, and the witness transitions of the max-plus certificate
obstruction. Expected runtime: about a second.
"""

from __future__ import annotations

import itertools
from fractions import Fraction

from util.exact_price_checks import fence_word

BOUND = 200000
ROOTS = (200003, 425645, 2 * 3**12 - 1, 86093441, 3**40 + 2)
DEPTH = 60


def inverse_chain(root: int, word: list[int], q: int = 1) -> list[int] | None:
    """Return the literal inverse chain of x -> (3x+q)/2^v along word, or None."""
    values = [root]
    for a in word:
        child, remainder = divmod((values[-1] << a) - q, 3)
        if remainder or child <= 0 or child % 2 != 1:
            return None
        forward = 3 * child + q
        if (forward & -forward).bit_length() - 1 != a or forward >> a != values[-1]:
            return None
        values.append(child)
    return values


def mixed_word(root: int, depth: int, seed: int) -> list[int]:
    """Build an admissible word, choosing among the first three exponents.

    The choice is a fixed linear congruential sequence; a dead child,
    one divisible by three, is never chosen, so the chain continues.
    """
    word, y, state = [], root, seed
    for _ in range(depth):
        first = 2 if y % 3 == 1 else 1
        alive = [a for a in (first, first + 2, first + 4) if (((y << a) - 1) // 3) % 3]
        state = (1103515245 * state + 12345) % 2**31
        a = alive[state % len(alive)]
        word.append(a)
        y = ((y << a) - 1) // 3
    return word


def valuation_two(n: int) -> int:
    """Return v_2 of a nonzero integer."""
    return (n & -n).bit_length() - 1


def odd_step(x: int) -> int:
    """Return U(x) for a positive odd integer x."""
    v = 3 * x + 1
    return v >> valuation_two(v)


def limit_checks() -> dict[str, bool]:
    """Check Theorem 1, Corollary 2, Propositions 4 to 6 on finite data."""
    results: dict[str, bool] = {}

    # Theorem 1 on literal chains: S_m = n(1-P_m), 3^m y_m = n 2^A_m P_m
    identity_ok = chains_ok = True
    for index, n in enumerate(ROOTS):
        if n % 3 == 0:
            chains_ok = False
            continue
        word = mixed_word(n, DEPTH, index + 1)
        values = inverse_chain(n, word)
        if values is None:
            chains_ok = False
            continue
        partial, product, exponent, numerator = Fraction(0), Fraction(1), 0, 0
        for m in range(1, DEPTH + 1):
            a = word[m - 1]
            partial += Fraction(3 ** (m - 1), 2 ** (exponent + a))
            exponent += a
            # C_m = sum_{i<m} 3^i 2^(A_m-A_(i+1)) satisfies C_m = 2^a C_(m-1) + 3^(m-1)
            numerator = (numerator << a) + 3 ** (m - 1)
            y = values[m]
            product *= Fraction(3 * y, 3 * y + 1)
            identity_ok = identity_ok and (
                partial == n * (1 - product)
                and Fraction(3**m * y, n * 2**exponent) == product
                and numerator + 3**m * y == 2**exponent * n
            )
    results['five literal inverse chains of length 60 are admissible from roots outside F'] = chains_ok
    results['each satisfies S_m=n(1-P_m), 3^m y_m=n 2^A_m P_m and the integer form exactly'] = identity_ok

    # Corollary 2(a): the word of twos at one
    twos_ok = True
    for m in range(1, 51):
        values = inverse_chain(1, [2] * m)
        partial = sum(Fraction(3**i, 4 ** (i + 1)) for i in range(m))
        product = Fraction(3, 4) ** m
        twos_ok = twos_ok and values == [1] * (m + 1) and partial == 1 - product
    results['at one the word of twos has P_m=(3/4)^m and S_m=1-(3/4)^m through m=50'] = twos_ok

    # Corollary 2(b) and Proposition 4: the word (3,1,1) and 3x+5
    w = [3, 1, 1]
    q_sum = sum(Fraction(3**i, 2 ** sum(w[: i + 1])) for i in range(3))
    value = q_sum / (1 - Fraction(27, 32))
    cycle5 = inverse_chain(19, w * 4, q=5)
    results['the word (3,1,1) has common sum 19/5, and 3x+5 has the inverse cycle 19,49,31'] = (
        value == Fraction(19, 5) and cycle5 is not None and cycle5[:4] == [19, 49, 31, 19]
        and cycle5 == [19, 49, 31] * 4 + [19] and 19 % 5 != 0
    )

    # Corollary 2(b) and Proposition 4: the balanced 971-letter word
    w = fence_word()
    k, total = len(w), sum(w)
    d = 2**total - 3**k
    c_word = 0
    for i, a in enumerate(w):
        c_word = (c_word << a) + 3**i
    cycle_d = inverse_chain(c_word, w * 2, q=d)
    results['the 971-letter word gives a 3x+D inverse cycle from C(w), all values above 238670 D'] = (
        cycle_d is not None and cycle_d[k] == c_word and cycle_d[2 * k] == c_word
        and min(cycle_d) > 238670 * d and c_word % 2 == 1
    )
    results['for the 971-letter word D does not divide C(w), so 3x+1 has no integer return along it'] = (
        c_word % d != 0
    )

    # Proposition 7: every word returns for 3x+D at C(w); for 3x+1 only powers of (2) do
    divisible_ok = return_ok = True
    words = 0
    for length in range(1, 8):
        for word in itertools.product(range(1, 7), repeat=length):
            exponent_sum = sum(word)
            denominator = 2**exponent_sum - 3**length
            if denominator <= 0:
                continue
            numerator = 0
            for i, a in enumerate(word):
                numerator = (numerator << a) + 3**i
            words += 1
            divisible_ok = divisible_ok and (numerator % denominator == 0) == all(a == 2 for a in word)
            returned = inverse_chain(numerator, list(word), q=denominator)
            return_ok = return_ok and returned is not None and returned[-1] == numerator
    results[f'all {words} words with K<=7, exponents<=6 and D>0 return for 3x+D at C(w)'] = return_ok
    results['among them D divides C(w) exactly for the powers of (2)'] = divisible_ok

    # Proposition 4: scaling and the digit law for 3x+q
    scaling_ok = digit_ok = True
    for q in (5, 7, 11, 13):
        for x in range(1, 400, 2):
            for a in range(1, 9):
                plain, remainder = divmod((x << a) - 1, 3)
                scaled, remainder_q = divmod(((q * x) << a) - q, 3)
                scaling_ok = scaling_ok and (remainder == 0) == (remainder_q == 0)
                scaling_ok = scaling_ok and (remainder != 0 or scaled == q * plain)
        for y in range(1, 400, 2):
            firsts = [a for a in (1, 2) if ((y << a) - q) % 3 == 0]
            if not firsts:
                continue
            a = firsts[0]
            children = [((y << (a + 2 * i)) - q) // 3 for i in range(3)]
            digit_ok = digit_ok and children[1] == 4 * children[0] + q and children[2] == 4 * children[1] + q
            digit_ok = digit_ok and sorted(child % 3 for child in children) == [0, 1, 2]
    results['3x+q branches scale by q, and R_(a+2)=4R_a+q runs through all residues, q=5,7,11,13'] = (
        scaling_ok and digit_ok
    )

    # Proposition 6: the three witness transitions
    near_one = near_minus_one = landing = True
    for j, k_exp in ((1, 1), (2, 1), (4, 3), (8, 5), (12, 7)):
        modulus = 2**j * 3**k_exp
        big = j + 5
        t = 2 * BOUND // (2**big * 3**k_exp) + 7
        x = 1 + 2**big * 3**k_exp * t
        y = odd_step(x)
        near_one = near_one and (
            valuation_two(3 * x + 1) == 2 and y % modulus == x % modulus and y < x
            and valuation_two(y - 1) == valuation_two(x - 1) - 2 and y > BOUND
        )
        x = -1 + 2**big * 3**k_exp * t
        y = odd_step(x)
        near_minus_one = near_minus_one and (
            valuation_two(3 * x + 1) == 1 and y % modulus == x % modulus and y > x > BOUND
            and valuation_two(x - 1) == valuation_two(y - 1) == 1
        )
    for big in range(2, 41):
        modulus = 2 ** (big + 1)
        base = pow(3, -1, modulus)
        x = base + modulus * ((3 * BOUND) // modulus + 1)
        y = odd_step(x)
        landing = landing and (
            x % 2 == 1 and 3 * x % modulus == 1 and valuation_two(3 * x + 1) == 1
            and valuation_two(x - 1) == 1 and valuation_two(y - 1) >= big and y > BOUND
        )
    results['near one: exponent two keeps the residue and lowers v_2(x-1) by two, above 200000'] = near_one
    results['near minus one: exponent one keeps the residue and v_2(x-1)=1, above 200000'] = near_minus_one
    results['an exponent-one step lands within 2^(-J) of one, J=2..40, above 200000'] = landing
    return results
