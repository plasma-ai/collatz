"""CONVERGE 2.11 new work, part 4: the corner demand as an m-term exponential
congruence at the FULL modulus Delta -- the object the redirect asks for.

Claim.  With u = 2*3^{-1} mod Delta, the closure demand Delta | S(w) is
equivalent to the m-term two-parameter congruence

    sum_{j=1}^{m} 2^{F_j} u^{I_j - 1} (u^{k_j} - 1)  ==  0   (mod Delta),

where block j has odd run k_j and even run e_j, F_j = sum_{l<j} e_l and
I_j = 1 + sum_{l<j} k_l.  Derivation: S = sum_i 3^{K-i} 2^{s_{i-1}}
 = 3^{K-1} sum_i u^{i-1} 2^{E_{i-1}}, with E_{i-1} the even-step count before the
i-th odd letter, constant = F_j across block j's odd run; summing each run as a
geometric series in u and clearing the invertible factor (u-1) = -3^{-1} gives
the form.  The cell also satisfies u^K * 2^{A-K} == 1 (mod Delta), from
2^A == 3^K.

Checked against the direct integer S on every m-block word of small cells, both
as an iff and as an exact value match.
"""

import sys

from itertools import combinations


def compositions(total, parts):
    if parts == 1:
        yield (total,)
        return
    for cuts in combinations(range(1, total), parts - 1):
        prev, row = 0, []
        for cut in cuts + (total,):
            row.append(cut - prev)
            prev = cut
        yield tuple(row)


def carry_s(blocks):
    bits = []
    for k, e in blocks:
        bits.extend([1] * k)
        bits.extend([0] * e)
    positions = [i for i, b in enumerate(bits) if b]
    kk = len(positions)
    return sum(3 ** (kk - 1 - j) * (1 << p) for j, p in enumerate(positions))


bad = agree = zero_cases = 0
CELLS = ((5, 8, (1, 2, 3)), (41, 65, (1, 2, 3)), (306, 485, (1, 2)),
         (15601, 24727, (1,)))
for (k_total, a_total, m_values) in CELLS:
    delta = (1 << a_total) - 3**k_total
    assert delta > 0
    u = (2 * pow(3, -1, delta)) % delta
    rel = (pow(u, k_total, delta) * pow(2, a_total - k_total, delta)) % delta
    print(f"cell ({k_total},{a_total}): Delta has {delta.bit_length()} bits; "
          f"u^K * 2^(A-K) mod Delta = {rel} (must be 1)", flush=True)
    assert rel == 1, "relation failed"
    e_total = a_total - k_total
    for m in m_values:
        if m > min(k_total, e_total):
            continue
        checked = 0
        for ks in compositions(k_total, m):
            for es in compositions(e_total, m):
                blocks = tuple(zip(ks, es))
                s = carry_s(blocks)
                lhs = 0
                f_sum, i_sum = 0, 1
                for k, e in blocks:
                    lhs += (
                        pow(2, f_sum, delta)
                        * pow(u, i_sum - 1, delta)
                        * ((pow(u, k, delta) - 1) % delta)
                    ) % delta
                    f_sum += e
                    i_sum += k
                lhs %= delta
                if (lhs == 0) != (s % delta == 0):
                    bad += 1
                want = (
                    s * pow(3, -(k_total - 1), delta) * ((u - 1) % delta)
                ) % delta
                if lhs != want:
                    bad += 1
                agree += 1
                checked += 1
                zero_cases += int(s % delta == 0)
        print(f"  m={m}: {checked} words checked", flush=True)
print()
print(f"congruence form matches the direct integer S on {agree} words, "
      f"mismatches={bad}; words with Delta | S: {zero_cases}")
print("RESULT", "PASS" if bad == 0 else "FAIL")
sys.exit(1 if bad else 0)
