"""Exact minimum-peak inverse and grand-orbit selectors. Successful paths and lower-peak closed sets are checked afresh. Completeness is conditional on existence; safeguards never certify absence."""
from fractions import Fraction
import heapq
from math import lcm

def step(x, q=3, c=1):
    return (q * x + c) // 2 if x & 1 else x // 2

def source(n, t, q=3, c=1):
    xs = [n]
    carry, odds = (0, 0)
    for i in range(t):
        if xs[-1] & 1:
            carry = q * carry + c * 2 ** i
            odds += 1
        xs.append(step(xs[-1], q, c))
    if not 2 ** t * xs[-1] == q ** odds * n + carry:
        raise AssertionError('2 ** t * xs[-1] == q ** odds * n + carry')
    return (xs, carry, odds)

def predecessors(y, q, c):
    yield (2 * y, 0)
    if (2 * y - c) % q == 0:
        z = (2 * y - c) // q
        if z > 0:
            if not (z & 1 and step(z, q, c) == y):
                raise AssertionError('z & 1 and step(z, q, c) == y')
            yield (z, 1)

def certificate(n, t, q, c, reverse_values):
    xs, C, O = source(n, t, q, c)
    if not reverse_values[0] == xs[-1]:
        raise AssertionError('reverse_values[0] == xs[-1]')
    vals = list(reversed(reverse_values))
    m = vals[0]
    bits = []
    d = 0
    for i, y in enumerate(vals[:-1]):
        if not step(y, q, c) == vals[i + 1]:
            raise AssertionError('step(y, q, c) == vals[i + 1]')
        bit = y & 1
        bits.append(str(bit))
        if bit:
            d = q * d + c * 2 ** i
    word = ''.join(bits)
    L, A = (len(word), word.count('1'))
    if not q ** A * m + d == 2 ** L * xs[-1]:
        raise AssertionError('q ** A * m + d == 2 ** L * xs[-1]')
    if not 0 < m < n:
        raise AssertionError('0 < m < n')
    alpha, beta = (Fraction(q ** O, 2 ** t), Fraction(C, 2 ** t))
    guards = []
    seen_odds = 0
    for j, (y, z) in enumerate(zip(reverse_values, reverse_values[1:]), 1):
        if z == 2 * y:
            alpha, beta = (2 * alpha, 2 * beta)
        else:
            if not ((2 * y - c) % q == 0 and z == (2 * y - c) // q):
                raise AssertionError('(2 * y - c) % q == 0 and z == (2 * y - c) // q')
            alpha, beta = (2 * alpha / q, (2 * beta - c) / q)
            seen_odds += 1
            den = lcm(alpha.denominator, beta.denominator)
            if not den % alpha.denominator == den % beta.denominator == 0:
                raise AssertionError('den % alpha.denominator == den % beta.denominator == 0')
            aa, bb = (int(alpha * den), int(beta * den))
            if not (aa * n + bb) % den == 0:
                raise AssertionError('(aa * n + bb) % den == 0')
            guards.append(dict(clock=j, before=y, after=z, inverse_odds=seen_odds, alpha=str(alpha), beta=str(beta), modulus=den, numerator_coefficient=aa, numerator_constant=bb, actual_remainder=(aa * n + bb) % den))
        if not alpha * n + beta == z:
            raise AssertionError('alpha * n + beta == z')
    if not alpha * n + beta == m:
        raise AssertionError('alpha * n + beta == m')
    return dict(n=n, t=t, q=q, c=c, r=xs[-1], m=m, L=L, A=A, extra=A - O, word=word, source_values=xs, output_values=vals, peak=max(vals), slope=str(alpha), offset=str(beta), price=str(Fraction(m, n)), guards=guards)

def select(n, t, q=3, c=1, peak_limit=None):
    """Dijkstra for the largest integer visited on a reverse path.

    Below n, return immediately. A nonpaid q-multiple can be pruned: its
    entire inverse tree consists of doublings. This cannot remove payment.
    No restriction on the first fork is imposed in this complete selector.
    """
    xs, _, _ = source(n, t, q, c)
    r = xs[-1]
    if peak_limit is not None and peak_limit < r:
        return dict(status='finite_peak_exhausted', settled=0, discovered=0, peak_limit=peak_limit)
    queue = [(r, r)]
    best = {r: r}
    parent = {r: None}
    settled = set()
    while queue:
        peak, y = heapq.heappop(queue)
        if y in settled or peak != best[y]:
            continue
        settled.add(y)
        if 0 < y < n:
            path = [y]
            while parent[path[-1]] is not None:
                path.append(parent[path[-1]])
            cert = certificate(n, t, q, c, list(reversed(path)))
            if not cert['peak'] == peak:
                raise AssertionError("cert['peak'] == peak")
            return dict(status='paid', settled=len(settled), discovered=len(best), certificate=cert)
        if len(settled) > 1000000:
            raise RuntimeError('execution safeguard, no mathematical verdict')
        if y % q == 0:
            continue
        for z, _ in predecessors(y, q, c):
            new_peak = max(peak, z)
            if peak_limit is not None and new_peak > peak_limit:
                continue
            if new_peak < best.get(z, new_peak + 1):
                best[z] = new_peak
                parent[z] = y
                heapq.heappush(queue, (new_peak, z))
    if peak_limit is not None:
        if not all((n <= y <= peak_limit for y in settled)):
            raise AssertionError('all((n <= y <= peak_limit for y in settled))')
        for y in settled:
            if y % q:
                if not all((z > peak_limit or z in settled for z, _ in predecessors(y, q, c))):
                    raise AssertionError('all((z > peak_limit or z in settled for z, _ in predecessors(y, q, c)))')
    return dict(status='finite_peak_exhausted' if peak_limit is not None else 'entire_pruned_tree_exhausted', settled=len(settled), discovered=len(best), peak_limit=peak_limit)

def greedy(n, t, q=3, c=1, first_other=False):
    xs, _, _ = source(n, t, q, c)
    y = xs[-1]
    path = [y]
    seen = {y}
    if first_other:
        if not t > 0:
            raise AssertionError('t > 0')
        options = [z for z, _ in predecessors(y, q, c) if z != xs[-2]]
        if not options:
            return dict(status='no_other_predecessor', values=path)
        if not len(options) == 1:
            raise AssertionError('len(options) == 1')
        y = options[0]
        path.append(y)
        seen.add(y)
    for _ in range(1000):
        if y < n:
            return dict(status='paid', certificate=certificate(n, t, q, c, path))
        if y % q == 0:
            return dict(status='q_multiple_leaf', values=path)
        if (2 * y - c) % q == 0 and (2 * y - c) // q > 0:
            z = (2 * y - c) // q
        else:
            z = 2 * y
        path.append(z)
        if z in seen:
            return dict(status='cycle', values=path)
        seen.add(z)
        y = z
    return dict(status='censored_after_1000', values=path)

def complete_orbit(n, q, c):
    seen = set()
    x = n
    for _ in range(100000):
        if x in seen:
            return seen
        seen.add(x)
        x = step(x, q, c)
    raise RuntimeError('control orbit did not close')

def select_component(n, q=3, c=1, peak_limit=None):
    """Search actual joining positions and mixed inverse paths together.

    Every live integer y has an exact label (L,t) meaning T^L(y)=T^t(n).
    All source and output prefixes in that label stay below its peak cost.
    """
    if peak_limit is not None and peak_limit < n:
        return dict(status='finite_peak_exhausted', settled=0, peak_limit=peak_limit)
    queue = [(n, n)]
    best, labels, settled = ({n: n}, {n: (0, 0)}, set())
    while queue:
        peak, y = heapq.heappop(queue)
        if y in settled or best[y] != peak:
            continue
        settled.add(y)
        L, t = labels[y]
        if y < n:
            vals = [y]
            for _ in range(L):
                vals.append(step(vals[-1], q, c))
            cert = certificate(n, t, q, c, list(reversed(vals)))
            if not max(cert['source_values'] + cert['output_values']) == peak:
                raise AssertionError("max(cert['source_values'] + cert['output_values']) == peak")
            return dict(status='paid', settled=len(settled), discovered=len(best), joint_peak=peak, certificate=cert)
        if len(settled) > 1000000:
            raise RuntimeError('component execution safeguard, no verdict')
        nxt = [(step(y, q, c), (L - 1, t) if L else (0, t + 1))]
        nxt += [(z, (L + 1, t)) for z, _ in predecessors(y, q, c)]
        for z, label in nxt:
            new_peak = max(peak, z)
            if peak_limit is not None and new_peak > peak_limit:
                continue
            if new_peak < best.get(z, new_peak + 1):
                best[z], labels[z] = (new_peak, label)
                heapq.heappush(queue, (new_peak, z))
    if peak_limit is not None:
        if not all((n <= y <= peak_limit for y in settled)):
            raise AssertionError('all((n <= y <= peak_limit for y in settled))')
        for y in settled:
            adjacent = [step(y, q, c)] + [z for z, _ in predecessors(y, q, c)]
            if not all((z > peak_limit or z in settled for z in adjacent)):
                raise AssertionError('all((z > peak_limit or z in settled for z in adjacent))')
    return dict(status='finite_peak_exhausted' if peak_limit is not None else 'entire_component_exhausted', settled=len(settled), peak_limit=peak_limit)

def checks():
    successful = []
    for n, t in [(10459, 0), (247131, 4), (263259, 8)]:
        record = dict(n=n, t=t, selection=select(n, t), greedy=greedy(n, t))
        if t:
            record['greedy_other_fork'] = greedy(n, t, first_other=True)
        cert = record['selection']['certificate']
        audit = select(n, t, peak_limit=cert['peak'] - 1)
        if not audit['status'] == 'finite_peak_exhausted':
            raise AssertionError("audit['status'] == 'finite_peak_exhausted'")
        record['lower_peak_audit'] = audit
        successful.append(record)
    whole_source = []
    for n in (27, 10459, 247131, 263259, 77671):
        record = select_component(n)
        cert = record['certificate']
        audit = select_component(n, peak_limit=record['joint_peak'] - 1)
        if not audit['status'] == 'finite_peak_exhausted':
            raise AssertionError("audit['status'] == 'finite_peak_exhausted'")
        record['lower_peak_audit'] = audit
        whole_source.append(record)
    controls = []
    for q, c, n in [(3, -1, 5), (3, -1, 17), (5, 1, 5)]:
        own = complete_orbit(n, q, c)
        smaller = set().union(*(complete_orbit(m, q, c) for m in range(1, n)))
        if not own.isdisjoint(smaller):
            raise AssertionError('own.isdisjoint(smaller)')
        rows = []
        for t in range(len(own)):
            r = source(n, t, q, c)[0][-1]
            trial = select(n, t, q, c, peak_limit=32 * max(own))
            if not trial['status'] == 'finite_peak_exhausted':
                raise AssertionError("trial['status'] == 'finite_peak_exhausted'")
            rows.append(dict(t=t, r=r, selection=trial, greedy=greedy(n, t, q, c)['status']))
        component = select_component(n, q, c, peak_limit=32 * max(own))
        if not component['status'] == 'finite_peak_exhausted':
            raise AssertionError("component['status'] == 'finite_peak_exhausted'")
        controls.append(dict(q=q, c=c, n=n, complete_orbit_vertices=sorted(own), complete_smaller_union=sorted(smaller), rows=rows, component=component, all_length_nonpayment='complete smaller orbit union'))
    result = dict(successful=successful, whole_source=whole_source, controls=controls)
    return result
