"""Grouped native recoding of the source-first 2-F remainder, exact first test."""

from __future__ import annotations

from itertools import product

from util.native_binary_recodings import literal_z, remainder_control, source_lift

P, Q, D = 243, 128, 115


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def fixtures(k):
    rows = []
    for bits in product((0, 1), repeat=k + 1):
        z, _, _, _, _ = source_lift(bits)
        y = (115 * z + 172) // 36
        ys = [y]
        for s in bits:
            ys.append((P * ys[-1] - D * s) // Q)
        rr = [2 * ys[i] - ys[i + 1] for i in range(k + 1)]
        need(all(x % D == 107 for x in rr), 'all remainder sources in original class')
        rows.append({'bits': bits, 'start': rr[0], 'end': rr[-1]})
    return rows


def scan(k):
    data = fixtures(k)
    pk, qk = P**k, Q**k
    # A constant-zero input has a fixed formal remainder zero, so its
    # native k-block deposit is E*(P^k-Q^k)/D. The native deposit maximum
    # bounds E. E must be nonnegative; a zero value is also allowed in search.
    emax = D * ((4**k - 1) * pk) // (pk - qk)
    hits = []
    tested = 0
    for delta in range(1, 355):
        need(13 * delta < Q * 36, 'strict leading source contraction')
        ebase = 107 * delta % D
        for e in range(ebase, emax + 1, D):
            tested += 1
            words = []
            valid = True
            for row in data:
                start = (delta * row['start'] - e) // D
                end = (delta * row['end'] - e) // D
                # The positive lifts used here are already far above the finite
                # intercept bound, but assert it rather than relying on it.
                need(start > 1 and end > 1, 'positive literal recoding test')
                actual, word, p, _ = literal_z(start, 7 * k)
                if p != pk or actual != end:
                    valid = False
                    break
                words.append(word)
            if valid:
                hits.append({'delta': delta, 'E': e, 'words': words})
    return {
        'block_letters': k,
        'E_upper_bound': emax,
        'contracting_integral_embeddings_tested': tested,
        'hits': hits,
    }


def run():
    deposits = {e for e, _ in remainder_control()['five_odd_deposits']}
    aps = [
        (base, gap)
        for base in deposits
        for gap in range(1, 212)
        if all(base - j * gap in deposits for j in (-1, 0, 1, 2))
    ]
    out = {'native_four_digit_progressions': aps, 'grouped_tests': []}
    for k in (1, 2, 3):
        row = scan(k)
        out['grouped_tests'].append(row)
    return out
