"""Exact source-height acceptance with bounded nonunit tail count.
Complete finite queries retain the original positive source and every inverse cost."""
from __future__ import annotations
from .checks import require as check
from collections import deque
from fractions import Fraction
from . import word_carry as carry

def v2(x):
    check(x > 0, 'x > 0')
    return (x & -x).bit_length() - 1

def all_one_candidates(n):
    """All (s,K,r) allowed by the F carry bound and strict descent.

    This is a necessary finite envelope, not a reachability assertion.
    At complete block boundaries, s=0 implies K=0. At s>0, K is odd.
    """
    check(n > 0 and n % 2 == 1, 'n > 0 and n % 2 == 1')
    rows = []
    for r in range(1, n.bit_length()):
        power = 3 ** r
        for s in range(n.bit_length()):
            if 2 ** (s + r) >= power:
                break
            lo, hi = (0, 0) if s == 0 else (1, 5 * 2 ** s - 1)
            residue = (-2 ** s * n - 1) % power
            for K in range(residue, hi + 1, power):
                if K < lo or (s > 0 and K % 2 != 1):
                    continue
                y = 2 ** s * n + K
                q = (y + 1) // power
                check(power * q == y + 1, 'power * q == y + 1')
                m = 2 ** r * q - 1
                if not 0 < m < n:
                    continue
                z = y
                for _ in range(r):
                    check((2 * z - 1) % 3 == 0, '(2 * z - 1) % 3 == 0')
                    z = (2 * z - 1) // 3
                    check(z > 0 and z % 2 == 1, 'z > 0 and z % 2 == 1')
                check(z == m, 'z == m')
                rows.append(dict(s=s, K=K, r=r, y=y, m=m))
    return rows

def predecessors(state):
    """All nonnegative relative states entering one whole F block.

    No upper cap on the intermediate excess exponent is imposed. Endpoints
    of positive excess have odd carry; a zero-excess whole endpoint is (0,0).
    """
    out = {}
    for d in (2, 3):
        current = {state: ()}
        for a in reversed((2,) + (1,) * (d - 1)):
            new = {}
            for (s, K), path in current.items():
                num = 3 * K - 2 ** s + 1
                if num < 0:
                    continue
                for e in range(1, s + a + 1):
                    prev_s = s + a - e
                    if num % 2 ** e:
                        continue
                    prev_K = num // 2 ** e
                    if prev_s > 0 and (prev_K <= 0 or prev_K % 2 == 0):
                        continue
                    if prev_s == 0 and prev_K % 2:
                        continue
                    new[prev_s, prev_K] = (e,) + path
            current = new
        for z, path in current.items():
            s, K = z
            if s == 0 and K != 0 or not 0 <= K < 5 * 2 ** s:
                continue
            check(state in carry.block_next(z, d, max(s, state[0]) + d + 1), 'state in carry.block_next(z, d, max(s, state[0]) + d + 1)')
            out[z, d] = path
    return out

def backward_obstruction(targets, limit=10000):
    seen = set(targets)
    todo = deque(targets)
    rows = []
    while todo:
        z = todo.popleft()
        incoming = predecessors(z)
        rows.append(dict(state=z, incoming=[dict(source=st, block=d, path=path) for (st, d), path in sorted(incoming.items())]))
        for st, d in incoming:
            if st not in seen:
                seen.add(st)
                todo.append(st)
        if len(seen) > limit:
            return dict(complete=False, states=len(seen), root=(0, 0) in seen, rows=rows)
    return dict(complete=True, states=len(seen), root=(0, 0) in seen, rows=rows)

def tail_words(n, defects, max_exponent=2):
    """Complete finite envelope for tails with exactly q exponents above one.

    Enumerate their forward order from m<n. At every odd state, x+1 is
    positive even. A run of h exponent-one steps ending at an odd state
    needs 2^(h+1) <= x+1. A following exponent-e step sends x+1 to
    (3*(x+1)-2)/2^e+1. These give rigorous integer height envelopes.
    None for max_exponent permits every exponent e>=2.
    """

    def build(height, left, prefix):
        for ones in range(max(0, height.bit_length() - 1)):
            middle = 3 ** ones * height // 2 ** ones
            pp = prefix + (1,) * ones
            if left == 0:
                if pp:
                    yield tuple(reversed(pp))
            else:
                ceiling = (3 * middle - 2).bit_length() - 1
                if max_exponent is not None:
                    ceiling = min(ceiling, max_exponent)
                for e in range(2, ceiling + 1):
                    nxt = (3 * middle - 2) // 2 ** e + 1
                    if nxt >= 2:
                        yield from build(nxt, left - 1, pp + (e,))
    yield from build(n - 1, defects, ())

