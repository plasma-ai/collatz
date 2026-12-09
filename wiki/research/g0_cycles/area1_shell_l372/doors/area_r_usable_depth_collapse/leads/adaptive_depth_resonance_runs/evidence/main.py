"""Exact re-derivation of the witnessed gcd-resonance-run certificates.

What this checks (all exact integer arithmetic, standard library only):

1. CF digits of log2 3, interval-certified: lower/upper scaled-integer
   bounds on ln 2 and ln 3 from the atanh series, the CF of both
   rational endpoints, and only the common prefix kept (3,400+ digits
   validated; anchors p_7/q_7 = 485/306 and p_9/q_9 = 24727/15601
   asserted).
2. The determinant recurrence H_{r+1} = a_{r+1} H_r + H_{r-1} for
   H_r = p_j q_r - p_r q_j, and consecutive coprimality
   gcd(H_r, H_{r+1}) = 1, exhaustively at j = 171 and j = 3357.
3. The reuse law gcd(H_u, H_v) | K(a_{u+2}..a_v) on sampled pairs at
   j = 171, plus the exact five-run reuse instance: prime 23 reappears
   at ladder indices 2502 < 2504 and its common order 11 divides the
   intervening continuant K(a_2504) = a_2504 = 22.
4. The certified runs. Length 3 at j = 171: depths m = 42, 43, 44
   (ladder indices r = j - m), witness primes 5, 71, 5 with common
   orders h_P = lcm(ord_P(2), ord_P(3)) = 4, 35, 4, each dividing its
   exact determinant |H_r|. Length 5 at j = 3357: depths m = 851..855,
   witness primes (47, 19, 23, 5, 23), common orders
   (23, 18, 11, 4, 11), each dividing its determinant.
5. The adjacent-reuse control: in both runs, no single witness prime's
   common order divides two ADJACENT determinants (the coprimality
   theorem in action); the sanity anchor gcd instance d(4,11) = 1551
   is divisible by 23's common order 11 (the Theorem CG resonance).

Exit 0 iff every check passes. Runtime: ~5 s.
"""

from __future__ import annotations

from math import gcd

DIGITS = 4200  # decimal digits of working precision


def atanh_inv_bounds(q: int, scale: int) -> tuple[int, int]:
    """Return scaled-integer lower/upper bounds on atanh(1/q)."""
    total = 0
    k = 0
    p = q
    while True:
        term = scale // ((2 * k + 1) * p)
        if term == 0:
            break
        total += term
        k += 1
        p *= q * q
    # each floor division loses < 1; the dropped tail is < 2 more units
    return total, total + k + 2


def cf_of_rational(num: int, den: int, max_terms: int) -> list[int]:
    """Return up to max_terms continued-fraction partial quotients of num/den."""
    terms = []
    while den and len(terms) < max_terms:
        a, r = divmod(num, den)
        terms.append(a)
        num, den = den, r
    return terms


def continuant(terms: list[int]) -> int:
    """Return the continuant polynomial K(terms) in exact integers."""
    if not terms:
        return 1
    km2, km1 = 1, terms[0]
    for t in terms[1:]:
        km2, km1 = km1, t * km1 + km2
    return km1


def multiplicative_order(a: int, m: int) -> int:
    """Return the multiplicative order of a modulo m."""
    order, x = 1, a % m
    while x != 1:
        x = x * a % m
        order += 1
    return order


def common_order(prime: int) -> int:
    """Return lcm(ord_prime(2), ord_prime(3))."""
    o2 = multiplicative_order(2, prime)
    o3 = multiplicative_order(3, prime)
    return o2 * o3 // gcd(o2, o3)


