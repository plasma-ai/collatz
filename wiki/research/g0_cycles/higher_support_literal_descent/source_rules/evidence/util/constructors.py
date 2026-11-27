"""Source-only finite constructors; no target list or cached success is read."""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product, permutations
from math import gcd

from literal import (check, phases, rank, primitive, canon, parity, carry,
                     exponent_word, shortcut_phases)

def target_boundaries(z, cuts, first):
    """Keep alternating proper nonempty arcs of this cyclic partition."""
    a = len(z)
    c = list(cuts[first:]) + [i + a for i in cuts[:first]]
    c.append(c[0] + a)
    arcs = [(c[j], c[j + 1]) for j in range(0, len(c) - 1, 2)]
    bits = tuple((z[i % a] for start, end in arcs for i in range(start, end)))
    return (bits, arcs)


def boundary_certificate(z, xs, arcs, m, b, qgoal):
    a = len(z)
    pieces = [tuple((z[i % a] for i in range(s, t))) for s, t in arcs]
    aa, kk = ([len(p) for p in pieces], [sum(p) for p in pieces])
    at, kt = (sum(aa), sum(kk))
    dt = 2 ** at - m ** kt
    coeff = [0] * a
    pref_a = 0
    for j, ((s, t), aj, kj) in enumerate(zip(arcs, aa, kk)):
        later_k = sum(kk[j + 1:])
        weight = 2 ** pref_a * m ** later_k
        coeff[s % a] -= weight * m ** kj
        coeff[t % a] += weight * 2 ** aj
        pref_a += aj
    root = sum((c * x for c, x in zip(coeff, xs))) / dt
    bits = sum(pieces, ())
    ys = shortcut_phases(bits, m, b)
    check(root == ys[0], 'actual source boundary root identity')
    check(qgoal % root.denominator == 0, 'full native boundary admission')
    y = root
    seams = []
    for p in pieces:
        old = y
        for bit in p:
            check(y.numerator % 2 == bit and y.denominator % 2, 'literal target parity')
            y = (m * y + b) / 2 if bit else y / 2
        check(2 ** len(p) * y == m ** sum(p) * old + b * carry(p, m), 'both block equations')
        seams.append(str(y))
    check(y == root, 'full literal closure')
    nz = [(i, c) for i, c in enumerate(coeff) if c]
    return dict(arcs=arcs, target_bits=''.join(map(str, bits)), target_D=str(dt), boundary_indices=[i for i, c in nz], boundary_coefficients=[str(c) for i, c in nz], boundary_phases=[str(xs[i]) for i, c in nz], root=str(root), block_end_values=seams)


def select_splice(name, w, m, b, qgoal, max_arcs=2):
    z = parity(w)
    xs = shortcut_phases(z, m, b)
    q = xs[0].denominator
    check(q % qgoal == 0, 'native requested grid')
    sr = rank(w, m, b)
    seen = set()
    records = []
    all_lower = {}
    for count in range(1, max_arcs + 1):
        candidates = positive = admitted = lower_new = 0
        for cuts in combinations(range(len(z)), 2 * count):
            for first in (0, 1):
                bits, arcs = target_boundaries(z, cuts, first)
                if not any(bits):
                    continue
                v = canon(exponent_word(bits))
                if v in seen:
                    continue
                seen.add(v)
                candidates += 1
                kt, at = (sum(bits), len(bits))
                dt = 2 ** at - m ** kt
                if b * dt <= 0:
                    continue
                positive += 1
                nt = carry(bits, m)
                modulus = abs(dt) // gcd(abs(dt), abs(b) * qgoal)
                if nt % modulus:
                    continue
                admitted += 1
                ys = phases(v, m, b)
                check(qgoal % ys[0].denominator == 0, 'carry and boundary admission agree')
                if len(primitive(v)) == 1 or rank(v, m, b) >= sr:
                    continue
                key = canon(primitive(v))
                if key in all_lower:
                    continue
                lower_new += 1
                cert = boundary_certificate(z, xs, arcs, m, b, qgoal)
                all_lower[key] = dict(word=v, primitive_word=key, primitive_K=len(key), A=sum(v), conductor=ys[0].denominator, maximum=str(max(ys)), phases=list(map(str, ys)), arcs_count=count, boundary_certificate=cert)
        records.append(dict(arcs=count, new_words=candidates, positive=positive, admitted=admitted, new_lower=lower_new))
    lower = sorted(all_lower.values(), key=lambda row: (row['primitive_K'], Fraction(row['maximum']), row['word']))
    result = dict(name=name, source=w, m=m, b=b, qgoal=qgoal, source_counts=[len(w), sum(w)], source_conductor=q, source_maximum=str(sr[1]), tested=records, lower_count=len(lower), lower=lower)
    return result