def defect_candidates(n, defects, allowed_states=None, max_exponent=2):
    """All candidates in the source-height envelope, optionally in a set."""
    rows = []
    count = 0
    for path in tail_words(n, defects, max_exponent):
        count += 1
        r, E, D = (0, 0, 0)
        for e in path:
            D = 2 ** e * D + 3 ** r
            E += e
            r += 1
        mod, twos = (3 ** r, 2 ** E)
        rho = D * pow(twos, -1, mod) % mod
        s = 0
        while 2 ** s * twos * n < mod * n + D:
            lo, hi = (0, 0) if s == 0 else (1, 5 * 2 ** s - 1)
            residue = (rho - 2 ** s * n) % mod
            for K in range(residue, hi + 1, mod):
                if K < lo or (s > 0 and K % 2 != 1):
                    continue
                if allowed_states is not None and (s, K) not in allowed_states:
                    continue
                y = 2 ** s * n + K
                num = twos * y - D
                check(num % mod == 0, 'num % mod == 0')
                m = num // mod
                if not 0 < m < n:
                    continue
                z = y
                for e in path:
                    check((2 ** e * z - 1) % 3 == 0, '(2 ** e * z - 1) % 3 == 0')
                    z = (2 ** e * z - 1) // 3
                    check(z > 0 and z % 2 == 1, 'z > 0 and z % 2 == 1')
                check(z == m, 'z == m')
                rows.append(dict(s=s, K=K, r=r, E=E, D=D, path=path, y=y, m=m))
            s += 1
    return dict(defects=defects, word_envelope=count, candidates=rows)

