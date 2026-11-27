"""Exact nonnegative cluster factorization, identity-reader loops and actual rational-tail window counts."""
from checking import require, OUTPUT
from fractions import Fraction
from itertools import combinations_with_replacement, product
import json
from math import lcm
from pathlib import Path
import sys
import numpy as np
from reader_checks import make_tail
from group_words import compose, gen_group

def permutation(p):
    a = np.zeros((len(p), len(p)), dtype=np.int64)
    a[np.arange(len(p)), p] = 1
    return a

def small():
    es, aa = ([], [])
    for b in (0, 1):
        e = np.zeros((2, 4), dtype=np.int64)
        a = np.zeros((4, 2), dtype=np.int64)
        for q in (0, 1):
            e[q, 2 * q + b] = 1
            for old in (0, 1):
                a[2 * q + old, (q + old * b) % 2] = 1
        es.append(e)
        aa.append(a)
    rees = [aa[b] @ es[b] for b in (0, 1)]
    ps = [permutation(p) for p in ((1, 0, 2), (1, 2, 0))]
    flip = permutation((1, 0))
    dims, reduced = ([4, 3, 4], [2, 3, 2])
    diag = [rees, ps, rees]
    blocks = []
    for b in (0, 1):
        bb = {}
        for i in range(3):
            bb[i, i] = diag[i][b]
            for j in range(i + 1, 3):
                bb[i, j] = np.array([[(r + 2 * c + b + i + j) % 3 for c in range(dims[j])] for r in range(dims[i])], dtype=np.int64)
        blocks.append(bb)

    def injection(i, last):
        return np.eye(3, dtype=np.int64) if i == 1 else es[last]

    def exitmap(i, bit):
        return ps[bit] if i == 1 else aa[bit]
    checks, words, positive_cluster2 = (0, 0, 0)
    for n in range(1, 9):
        for rest in product((0, 1), repeat=n - 1):
            bits = (1,) + rest
            words += 1
            gp, hp, prev = ([np.eye(3, dtype=np.int64)], [0], 0)
            for bit in bits:
                gp.append(gp[-1] @ ps[bit])
                hp.append(hp[-1] ^ prev * bit)
                prev = bit

            def qmat(i, t):
                if i == 1:
                    return gp[t]
                return flip if hp[t] else np.eye(2, dtype=np.int64)
            full = np.eye(sum(dims), dtype=np.int64)
            for bit in bits:
                full = full @ np.block([[blocks[bit][i, j] if i <= j else np.zeros((dims[i], dims[j]), dtype=np.int64) for j in range(3)] for i in range(3)])
            reconstructed = np.zeros_like(full)
            offsets = [0, 4, 7, 11]
            for states in combinations_with_replacement(range(3), n + 1):
                i, j = (states[0], states[-1])
                direct = np.eye(dims[i], dtype=np.int64)
                diagonal_positions = []
                for t, bit in enumerate(bits):
                    direct = direct @ blocks[bit][states[t], states[t + 1]]
                    if states[t] == states[t + 1]:
                        diagonal_positions.append(t)
                if not diagonal_positions:
                    grouped = direct
                else:
                    first, last = (diagonal_positions[0], diagonal_positions[-1])
                    entering = np.eye(dims[i], dtype=np.int64)
                    for t in range(first):
                        entering = entering @ blocks[bits[t]][states[t], states[t + 1]]
                    b0 = states[first]
                    entering = entering @ exitmap(b0, bits[first])
                    grouped = entering @ qmat(b0, first + 1).T
                    t = first + 1
                    while t <= last:
                        if states[t] == states[t + 1]:
                            t += 1
                            continue
                        start, old_block = (t, states[t])
                        local = injection(old_block, bits[t - 1])
                        while states[t] != states[t + 1]:
                            local = local @ blocks[bits[t]][states[t], states[t + 1]]
                            t += 1
                        new_block = states[t]
                        local = local @ exitmap(new_block, bits[t])
                        if t - start == 2 and np.any(local):
                            positive_cluster2 += 1
                        kernel = qmat(old_block, start) @ local @ qmat(new_block, t + 1).T
                        require(np.all(kernel >= 0), 'np.all(kernel >= 0)')
                        grouped = grouped @ kernel
                        t += 1
                    end_block = states[last + 1]
                    grouped = grouped @ qmat(end_block, last + 1) @ injection(end_block, bits[last])
                    for t in range(last + 1, n):
                        grouped = grouped @ blocks[bits[t]][states[t], states[t + 1]]
                    require(np.array_equal(grouped, direct), (bits, states))
                reconstructed[offsets[i]:offsets[i + 1], offsets[j]:offsets[j + 1]] += grouped
                checks += 1
            require(np.array_equal(reconstructed, full), bits)
    loop_checks = []
    a0, a1 = (tuple((2 * x % 9 for x in range(9))), tuple(((2 * x + 1) % 9 for x in range(9))))
    pairs = [((1, 0), (1, 0)), ((1, 0, 2), (1, 2, 0)), ((1, 0, 2, 3), (1, 2, 3, 0)), (a0, a1), ((1, 0, 2) + tuple((3 + x for x in a0)), (1, 2, 0) + tuple((3 + x for x in a1)))]
    for gens in pairs:
        identity = tuple(range(len(gens[0])))
        orders = []
        for gen in gens:
            cur, order = (gen, 1)
            while cur != identity:
                cur, order = (compose(cur, gen), order + 1)
            orders.append(order)
        loops = [(0,) * orders[0], ((0,) * orders[0] + (1,) * orders[1]) * 2]
        for last, loop in enumerate(loops):
            g, h, previous = (identity, 0, 0)
            rmat = np.eye(4, dtype=np.int64)
            for bit in loop:
                g, h = (compose(g, gens[bit]), h ^ previous * bit)
                previous = bit
                rmat = rmat @ rees[bit]
            require(g == identity and h == 0 and (loop[0] == 0) and (loop[-1] == last), 'g == identity and h == 0 and (loop[0] == 0) and (loop[-1] == last)')
            for q in (0, 1):
                require(rmat[2 * q + last, 2 * q + last] == 1, 'rmat[2 * q + last, 2 * q + last] == 1')
        loop_checks.append(dict(degree=len(identity), orders=orders, loop_lengths=[len(w) for w in loops]))
    return dict(canonical_words=words, path_factor_checks=checks, positive_length2_clusters=positive_cluster2, full_product_checks=words, all_nonnegative=True, identity_loop_checks=loop_checks)