def main() -> None:
    """Verify the witnessed gcd-resonance-run certificates in exact integers."""
    checks = 0

    # --- 1. interval-certified CF of log2 3
    scale = 10 ** (DIGITS + 30)
    l2lo, l2hi = atanh_inv_bounds(3, scale)
    l2lo, l2hi = 2 * l2lo, 2 * l2hi  # ln 2
    l32lo, l32hi = atanh_inv_bounds(5, scale)
    l3lo, l3hi = l2lo + 2 * l32lo, l2hi + 2 * l32hi  # ln 3

    cf_lo = cf_of_rational(l3lo, l2hi, 5000)
    cf_hi = cf_of_rational(l3hi, l2lo, 5000)
    a: list[int] = []
    for x, y in zip(cf_lo, cf_hi):
        if x != y:
            break
        a.append(x)
    if len(a) <= 3400:
        raise AssertionError(f'only {len(a)} validated CF digits')
    if a[:10] != [1, 1, 1, 2, 2, 3, 1, 5, 2, 23]:
        raise AssertionError(f'unexpected CF prefix: {a[:10]}')
    checks += 1
    print(f'CF_VALIDATED digits={len(a)} prefix={a[:10]}')

    p = [a[0], a[1] * a[0] + 1]
    q = [1, a[1]]
    for n in range(2, len(a)):
        p.append(a[n] * p[n - 1] + p[n - 2])
        q.append(a[n] * q[n - 1] + q[n - 2])
    if (p[7], q[7]) != (485, 306):
        raise AssertionError(f'unexpected convergent 7: {(p[7], q[7])}')
    if (p[9], q[9]) != (24727, 15601):
        raise AssertionError(f'unexpected convergent 9: {(p[9], q[9])}')
    checks += 1
    print('LADDER_ANCHORS PASS (485/306, 24727/15601)')

    def det_h(r: int, j: int) -> int:
        return p[j] * q[r] - p[r] * q[j]

    # --- 2. recurrence + consecutive coprimality, exhaustive at both levels
    for j in (171, 3357):
        for r in range(1, j - 1):
            if det_h(r + 1, j) != a[r + 1] * det_h(r, j) + det_h(r - 1, j):
                raise AssertionError(f'recurrence failed at j={j}, r={r}')
        for r in range(0, j - 1):
            if gcd(det_h(r, j), det_h(r + 1, j)) != 1:
                raise AssertionError(f'consecutive coprimality failed at j={j}, r={r}')
    checks += 1
    print('RECURRENCE_AND_CONSECUTIVE_COPRIMALITY PASS j=171,3357')

    # --- 3. reuse law: sampled pairs at j = 171, plus the exact 23-instance
    for u in range(0, 160, 7):
        for v in range(u + 2, min(u + 30, 170)):
            g = gcd(det_h(u, 171), det_h(v, 171))
            if continuant(a[u + 2 : v + 1]) % g != 0:
                raise AssertionError(f'reuse law failed: {(u, v, g)}')
    if a[2504] != 22:
        raise AssertionError(f'expected a[2504] == 22, got {a[2504]}')
    if common_order(23) != 11:
        raise AssertionError(f'expected common_order(23) == 11, got {common_order(23)}')
    if abs(det_h(2502, 3357)) % 11 != 0 or abs(det_h(2504, 3357)) % 11 != 0:
        raise AssertionError('11 does not divide H(2502, 3357) and H(2504, 3357)')
    if continuant(a[2504:2505]) % 11 != 0:  # K(a_2504) = 22
        raise AssertionError('11 does not divide K(a_2504)')
    checks += 1
    print('REUSE_LAW PASS (sampled j=171; 23-instance: 11 | a_2504 = 22)')

    # --- 4. the certified runs (m = depth, r = j - m)
    run3 = [(171, 42, 5, 4), (171, 43, 71, 35), (171, 44, 5, 4)]
    for j, m, prime, h_claim in run3:
        r = j - m
        h = common_order(prime)
        if h != h_claim:
            raise AssertionError(f'order mismatch: {(prime, h, h_claim)}')
        if abs(det_h(r, j)) % h != 0:
            raise AssertionError(f'divisibility failed: {(j, m, prime)}')
    checks += 1
    print('RUN_LENGTH_3 PASS j=171 m=42,43,44 primes (5,71,5) orders (4,35,4)')

    run5 = list(zip(range(851, 856), (47, 19, 23, 5, 23), (23, 18, 11, 4, 11)))
    for m, prime, h_claim in run5:
        j, r = 3357, 3357 - m
        h = common_order(prime)
        if h != h_claim:
            raise AssertionError(f'order mismatch: {(prime, h, h_claim)}')
        if abs(det_h(r, j)) % h != 0:
            raise AssertionError(f'divisibility failed: {(m, prime)}')
    checks += 1
    print(
        'RUN_LENGTH_5 PASS j=3357 m=851..855 primes (47,19,23,5,23) '
        'orders (23,18,11,4,11)'
    )

    # --- 5. adjacent-reuse control + Theorem CG anchor
    for j, ms in ((171, range(42, 45)), (3357, range(851, 856))):
        primes = {prime for (_, prime, _) in run5} if j == 3357 else {5, 71}
        for prime in primes:
            h = common_order(prime)
            for m in ms:
                r = j - m
                both = abs(det_h(r, j)) % h == 0 and abs(det_h(r - 1, j)) % h == 0
                if both:
                    raise AssertionError(f'adjacent reuse found: {(j, m, prime)}')
    d_4_11 = abs(det_h(4, 11))
    if d_4_11 != 1551 or d_4_11 % 11 != 0:
        raise AssertionError(f'unexpected CG anchor d(4, 11): {d_4_11}')
    checks += 1
    print('ADJACENT_REUSE_CONTROL PASS; CG_ANCHOR d(4,11)=1551, 11 | 1551')

    print(f'RESULT: PASS ({checks}/7 check groups)')


if __name__ == '__main__':
    main()