def cylinder_candidates(n, defect_cap, max_exponent=None, node_limit=1000000, anchor=None):
    """Exact faster enumeration, pruning by the ordinary smaller-source bound.

    A forward odd-exponent prefix has one cylinder m=residue mod 2^(E+1),
    with endpoint (p*m+B)/2^E odd. If residue>=n the cylinder contains no
    positive smaller source. The bank is based at anchor (default n), but
    strict descent is always measured against the original n. This is an
    inverse-tail construction test, not an F-survival census.
    """
    check(n > 0 and n % 2 == 1 and (defect_cap >= 0), 'n > 0 and n % 2 == 1 and (defect_cap >= 0)')
    anchor = n if anchor is None else anchor
    check(anchor > 0 and anchor % 2 == 1, 'anchor > 0 and anchor % 2 == 1')
    stack = [(1, 0, 0, 1, (), 0)] if n > 1 else []
    nodes = 0
    candidates = []
    by_defects = [0] * (defect_cap + 1)
    while stack:
        p, B, E, residue, path, q = stack.pop()
        nodes += 1
        if nodes > node_limit:
            return dict(complete=False, nodes=nodes, candidates=candidates, by_defects=by_defects)
        by_defects[q] += 1
        modulus = 2 ** (E + 1)
        last = (n - 1 - residue) // modulus
        check(last >= 0 and residue % 2 == 1, 'last >= 0 and residue % 2 == 1')
        ymin = (p * residue + B) // 2 ** E
        ymax = ymin + 2 * p * last
        check(ymin > 0 and ymin % 2 == 1 and (ymax % 2 == 1), 'ymin > 0 and ymin % 2 == 1 and (ymax % 2 == 1)')
        s = 0
        if path or anchor < n:
            while 2 ** s * anchor <= ymax:
                lo, hi = (0, 0) if s == 0 else (1, 5 * 2 ** s - 1)
                low = max(0, (2 ** s * anchor + lo - ymin + 2 * p - 1) // (2 * p))
                high = min(last, (2 ** s * anchor + hi - ymin) // (2 * p))
                for k in range(low, high + 1):
                    m = residue + modulus * k
                    y = ymin + 2 * p * k
                    K = y - 2 ** s * anchor
                    check(0 < m < n and m % 2 == 1, '0 < m < n and m % 2 == 1')
                    inv = tuple(reversed(path))
                    z = y
                    for e in inv:
                        check((2 ** e * z - 1) % 3 == 0, '(2 ** e * z - 1) % 3 == 0')
                        z = (2 ** e * z - 1) // 3
                    check(z == m, 'z == m')
                    candidates.append(dict(s=s, K=K, r=len(path), E=E, path=inv, y=y, m=m, defects=q))
                s += 1
        pnext, Bnext = (3 * p, 3 * B + 2 ** E)
        emax = (3 * ymax + 1).bit_length() - 1
        if max_exponent is not None:
            emax = min(emax, max_exponent)
        for e in range(1, emax + 1):
            qnext = q + (e > 1)
            if qnext > defect_cap:
                continue
            Enext = E + e
            modulusnext = 2 ** (Enext + 1)
            rr = (2 ** Enext - Bnext) * pow(pnext, -1, modulusnext) % modulusnext
            if rr >= n:
                continue
            check(rr > 0 and rr % 2 == 1 and (rr % modulus == residue), 'rr > 0 and rr % 2 == 1 and (rr % modulus == residue)')
            stack.append((pnext, Bnext, Enext, rr, path + (e,), qnext))
    return dict(complete=True, nodes=nodes, candidates=candidates, by_defects=by_defects)

def candidate_key(row):
    return (row['s'], row['K'], tuple(row['path']), row['m'])

def small_source_validation():
    """Compare cylinders with complete actual forward histories below small n."""
    rows = []
    for n in (3, 7, 19, 39, 101, 255):
        expected = set()
        prefixes = 0
        for m in range(1, n, 2):
            x, path, q = (m, (), 0)
            while True:
                e = v2(3 * x + 1)
                q += e > 1
                if q > 2:
                    break
                x = (3 * x + 1) // 2 ** e
                path += (e,)
                prefixes += 1
                check(len(path) < 1000, 'len(path) < 1000')
                s = 0
                while 2 ** s * n <= x:
                    K = x - 2 ** s * n
                    if s == 0 and K == 0 or (s > 0 and 0 < K < 5 * 2 ** s):
                        expected.add((s, K, tuple(reversed(path)), m))
                    s += 1
        got = cylinder_candidates(n, 2)
        check(got['complete'], "got['complete']")
        check(set(map(candidate_key, got['candidates'])) == expected, "set(map(candidate_key, got['candidates'])) == expected")
        envelope = set()
        for q in range(3):
            envelope.update(map(candidate_key, defect_candidates(n, q, max_exponent=None)['candidates']))
        check(envelope == expected, 'envelope == expected')
        rows.append(dict(n=n, forward_prefixes=prefixes, cylinder_nodes=got['nodes'], candidates=len(expected)))
    return rows

def control_checks():
    """Check the height identity and the signed fixed point explicitly."""
    rows = []
    for a, b in ((3, 1), (3, -1), (5, 1)):
        count = 0
        for x in range(1, 200, 2):
            e = v2(a * x + b)
            y = (a * x + b) // 2 ** e
            z, znext = ((a - 2) * x + b, (a - 2) * y + b)
            check(znext == Fraction(a * z, 2 ** e) + b * (1 - Fraction(2, 2 ** e)), 'znext == Fraction(a * z, 2 ** e) + b * (1 - Fraction(2, 2 ** e))')
            count += 1
        rows.append(dict(multiplier=a, offset=b, odd_steps=count))
    x = 1
    for _ in range(100):
        check(v2(3 * x - 1) == 1 and (3 * x - 1) // 2 == 1 and (x - 1 == 0), 'v2(3 * x - 1) == 1 and (3 * x - 1) // 2 == 1 and (x - 1 == 0)')
        x = (3 * x - 1) // 2
    x = 5
    for bit in (1, 1, 0) * 20:
        check(x % 2 == bit, 'x % 2 == bit')
        x = (3 * x - 1) // 2 if bit else x // 2
    check(x == 5, 'x == 5')
    return dict(identities=rows, signed_fixed_point=1, signed_two_block_cycle=5)

def run():
    report = {'sources': []}
    caps = (8, 10, 12)
    universes = {}
    for cap in caps:
        universes[cap] = carry.carry_closure(cap)
        print('closure', cap, len(universes[cap]), flush=True)
    for n in (39, 753147, 16324603, 1644539, 188629308582567):
        candidates = all_one_candidates(n)
        history = carry.history(n)
        word = tuple((row['d'] for row in history))
        st = dict(n=n, word=word, candidate_count=len(candidates), candidates=candidates, tests=[])
        for cap in caps:
            bank = carry.word_bank(word, cap)
            upper = carry.propagate(universes[cap], word, cap)
            hits = [c for c in candidates if (c['s'], c['K']) in bank]
            possible = [c for c in candidates if (c['s'], c['K']) in upper]
            closure_hits = [c for c in candidates if (c['s'], c['K']) in universes[cap]]
            certs = []
            for c in hits:
                path = bank[c['s'], c['K']] + (1,) * c['r']
                certs.append(carry.certificate(n, history[-1], (c['m'], path)))
            st['tests'].append(dict(cap=cap, bank_size=len(bank), upper_size=len(upper), closure_hits=closure_hits, actual_hits=hits, possible_future_hits=possible, certificates=certs))
            print(n, 'cap', cap, 'candidates', len(candidates), 'bank', len(bank), 'upper', len(upper), 'hits', len(hits), 'future_possible', len(possible), 'closure', len(closure_hits), flush=True)
        report['sources'].append(st)
    report['global_small_state_obstruction'] = backward_obstruction(((1, 3), (1, 5), (2, 5)))
    check(report['global_small_state_obstruction']['complete'], "report['global_small_state_obstruction']['complete']")
    check(not report['global_small_state_obstruction']['root'], "not report['global_small_state_obstruction']['root']")
    component = report['global_small_state_obstruction']
    check(component['states'] == 3, 'complete three-state backwards closure')
    incoming = {(tuple(row['state']), tuple(edge['source']), edge['block'],
                 tuple(edge['path'])) for row in component['rows']
                for edge in row['incoming']}
    check(incoming == {((1, 3), (1, 3), 2, (1, 2)),
                       ((1, 5), (1, 5), 2, (2, 1)),
                       ((2, 5), (1, 3), 3, (1, 2, 2))},
          'all incoming transitions in the displayed component')
    print('backward', report['global_small_state_obstruction'], flush=True)
    report['small_source_validation'] = small_source_validation()
    print('independent validation', report['small_source_validation'], flush=True)
    report['mixed'] = cylinder_candidates(16324603, 3)
    check(report['mixed']['complete'], "report['mixed']['complete']")
    check(report['mixed']['nodes'] == 582473, "report['mixed']['nodes'] == 582473")
    check(report['mixed']['by_defects'] == [23, 2294, 54467, 525689], "report['mixed']['by_defects'] == [23, 2294, 54467, 525689]")
    check(len(report['mixed']['candidates']) == 2, "len(report['mixed']['candidates']) == 2")
    check({(c['s'], c['K']) for c in report['mixed']['candidates']} == {(1, 3)}, "{(c['s'], c['K']) for c in report['mixed']['candidates']} == {(1, 3)}")
    check(all((c['defects'] == 0 for c in report['mixed']['candidates'])), "all((c['defects'] == 0 for c in report['mixed']['candidates']))")
    print('mixed all exponents', report['mixed'], flush=True)
    n = 188629308582567
    hh = carry.history(n)[:2]
    bank = carry.word_bank(tuple((row['d'] for row in hh)), 8)
    check((1, 1) in bank, '(1, 1) in bank')
    extension = (2, 1, 1, 2, 2, 1, 1)
    certificate = carry.certificate(n, hh[-1], (176640523080519, bank[1, 1] + extension))
    check(sum((e > 1 for e in extension)) == 3, 'sum((e > 1 for e in extension)) == 3')
    check(certificate['extra_odd_steps'] == 7 and certificate['extra_twos'] == 11, "certificate['extra_odd_steps'] == 7 and certificate['extra_twos'] == 11")
    report['mixed_success'] = dict(state=(1, 1), extension=extension, certificate=certificate)
    actual = 31
    for t, bit in enumerate((1, 1, 1, 1, 1, 0)):
        check(actual % 2 == bit, 'original non-F prefix parity')
        actual = (3*actual+1)//2 if bit else actual//2
        if t == 2:
            check(actual == 107, 'original non-F anchor at time three')
    check(actual == 121, 'original non-F endpoint at time six')
    shifted = cylinder_candidates(31, 1, anchor=107)
    check(shifted['complete'], "shifted['complete']")
    local = (2 * 107 - 1) // 3
    check(31 < local < 107, '31 < local < 107')
    wanted = [c for c in shifted['candidates'] if c['s'] == 0 and c['K'] == 0 and (c['m'] == 27)]
    check(len(wanted) == 1, 'len(wanted) == 1')
    end = dict(x=121, p=243, B=211, L=6, k=5)
    anchored = carry.certificate(31, end, (27, (2, 1) + wanted[0]['path']))
    check(anchored['extra_odd_steps'] == 2 and anchored['extra_twos'] == 3, "anchored['extra_odd_steps'] == 2 and anchored['extra_twos'] == 3")
    check(anchored['affine_slope'] == '8/9' and anchored['affine_constant'] == '-5/9', "anchored['affine_slope'] == '8/9' and anchored['affine_constant'] == '-5/9'")
    report['non_F_prefix'] = dict(original=31, anchor=107, prefix_length=3, prefix_p=27, prefix_B=19, rejected_local_predecessor=local, acceptance=shifted, certificate=anchored)
    print('original prefix retained', report['non_F_prefix'], flush=True)
    report['controls'] = control_checks()
    return report