def select_paired(name, w, m, b, qgoal):
    z = parity(w)
    a, k = (len(z), sum(z))
    d = 2 ** a - m ** k
    modulus = abs(d) // gcd(abs(d), abs(b) * qgoal)
    sr = rank(w, m, b)
    seen = set()
    rows = {}
    new = admitted = identities = 0
    for cc in combinations(range(a), 6):
        for shift in range(3):
            cuts = list(cc[shift:]) + [i + a for i in cc[:shift]]
            ext = cuts + [cuts[0] + a]
            blocks = [tuple((z[i % a] for i in range(s, t))) for s, t in zip(ext, ext[1:])]
            source = sum(blocks, ())
            target = sum((blocks[j] for j in (1, 0, 2, 4, 3, 5)), ())
            v = canon(exponent_word(target))
            if v in seen:
                continue
            seen.add(v)
            new += 1
            old = carry(source, m)
            nt = carry(target, m)

            def local(p, q):
                return carry(q + p, m) - carry(p + q, m)
            delta1 = m ** sum((sum(x) for x in blocks[2:])) * local(blocks[0], blocks[1])
            delta2 = 2 ** sum((len(x) for x in blocks[:3])) * m ** sum(blocks[5]) * local(blocks[3], blocks[4])
            check(nt - old == delta1 + delta2, 'exact additive disjoint commutator law')
            identities += 1
            if nt % modulus:
                continue
            admitted += 1
            ys = phases(v, m, b)
            check(qgoal % ys[0].denominator == 0, 'full native target')
            if min(ys) <= 0 or len(primitive(v)) == 1 or rank(v, m, b) >= sr:
                continue
            rows[v] = dict(word=v, cuts=cuts, primitive_K=len(primitive(v)), maximum=str(max(ys)), modulus=modulus, source_carry_residue=old % modulus, delta1=str(delta1), delta2=str(delta2), separate_residues=[delta1 % modulus, delta2 % modulus], combined_residue=(old + delta1 + delta2) % modulus, phases=list(map(str, ys)))
    result = dict(name=name, new_words=new, identities=identities, admitted=admitted, lower=sorted(rows.values(), key=lambda r: (r['primitive_K'], Fraction(r['maximum']), r['word'])))
    return result


def select_guard(name, w, m, b, qgoal):
    z = parity(w)
    a, k = (len(z), sum(z))
    starts = [i for i in range(a) if z[i] != z[(i - 1) % a]]
    runs = []
    for pos, s in enumerate(starts):
        e = starts[(pos + 1) % len(starts)]
        if e <= s:
            e += a
        runs.append((z[s], tuple((i % a for i in range(s, e)))))
    seen = set()
    accepted = {}
    candidates = guarded = 0
    for (bit1, ones), (bit0, zeros) in product(runs, runs):
        if bit1 != 1 or bit0 != 0:
            continue
        for r in range(1, len(ones) + 1):
            for s in range(len(zeros) + 1):
                kt, at = (k - r, a - r - s)
                if kt <= 0:
                    continue
                dt = 2 ** at - m ** kt
                if b * dt <= 0:
                    continue
                candidates += 1
                mod = abs(dt)
                linear = m ** r - 2 ** r
                forcing = b * linear // (m - 2)
                if linear % mod or forcing % mod or (2 ** s - 1) % mod:
                    continue
                guarded += 1
                deleted = set(ones[:r] + zeros[:s])
                bits = tuple((z[i] for i in range(a) if i not in deleted))
                v = canon(exponent_word(bits))
                if v in seen:
                    continue
                seen.add(v)
                ys = phases(v, m, b)
                sx = phases(w, m, b)
                check(sx[0].denominator % ys[0].denominator == 0, 'guard proves native transfer')
                if qgoal % ys[0].denominator or len(primitive(v)) == 1 or rank(v, m, b) >= rank(w, m, b):
                    continue
                accepted[v] = dict(word=v, removed_ones=r, removed_zeros=s, source_run_starts=[ones[0], zeros[0]], target_D=str(dt), conductor=ys[0].denominator, maximum=str(max(ys)))
    result = dict(name=name, source_counts=[k, a], source_gcd=gcd(k, a), candidates=candidates, guarded=guarded, lower=list(accepted.values()))
    return result


