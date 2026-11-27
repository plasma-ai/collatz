"""Complete source phases for cuts, paired exchanges, and nested coupling."""
from common import require

def run():
    from fractions import Fraction as Q
    from itertools import product
    from math import gcd, lcm
    from common import source, primitive, rho
    P = ((3,), ())
    QLOOP = ((3, 1), (0,))

    def join(*blocks):
        al = []
        rev = set()
        for word, flips in blocks:
            rev.update((len(al) + j for j in flips))
            al.extend(word)
        return (tuple(al), frozenset(rev))

    def data(block):
        al, _ = block
        n = len(al)
        a = sum(al)
        return (n, a, 2 ** a - 3 ** n, rho(al))

    def phases(block, H=2, force=1):
        al, rev = block
        word, signs, xs, ys, D, M = source(al, rev, H)
        vals = [Q(force * n, D * M) for n in xs + ys]
        return (word, signs, vals, D, M)

    def minimum_force(block, H=2):
        _, _, vals, _, _ = phases(block, H)
        return lcm(*(v.denominator for v in vals))

    def oriented(block, H=2, force=1):
        word, signs, vals, D, M = phases(block, H, force)
        t = len(signs)
        B = 2 ** H
        pairs = []
        for i, sign in enumerate(signs):
            x, y = (vals[i], vals[t + i])
            ll, ss = (x, y) if sign > 0 else (y, x)
            z = (ll + B * ss) / (B + 1)
            w = (ll - B * ss) / (B - 1)
            pairs.append((ll, ss, z, w))
        return (word, pairs, D, M)

    def signed_map(block):
        mul = Q(1)
        shift = Q(0)
        for i, e in enumerate(block[0]):
            eps = -1 if i in block[1] else 1
            mul = eps * 3 * mul / 2 ** e
            shift = eps * (3 * shift - 1) / 2 ** e
        return (mul, shift)
    for block in [P, QLOOP]:
        m, b = signed_map(block)
        require(m * Q(-1, 5) + b == Q(-1, 5), 'm * Q(-1, 5) + b == Q(-1, 5)')
    old = join(P, P, *[QLOOP] * 5)
    force = minimum_force(old)
    require(force == 30262465, 'force == 30262465')
    oldword, oldpairs, D, M = oriented(old, force=force)
    require(all((x.denominator == 1 for pair in oldpairs for x in pair[:2])), 'all((x.denominator == 1 for pair in oldpairs for x in pair[:2]))')
    kept = join(P, *[QLOOP] * 5)
    newword, newpairs, DK, MK = oriented(kept, force=force)
    gap = oldpairs[1][0] - oldpairs[0][0]
    require(gap.denominator == 1, 'gap.denominator == 1')
    require(DK == 2 ** 23 - 3 ** 11 == 8211461, 'DK == 2 ** 23 - 3 ** 11 == 8211461')
    require(gcd(DK, int(gap)) == 1, 'gcd(DK, int(gap)) == 1')
    require(all((x.denominator == DK for pair in newpairs for x in pair[:2])), 'all((x.denominator == DK for pair in newpairs for x in pair[:2]))')
    require(len(newword) < len(oldword) and primitive(newword), 'len(newword) < len(oldword) and primitive(newword)')
    require({pair[3] for pair in [oldpairs[0], oldpairs[1], newpairs[0]]} == {Q(-force, 5)}, '{pair[3] for pair in [oldpairs[0], oldpairs[1], newpairs[0]]} == {Q(-force, 5)}')
    print('deletion control:', {'forcing': force, 'old_odd_period': len(oldword), 'new_odd_period': len(newword), 'kept_D': DK, 'oriented_l_gap': int(gap), 'gap_gcd': gcd(DK, int(gap)), 'new_start': str(newpairs[0][0]), 'new_minimum_forcing': minimum_force(kept)})
    X = join(P, QLOOP)
    Y = join(QLOOP, P)
    nx, ax, DX, rX = data(X)
    ny, ay, DY, rY = data(Y)
    comm = rY - rX
    require((nx, ax, DX, comm) == (3, 7, 101, -48), '(nx, ax, DX, comm) == (3, 7, 101, -48)')
    require(signed_map(X) == signed_map(Y), 'signed_map(X) == signed_map(Y)')
    checks = 0
    proper = 0
    real_descents = 0
    loss = 0
    repairs = []
    for length in range(1, 10):
        for bits in product((0, 1), repeat=length):
            if sum(bits) % 2 != 1:
                continue
            V = join(*(QLOOP if b else P for b in bits))
            first = join(X, V, Y)
            second = join(Y, V, X)
            nv, av, DV, rV = data(V)
            n, a, DT, r1 = data(first)
            _, _, _, r2 = data(second)
            Dmid = 2 ** (ax + av) - 3 ** (nx + nv)
            require(r2 - r1 == -Dmid * comm, 'r2 - r1 == -Dmid * comm')
            require(gcd(DT, Dmid) == gcd(DX, Dmid), 'gcd(DT, Dmid) == gcd(DX, Dmid)')
            require(signed_map(first) == signed_map(second), 'signed_map(first) == signed_map(second)')
            f = minimum_force(first)
            w1, _, v1, _, _ = phases(first, force=f)
            w2, _, v2, _, _ = phases(second, force=f)
            require(all((x.denominator == 1 and x > 0 and int(x) % 2 for x in v1)), 'all((x.denominator == 1 and x > 0 and int(x) % 2 for x in v1))')
            transport = f * 5 * (r2 - r1) % DT == 0
            require(transport == all((x.denominator == 1 for x in v2)), 'transport == all((x.denominator == 1 for x in v2))')
            rotation = any((w2 == w1[j:] + w1[:j] for j in range(len(w1))))
            checks += 1
            if rotation:
                continue
            proper += 1
            descent = max(v2) < max(v1)
            real_descents += descent
            loss += not transport
            g = gcd(DT, r1)
            if transport and descent and (g > 1) and (len(repairs) < 5):
                repairs.append({'V': bits, 'D': DT, 'gcd_rho': g, 'forcing': f, 'old_max': str(max(v1)), 'new_max': str(max(v2)), 'primitive_old': primitive(w1), 'primitive_new': primitive(w2)})
    print('coupled-exchange identities:', checks, 'nonrotation cases:', proper, 'strict real descents:', real_descents, 'full-integrality failures:', loss)
    print('complete-conductor repairs in general-forcing controls:', repairs)
    count = 0
    passes = 0
    failures = 0
    for length in range(2, 9):
        for bits in product((0, 1), repeat=length):
            if sum(bits) % 2 != 1 or 0 not in bits:
                continue
            block = join(*(QLOOP if b else P for b in bits))
            f = minimum_force(block)
            _, pairs, _, _ = oriented(block, force=f)
            pos = 0
            for j, b in enumerate(bits):
                if b == 0:
                    seq = bits[j:] + bits[:j]
                    al = join(*(QLOOP if b else P for b in seq))
                    kk = join(*(QLOOP if b else P for b in seq[1:]))
                    _, pp, _, _ = oriented(al, force=f)
                    ww, qq, dd, _ = oriented(kk, force=f)
                    gap = pp[1][0] - pp[0][0]
                    require(gap.denominator == 1, 'gap.denominator == 1')
                    good = int(gap) % dd == 0
                    require(good == all((x.denominator == 1 for pair in qq for x in pair[:2])), 'good == all((x.denominator == 1 for pair in qq for x in pair[:2]))')
                    count += 1
                    passes += good
                    failures += not good
    print('deletion phase-gap equivalence:', count, 'passes:', passes, 'failures:', failures)
    from collections import deque
    ell = 101

    def modmap(block):
        m, b = signed_map(block)
        n, a, _, num = data(block)
        return (pow(3, n, ell) * pow(pow(2, a, ell), -1, ell) % ell, num * pow(pow(2, a, ell), -1, ell) % ell)
    mp, bp = modmap(P)
    mq, bq = modmap(QLOOP)
    mx, bx = modmap(X)
    my, by = modmap(Y)
    require(mx == my == 1, 'mx == my == 1')
    target = (1, (-bx - by) % ell, 1)
    start = (1, 0, 0)
    todo = deque([start])
    pred = {start: None}
    while todo and target not in pred:
        m, b, parity = todo.popleft()
        for bit, (u, v) in enumerate(((mp, bp), (mq, bq))):
            nxt = (u * m % ell, (u * b + v) % ell, parity ^ bit)
            if nxt not in pred:
                pred[nxt] = ((m, b, parity), bit)
                todo.append(nxt)
    require(target in pred, 'target in pred')
    bits = []
    state = target
    while pred[state] is not None:
        state, bit = pred[state]
        bits.append(bit)
    bits = tuple(reversed(bits))
    V = join(*(QLOOP if b else P for b in bits))
    first = join(X, V, Y)
    second = join(Y, V, X)
    n, a, DT, r1 = data(first)
    _, _, _, r2 = data(second)
    f = minimum_force(first)
    w1, _, v1, _, _ = phases(first, force=f)
    w2, _, v2, _, _ = phases(second, force=f)
    g = gcd(DT, r1)
    require(g == 101 and all((x.denominator == 1 and x > 0 and int(x) % 2 for x in v1 + v2)), 'g == 101 and all((x.denominator == 1 and x > 0 and int(x) % 2 for x in v1 + v2))')
    require(primitive(w1) and primitive(w2), 'primitive(w1) and primitive(w2)')
    require(not any((w2 == w1[j:] + w1[:j] for j in range(len(w1)))), 'not any((w2 == w1[j:] + w1[:j] for j in range(len(w1))))')
    require(max(v1) != max(v2), 'max(v1) != max(v2)')
    require(''.join('Q' if b else 'P' for b in bits) == 'PPPQPQQQQP', 'accepted middle word')
    require((n, a, DT, f) == (21, 49, 562939493068109, 27868291736045), 'accepted paired-source parameters')
    require((max(v1), max(v2)) == (93177679123849, 93154720872649), 'accepted paired-source maxima')
    require(DT // gcd(DT, f * 5) == 101, 'complete residual sum modulus at the stated forcing')
    print('nontrivial complete-conductor paired repair:', {'middle_word': ''.join(('Q' if b else 'P' for b in bits)), 'half_length': n, 'half_total': a, 'D': DT, 'gcd_rho': g, 'forcing': f, 'first_max': str(max(v1)), 'second_max': str(max(v2)), 'descent_direction': 'first to second' if max(v2) < max(v1) else 'second to first', 'finite_group_states': len(pred)})
    AA, BB = (X, Y)
    prodD = 1
    n0, a0, d0, r0 = data(X)
    base_difference = data(Y)[3] - r0
    nested = []
    for level in range(1, 8):
        nn, aa, dd, _ = data(AA)
        AA, BB = (join(AA, BB), join(BB, AA))
        prodD *= dd
        difference = data(BB)[3] - data(AA)[3]
        require(difference == (-1) ** level * base_difference * prodD, 'difference == (-1) ** level * base_difference * prodD')
        first = join(AA, X)
        second = join(BB, X)
        n, a, DT, rr = data(first)
        L = 2 ** level + 1
        require((n, a) == (n0 * L, a0 * L), '(n, a) == (n0 * L, a0 * L)')
        require(gcd(DT, prodD) <= abs(d0) * L, 'gcd(DT, prodD) <= abs(d0) * L')
        common = gcd(DT, rr, data(second)[3])
        require(common <= abs(base_difference * d0) * L, 'common <= abs(base_difference * d0) * L')
        require(signed_map(first) == signed_map(second), 'signed_map(first) == signed_map(second)')
        require(3 ** (n0 * (L - 1)) > 5 * abs(base_difference), '3 ** (n0 * (L - 1)) > 5 * abs(base_difference)')
        nested.append((level, L, common))
    print('nested coupling (level, block count, common sum gcd):', nested)
    require((checks, proper, real_descents, loss) == (511, 505, 400, 68), 'complete paired-exchange window')
    require((count, passes, failures) == (896, 0, 896), 'complete deletion window')