def windows(K, maximum=10):
    period = {6: 545746, 8: 13485010}[K]
    word, _ = make_tail(K, period)
    elems, idx = gen_group([(1, 0, 2), (1, 2, 0)])
    mul = np.array([[idx[compose(x, y)] for y in elems] for x in elems], dtype=np.uint8)
    pref = np.array([idx[1, 0, 2], idx[1, 2, 0]], dtype=np.uint8)[word]
    shift = 1
    while shift < period:
        nxt = pref.copy()
        nxt[shift:] = mul[pref[:-shift], pref[shift:]]
        pref = nxt
        shift *= 2
    pi = int(pref[-1])
    order, state = (1, pi)
    while state:
        state = int(mul[state, pi])
        order += 1
    group = np.empty_like(pref)
    group[0], group[1:] = (0, pref[:-1])
    previous = np.roll(word, 1)
    phases = (np.cumsum(previous * word, dtype=np.int64) & 1).astype(np.uint8)
    twist = int(phases[-1])
    before = np.empty_like(phases)
    before[0], before[1:] = (0, phases[:-1])
    cycles = lcm(order, 2 if twist else 1)
    total = period * cycles
    lower, m = (Fraction(5151, 250), 20) if K == 6 else (Fraction(26944, 1000), 26)
    upper = Fraction(5152, 250) if K == 6 else Fraction(26945, 1000)
    exponent = 13 if K == 6 else 17
    require(3 ** (exponent * lower.denominator) > 2 ** lower.numerator, '3 ** (exponent * lower.denominator) > 2 ** lower.numerator')
    require(3 ** (exponent * upper.denominator) < 2 ** upper.numerator, '3 ** (exponent * upper.denominator) < 2 ** upper.numerator')
    window = np.zeros(period, dtype=np.uint32)
    results = []
    for ell in range(1, maximum + 1):
        window = 2 * window + np.roll(word, -(ell - 1))
        alphabet = 24 * 2 ** ell
        counts = np.zeros(alphabet, dtype=np.int64)
        state, phase = (0, 0)
        for _ in range(cycles):
            context = (mul[state, group].astype(np.uint32) * 2 + (before ^ phase)) * 2 + previous
            codes = 2 ** ell * context + window
            counts += np.bincount(codes, minlength=alphabet)
            state, phase = (int(mul[state, pi]), phase ^ twist)
        require(state == phase == 0, 'state == phase == 0')
        require(int(counts.sum()) == total, 'int(counts.sum()) == total')
        margin = lower / alphabet - m * Fraction(int(counts.max()), total)
        margin_upper = upper / alphabet - m * Fraction(int(counts.max()), total)
        maxcode = int(counts.argmax())
        context, w = divmod(maxcode, 2 ** ell)
        context, previous_bit = divmod(context, 2)
        group_state, phase_state = divmod(context, 2)
        result = dict(ell=ell, alphabet=alphabet, maximum=int(counts.max()), minimum=int(counts.min()), margin_lower=str(margin), margin_upper=str(margin_upper), bracket_holds=margin > 0, bracket_refuted=margin_upper < 0, maximum_label=dict(group=group_state, phase=phase_state, previous=previous_bit, word=f'{w:0{ell}b}'))
        results.append(result)
        print(json.dumps(result), flush=True)
        (OUTPUT / f'window_counts_K{K}_ell{ell}.json').write_text(json.dumps(counts.tolist()) + '\n')
    return dict(K=K, joint_period=total, log_lower=str(lower), m=m, windows=results)