def assignments(groups, desired):
    items = sorted(groups.items(), key=lambda pair: -len(pair[1]))
    weights = [len(positions) for _, positions in items]
    masks = [sum((1 << i for i in positions)) for _, positions in items]
    suffix = [0] * (len(items) + 1)
    for i in range(len(items) - 1, -1, -1):
        suffix[i] = suffix[i + 1] + weights[i]

    def rec(i, remaining, mask):
        if remaining < 0 or remaining > suffix[i]:
            return
        if i == len(items):
            yield mask
            return
        yield from rec(i + 1, remaining, mask)
        yield from rec(i + 1, remaining - weights[i], mask | masks[i])
    yield from rec(0, desired, 0)


def select_code(name, w, m, b, qgoal, cap):
    z = parity(w)
    k, a = (len(w), sum(w))
    sx = phases(w, m, b)
    check(qgoal > 0 and sx[0].denominator % qgoal == 0, 'native goal')
    d = abs(2 ** a - m ** k)
    modulus = d // gcd(d, abs(b) * qgoal)
    rows = []
    pows = [m ** j for j in range(k)]
    for width in range(1, min(cap, a) + 1):
        groups = defaultdict(list)
        for i in range(a):
            pattern = tuple((z[(i + j) % a] for j in range(width)))
            groups[pattern].append(i)
        total = admitted = 0
        accepted = {}
        for mask in assignments(groups, k):
            total += 1
            n = 0
            rem = mask
            j = k - 1
            while rem:
                low = rem & -rem
                n += low * pows[j]
                rem -= low
                j -= 1
            if n % modulus:
                continue
            admitted += 1
            bits = tuple((mask >> i & 1 for i in range(a)))
            v = canon(exponent_word(bits))
            if len(primitive(v)) == 1 or rank(v, m, b) >= rank(w, m, b):
                continue
            ys = phases(v, m, b)
            if min(ys) <= 0:
                continue
            check(qgoal % ys[0].denominator == 0, 'full native target')
            accepted[v] = dict(word=v, conductor=ys[0].denominator, primitive_period=len(primitive(v)), maximum=str(max(ys)), aligned_bits=''.join(map(str, bits)))
        row = dict(width=width, observed_patterns=len(groups), assignments=total, admitted=admitted, lower_classes=len(accepted), targets=list(accepted.values()))
        rows.append(row)
        if accepted:
            break
    return dict(name=name, source=w, m=m, b=b, requested_conductor=qgoal, modulus=modulus, window_cap=cap, rows=rows)


