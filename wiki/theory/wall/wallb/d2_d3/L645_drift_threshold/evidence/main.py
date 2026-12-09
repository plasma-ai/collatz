#!/usr/bin/env python3
"""Evidence for L645 (the drift-threshold lemma T1-T6).

Self-contained (standard library only, no input files); every rule is
re-derived from its definition.  Asserts T1 (drift law), T2 (event
threshold |eta| > 1 with |m| < |eta|), T3 (word envelope eta < zeta) at
every epoch of every trace over all unit heads through 13 bits, both
bump levels; recovers the three events of record; checks the gap-0
evaluation and the crossing sups (T6).  Exact int/Fraction arithmetic;
runtime ~5 s; exits 0 only after printing the coverage it verified.

NOTE on labels: this driver's internal T-numbers predate the claim's;
its T1a/T1b/T1c/T2/T3/T4 are the claim's T1+T2/T2/T3/T4+T3/T5/T6.
"""

from __future__ import annotations

from fractions import Fraction

CUT_EVENTS = ((137, 2, 6), (11072, 2, 10), (896807, 2, 14))


def pow2f(n: int) -> Fraction:
    """Compute pow2f."""
    return Fraction(1 << n) if n >= 0 else Fraction(1, 1 << -n)


def steer(x: int) -> int:
    """Least a >= 0 with (x << a) % 9 in {2, 8}."""
    if not (x % 3):
        raise AssertionError('check failed: x % 3')
    a = 0
    while (x << a) % 9 not in (2, 8):
        a += 1
    return a


def backstep(x: int) -> tuple[int, int]:
    """Compute backstep."""
    a = steer(x)
    u, rem = divmod((x << (a + 1)) - 1, 3)
    if not (rem == 0 and u & 1 and u % 3):
        raise AssertionError('check failed: rem == 0 and u & 1 and u % 3')
    return a, u


def margin(x: int) -> int:
    """Compute margin."""
    return x - 3 * (1 << (x.bit_length() - 2))


def is_deep(x: int) -> bool:
    """Deep iff m(x) <= 0; asserted equal to the bit-length drop."""
    a = steer(x)
    w = x << a
    drop = w.bit_length() - ((2 * w - 1) // 3).bit_length()
    if not (drop in (0, 1) and (margin(x) <= 0) == bool(drop)):
        raise AssertionError(
            'check failed: drop in (0, 1) and (margin(x) <= 0) == bool(drop)'
        )
    return bool(drop)


def zeta(gaps: list[int]) -> Fraction:
    """T3: the word-only drift envelope."""
    j = len(gaps)
    total = Fraction(0)
    for k in range(j):
        total += Fraction(1 << (k + sum(gaps[j - k : j])), 3 ** (k + 1))
    return total


def walk(head: int, ell: int, epochs: int) -> dict:
    """Assert T1a, T1b, T1c, T2 and T3 at every epoch of one trace."""
    x, y, eta, gaps = head, head << (2 * ell), Fraction(0), []
    events = []
    for j in range(epochs + 1):
        e = y.bit_length() - x.bit_length()
        if not (Fraction(y) / pow2f(e) - x == eta):  # T1a
            raise AssertionError('check failed: Fraction(y) / pow2f(e) - x == eta')
        if not (Fraction(margin(y)) / pow2f(e) == margin(x) + eta):  # T1b
            raise AssertionError(
                'check failed: Fraction(margin(y)) / pow2f(e) == margin(x) + eta'
            )
        m, mism = margin(x), is_deep(x) != is_deep(y)
        crit = (-eta < m <= 0) if eta > 0 else (0 < m <= -eta)
        if not (mism == crit):  # T1c
            raise AssertionError('check failed: mism == crit')
        if not (eta < zeta(gaps) or j == 0):  # T3
            raise AssertionError('check failed: eta < zeta(gaps) or j == 0')
        if mism:
            if not (abs(eta) > 1 and abs(m) < abs(eta)):  # T2
                raise AssertionError('check failed: abs(eta) > 1 and abs(m) < abs(eta)')
            events.append({'epoch': j, 'm': m, 'eta': str(eta)})
            break
        if j == epochs:
            break
        a, x = backstep(x)
        _, y = backstep(y)
        gaps.append(a)
        e_next = y.bit_length() - x.bit_length()
        eta = (pow2f(a + 1) * eta + 1 - pow2f(-e_next)) / 3
    return {'head': head, 'ell': ell, 'events': events}


def main() -> int:
    """Run the evidence verification suite."""
    # T1-T2 on the three events of record: each fires with |m| = 1, eta > 1
    recovered = []
    for head, ell, epoch in CUT_EVENTS:
        got = walk(head, ell, epoch + 1)
        if not (len(got['events']) == 1 and got['events'][0]['epoch'] == epoch):
            raise AssertionError(
                'check failed: len(got["events"]) == 1 and got["events"][0]["epoch"] == epoch'
            )
        if not (got['events'][0]['m'] == -1):
            raise AssertionError('check failed: got["events"][0]["m"] == -1')
        recovered.append((head, ell, epoch, got['events'][0]['eta']))

    # T1-T3 on a control sweep: every unit head through 13 bits, both levels
    swept, fired = 0, 0
    for b in range(3, 14):
        for head in range(1 << (b - 1), 1 << b):
            if head % 3 == 0:
                continue
            swept += 1
            for ell in (1, 2):
                fired += len(walk(head, ell, 3 * b)['events'])

    # T4: gap-0 words have zeta = 1 - (2/3)^j < 1, so no event is possible
    for j in range(1, 41):
        if not (zeta([0] * j) == 1 - Fraction(2, 3) ** j < 1):
            raise AssertionError(
                'check failed: zeta([0] * j) == 1 - Fraction(2, 3) ** j < 1'
            )

    # T4 crossing lemma: only a gap >= 1 can carry eta from below 1 to >= 1
    sups = {a: (Fraction(1 << (a + 1)) + 1) / 3 for a in range(4)}
    if not (sups[0] == 1 and all(sups[a] > 1 for a in (1, 2, 3))):
        raise AssertionError(
            'check failed: sups[0] == 1 and all(sups[a] > 1 for a in (1, 2, 3))'
        )

    print('DRIFT-THRESHOLD LEMMA CHECK PASSED')
    print(f'T1/T2 events of record (head, l, epoch, eta): {recovered}')
    print(
        f'T1-T3 asserted on {swept} unit heads through 13 bits, '
        f'both bump levels, window 3*bitlen; events fired: {fired}'
    )
    print('T4 gap-0 words: zeta_j = 1-(2/3)^j < 1 for j = 1..40')
    print(f'T4 crossing sups by gap: { {a: str(v) for a, v in sups.items()} }')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
