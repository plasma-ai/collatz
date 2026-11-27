"""Exact minimum-rooted interval cover, including the zero-return endpoint.

The tree is exhaustive through the requested block depth at all ordinary
heights. It is a finite first test, not an induction closing every depth.
"""

BLOCKS = ((2, 4, 0, 0), (3, 5, 1, 13), (4, 6, 5, 11))
INV3 = [pow(pow(3, k, 64), -1, 64) for k in range(16)]


def first_lift(residue, modulus, lower):
    return residue + max(0, (lower - residue + modulus - 1) // modulus) * modulus


def run(depth, keep_records=False):
    counts = [0] * (depth + 1)
    returns = [0] * (depth + 1)
    best = {}
    strong_failures = []
    zero_returns = []
    terminal = 0
    records = {}

    def visit(word, k, P, Q, tau, residue, upper, expansions):
        nonlocal terminal
        n = len(word)
        counts[n] += 1
        # The root cylinder and every earlier strict minimum inequality.
        least = first_lift(residue, P, 11)
        if upper is not None and least > upper:
            raise ValueError('an empty cylinder reached the recursion')
        if Q < P:
            D = P - Q
            first = first_lift(residue, P, max(11, (tau + D - 1) // D))
            if upper is None or first <= upper:
                endpoint = (Q * first + tau) // P
                if endpoint > first:
                    raise ValueError('return interval includes an expansion')
                returns[n] += 1
                row = {'word': word, 'start': first, 'endpoint': endpoint,
                       'expansions': expansions, 'mass': P.bit_length() - 1,
                       'rows': k, 'upper': upper}
                if keep_records:
                    records[word] = (first, endpoint, upper)
                if expansions not in best or first < best[expansions]['start']:
                    best[expansions] = row
                if 64**expansions > 17 * first + 5:
                    if len(strong_failures) < 12:
                        strong_failures.append(row)
                if 2**expansions > (17 * first + 5)**2:
                    raise ValueError(('ERB counterexample', row))
                if endpoint == first:
                    zero_returns.append(row)
            # Continuing means the present endpoint is STRICTLY above root.
            new_upper = (tau - 1) // D
            upper = new_upper if upper is None else min(upper, new_upper)
            if least > upper:
                terminal += 1
                return
        if n == depth:
            return
        endpoint = (Q * residue + tau) // P
        for label, (kk, aa, tt, cc) in enumerate(BLOCKS):
            lift_digit = ((cc - endpoint) * INV3[k % 16]) % (2**aa)
            rr = residue + P * lift_digit
            PP = P * 2**aa
            root = first_lift(rr, PP, 11)
            if upper is not None and root > upper:
                continue
            visit(word + str(label), k + kk, PP, Q * 3**kk,
                  tau * 3**kk + P * tt, rr, upper,
                  expansions + (label == 2))

    # A nontrivial first-return excursion rooted at a minimum begins B2.
    visit('2', 4, 64, 81, 5, 11, None, 1)
    data = {'depth': depth, 'nodes_by_depth': counts,
            'return_words_by_depth': returns, 'closed_branches': terminal,
            'minimum_return_by_expansions': best,
            'strong_64_power_failures': strong_failures,
            'zero_returns': zero_returns}
    if keep_records:
        data['records'] = records
    return data