def select_samples(name, w, m, b, qgoal):
    z = parity(w)
    a = len(z)
    sx = phases(w, m, b)
    check(sx[0].denominator % qgoal == 0, 'requested native conductor')
    seen = set()
    positive = native = 0
    lower = {}
    for step in range(1, a):
        d = gcd(step, a)
        for start in range(d):
            bits = tuple((z[(start + step * j) % a] for j in range(a // d)))
            if not any(bits):
                continue
            v = canon(exponent_word(bits))
            if v in seen:
                continue
            seen.add(v)
            ys = phases(v, m, b)
            if min(ys) <= 0:
                continue
            positive += 1
            if qgoal % ys[0].denominator:
                continue
            native += 1
            if len(primitive(v)) == 1 or rank(v, m, b) >= rank(w, m, b):
                continue
            lower[v] = dict(word=v, step=step, start=start, source_counts=[len(w), sum(w)], target_counts=[len(v), sum(v)], conductor=ys[0].denominator, primitive_period=len(primitive(v)), maximum=str(max(ys)), phases=list(map(str, ys)))
    row = dict(name=name, source=w, m=m, b=b, qgoal=qgoal, distinct_words=len(seen), positive=positive, native=native, lower=list(lower.values()))
    return row


def select_circuits(name, w, m, b, qgoal, support, radius):
    a, k = (sum(w), len(w))
    prefix = [sum(w[:j]) for j in range(k)]
    modulus = abs(2 ** a - m ** k) // gcd(abs(2 ** a - m ** k), abs(b) * qgoal)
    source_rank = rank(w, m, b)
    rows = []
    for size in range(1, support + 1):
        count = admitted = 0
        lower = {}
        for inds in combinations(range(1, k), size):
            for deltas in product([x for x in range(-radius, radius + 1) if x], repeat=size):
                s = prefix.copy()
                for i, d in zip(inds, deltas):
                    s[i] += d
                if not all((x < y for x, y in zip(s, s[1:] + [a]))):
                    continue
                count += 1
                n = sum((m ** (k - 1 - j) * 2 ** sj for j, sj in enumerate(s)))
                if n % modulus:
                    continue
                admitted += 1
                v = tuple((y - x for x, y in zip(s, s[1:] + [a])))
                ys = phases(v, m, b)
                if min(ys) <= 0 or len(primitive(v)) == 1 or rank(v, m, b) >= source_rank:
                    continue
                check(qgoal % ys[0].denominator == 0, 'circuit native closure')
                lower[canon(v)] = dict(word=v, indices=inds, deltas=deltas, conductor=ys[0].denominator, maximum=str(max(ys)))
        row = dict(support=size, valid=count, admitted=admitted, lower=list(lower.values()))
        rows.append(row)
        if lower:
            break
    result = dict(name=name, source=w, m=m, b=b, qgoal=qgoal, radius=radius, rows=rows)
    return result


def select_blocks(name, w, m, b, qgoal, max_blocks=4):
    z = parity(w)
    a, k = (len(z), sum(z))
    d = 2 ** a - m ** k
    modulus = abs(d) // gcd(abs(d), abs(b) * qgoal)
    sx = shortcut_phases(z, m, b)
    sr = rank(w, m, b)
    seen = {canon(w)}
    records = []
    lower = {}
    for size in range(3, max_blocks + 1):
        new = admitted = nl = 0
        for cuts in combinations(range(a), size):
            ext = list(cuts) + [cuts[0] + a]
            blocks = [tuple((z[t % a] for t in range(s, e))) for s, e in zip(ext, ext[1:])]
            for tail in permutations(range(1, size)):
                order = (0,) + tail
                if order == tuple(range(size)):
                    continue
                target = sum((blocks[j] for j in order), ())
                v = canon(exponent_word(target))
                if v in seen:
                    continue
                seen.add(v)
                new += 1
                nt = carry(target, m)
                if nt % modulus:
                    continue
                admitted += 1
                ys = phases(v, m, b)
                check(qgoal % ys[0].denominator == 0, 'full all-prime admission')
                if min(ys) <= 0 or len(primitive(v)) == 1 or rank(v, m, b) >= sr:
                    continue
                nl += 1
                coeff = [0] * a
                prev_a = 0
                for pos, j in enumerate(order):
                    block = blocks[j]
                    later_k = sum((sum(blocks[h]) for h in order[pos + 1:]))
                    weight = 2 ** prev_a * m ** later_k
                    coeff[ext[j] % a] -= weight * m ** sum(block)
                    coeff[ext[j + 1] % a] += weight * 2 ** len(block)
                    prev_a += len(block)
                root = sum((c * x for c, x in zip(coeff, sx))) / d
                ty = shortcut_phases(target, m, b)
                check(root == ty[0], 'source boundary root and seam')
                inds = [i for i, c in enumerate(coeff) if c]
                lower[v] = dict(word=v, blocks=size, cuts=cuts, order=order, root=str(root), maximum=str(max(ys)), primitive_K=len(primitive(v)), boundary_indices=inds, boundary_phases=[str(sx[i]) for i in inds], boundary_coefficients=[str(coeff[i]) for i in inds], denominator=str(d))
        records.append(dict(blocks=size, new_words=new, admitted=admitted, new_lower=nl))
    rows = sorted(lower.values(), key=lambda r: (r['primitive_K'], Fraction(r['maximum']), r['word']))
    result = dict(name=name, source=w, m=m, b=b, qgoal=qgoal, tests=records, lower_count=len(rows), lower=rows)
    return result
