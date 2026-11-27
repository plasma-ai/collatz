"""Three complete finite domains; no inference to all integers or all depths."""

from array import array

from .common import require, stopping


def smaller_start_census(log_n):
    limit = 1 << log_n
    tau = array('I', [0]) * limit
    hard, best, arg = 0, (0, 1), None
    for n in range(3, limit):
        if not n & 1:
            tau[n] = 1 + tau[n >> 1]
            continue
        sigma, x, runs = stopping(n)
        if x >= n:
            require(False, ('finite start descent cap exhausted', n))
        tau[n] = sigma + tau[x]
        if sigma <= n.bit_length() - 1 or n == 3:
            continue
        hard += 1
        h = n - (1 << (n.bit_length() - 1))
        if runs > 2 * tau[h]:
            require(False, ('physical B2 fails in the declared finite start range', n))
        if runs * best[1] > best[0] * tau[h]:
            best, arg = (runs, tau[h]), n
    require(hard > 0 and best == (15, 9) and arg == 27, 'finite-start budget census')
    if log_n == 24:
        require(hard == 367697, 'full finite-start hard-call count')
    return {'source_limit_exclusive': limit, 'hard_calls': hard, 'max_ratio': best}


def head_children_census(log_h):
    limit = 1 << log_h
    tau = array('I', [0]) * limit
    count, hard, max_bits = 0, 0, 0
    for h in range(3, limit):
        if not h & 1:
            tau[h] = 1 + tau[h >> 1]
            continue
        sigma_h, z, _ = stopping(h)
        if z >= h:
            require(False, ('finite head descent cap exhausted', h))
        tau[h] = sigma_h + tau[z]
        for b in range(h.bit_length(), sigma_h):
            n = (1 << b) + h
            count += 1
            max_bits = max(max_bits, b + 1)
            sigma, x, _ = stopping(n, 2 * tau[h])
            if x >= n:
                require(False, ('physical B2 fails in the declared head range', h, b))
            hard += sigma > b
    require(count > 0 and hard == count, 'finite head-child census')
    if log_h == 20:
        require((count, max_bits) == (415473, 183), 'full finite head-child domain')
    return {'head_limit_exclusive': limit, 'children': count, 'max_source_bits': max_bits}


def certificate_census(depth):
    # At t<=60 every inverse head is <=2**61, so unsigned 64-bit storage is exact.
    require(0 <= depth <= 60, 'exact compact-array domain')
    level = array('Q', [2])
    total, final_size = 0, 0
    for t in range(depth + 1):
        final_size = len(level)
        for h in level:
            if not h & 1:
                continue
            sigma_h, z, _ = stopping(h)
            if z >= h or sigma_h > t:
                require(False, ('inverse head certificate inconsistency', h, t))
            for b in range(h.bit_length(), sigma_h):
                n = (1 << b) + h
                _, x, _ = stopping(n, 2 * t)
                if x >= n:
                    require(False, ('physical B2 fails for a bounded-depth certificate', h, b, t))
                total += 1
        if t == depth:
            break
        nxt = array('Q')
        for y in level:
            nxt.append(2 * y)
            if y % 3 == 2:
                x = (2 * y - 1) // 3
                if x > 2:
                    nxt.append(x)
        level = nxt
    require(total > 0, 'finite complete certificate-tree census')
    if depth == 60:
        require((total, final_size) == (6890, 28067940), 'full inverse certificate domain')
    return {'maximum_head_clock': depth, 'eligible_children': total, 'last_level_size': final_size}
