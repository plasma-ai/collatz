"""First test of a source-ordered natural certificate reserve.

The finite source-order constructor is unconditional. Global coverage is
open. Sparse certificates prove actual membership for the large retained
inputs without enumerating every integer below them; they cannot establish
coverage for any additional unlisted source.
"""
from __future__ import annotations

import json
from pathlib import Path

from .attack_checks import require, step

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / 'pyproject.toml').is_file())
STEM = ROOT / 'wiki/research/models_computation/nonlinear_divisibility_reserves'


def window(n):
    return 2 * n.bit_length()**2 + (9 if n == 27 else 0)


def commit_path(path, endpoint, scores, a=3, b=1):
    require(endpoint in scores, 'certified endpoint')
    v = scores[endpoint]
    for x in reversed(path):
        require(x > 1, 'halt guard')
        v = max(x.bit_length()**2, v + 1)
        if x in scores:
            require(scores[x] == v, 'intrinsic score consistency')
        scores[x] = v


def source_order(limit, a=3, b=1, W=window):
    scores = {1: 0}
    origins = {1: 1}
    failures, roots = [], []
    for m in range(2, limit + 1):
        if m in scores:
            continue
        x, path = m, []
        for _ in range(W(m)):
            path.append(x)
            x = step(x, a, b)
            if x in scores or x < m:
                break
        if x not in scores:
            failures.append(m)
            continue
        require(all(v >= m for v in path), 'source-order prefix guard')
        commit_path(path, x, scores, a, b)
        for v in path:
            origins.setdefault(v, m)
        roots.append([m, len(path), x])
    for x, rank in scores.items():
        if x == 1:
            continue
        y = step(x, a, b)
        require(y in scores and rank >= scores[y] + 1, 'closed certificate pays')
        require(origins[x] <= x, 'certificate existed by its own source stage')
    return scores, origins, failures, roots


def trajectory(x, cap=1000000):
    path = [x]
    seen = {x}
    while x != 1:
        x = step(x)
        require(x not in seen and len(path) < cap, 'finite retained test did not halt')
        seen.add(x)
        path.append(x)
    return path


def sparse_descent_certificate(n, certified, certificates, origins):
    """Establish membership using only earlier-anchor certificates.

    Every accepted prefix is entirely >= its original anchor. If it lands
    below the anchor, certify that smaller integer first. The 27 prefix
    is pre-certified, so the known W(31) miss never changes the window.
    """
    if n in certified:
        return
    pending = []
    m = n
    while m not in certified:
        path, x = [], m
        for _ in range(window(m)):
            path.append(x)
            x = step(x)
            if x < m or (x in certified and origins[x] <= m):
                break
        require(all(v >= m for v in path), 'literal source guard')
        if x not in certified or origins[x] > m:
            require(x < m, ('window misses', m, x, window(m)))
        pending.append((m, path, x))
        m = x
    for m, path, x in reversed(pending):
        require(x in certified, 'smaller certificate supplied')
        # Earlier paths may be used as endpoints only if a source-order
        # certificate for their target is already available by stage m.
        # Their membership is intrinsic once they are produced: every
        # vertex v was produced from an anchor <=v. A target x>=m may
        # have anchor>m in an arbitrary sparse request order; below we
        # retain all anchor inequalities and reject such shortcuts.
        commit_path(path, x, certified)
        for v in path:
            origins[v] = min(origins.get(v, m), m)
        certificates.append((m, path, x))


def replay_sparse_by_source(certificates):
    scores = {1: 0}
    for m, path, endpoint in sorted(certificates, key=lambda row: row[0]):
        if m in scores:
            continue
        # The actual dense constructor may meet a known point earlier.
        prefix, x = [], m
        for _ in range(window(m)):
            prefix.append(x)
            x = step(x)
            if x in scores or x < m:
                break
        require(x in scores, ('source-sorted certificate missing endpoint', m, x))
        require(all(v >= m for v in prefix), 'source-sorted prefix guard')
        commit_path(prefix, x, scores)
    return scores


def block_cut_tests():
    from itertools import product
    from fractions import Fraction as F
    words = ('110', '101')
    rows = []
    for bits in product((0, 1), repeat=5):
        word = ''.join(words[b] for b in bits)
        first = next((j for j in range(3) if bits[j]), None)
        cut = 0 if first is None else 3 * first + 2
        A = Q = 1
        for bit in word[cut:]:
            A *= 3 if bit == '1' else 1
            Q *= 2
            require(A > Q, 'cut suffix stays strictly supercritical')
        rows.append([list(bits), cut])
    require(F(3,4) * F(9,8)**3 > 1, 'all later blocks exceed initial minimum')
    return {'all_binary_five_block_words': len(rows), 'cuts': sorted(set(v for _, v in rows))}


def inverse_and_forward_tests():
    """First tests of a source-compatible predecessor repair.

    There is no bounded-depth lower-source cover of all integers: when
    n=1 mod 3^D, no actual predecessor of depth <=D is below n. A forward
    repair pays the family n=2*3^D+1 at D even and D=3 mod4. The remaining
    D=1 mod4 branch has a growing exponent and stays an open uniform input.
    """
    inverse_rows = []
    for D in range(1,13):
        n = 2*3**D+1
        layer = {n}
        smallest = None
        for depth in range(1,D+1):
            nxt = {2*x for x in layer}
            for x in layer:
                if (2*x-1) % 3 == 0:
                    a=(2*x-1)//3
                    if a>1 and a%2:
                        nxt.add(a)
            require(all(a>n for a in nxt), 'fixed-depth lower predecessor obstruction')
            smallest = min(nxt) if smallest is None else min(smallest,min(nxt))
            layer=nxt
        inverse_rows.append([D,n,smallest])
    forward_rows=[]
    for D in (1,2,3,4,5,9,13,17,21,33,65):
        n=2*3**D+1
        xs=trajectory(n)
        glide=next(j for j,x in enumerate(xs) if j and x<n)
        if D%2==0:
            require(glide==4 and 16*xs[4]==9*n+5,'even exponent forward repair')
        elif D%4==3:
            require(glide==5 and 32*xs[5]==27*n+19,'3mod4 exponent forward repair')
        else:
            require(xs[4]>n and 16*xs[4]==27*n+19,'remaining growing branch')
        require(glide<=window(n),'finite family first test')
        forward_rows.append([D,n.bit_length(),glide,window(n)])
    mersenne_rows=[]
    for k in (5,11,17,23,29,35,95):
        n=(1<<k)-1
        a=((1<<(k+3))-13)//9
        require(9*a==8*n-5 and 1<a<n,'one source inverse identity')
        x=a
        for bit in (1,1,0):
            require(x%2==bit and x>1,'literal lower source word')
            x=step(x)
        require(x==n,'lower source lands exactly')
        require((a%3==0)==(k%18==5),'unit versus nonunit ancestor')
        mersenne_rows.append([k,a%3])
    return {'inverse_finite_tests':inverse_rows,'forward_family_first_tests':forward_rows,
            'mersenne_lower_source_tests':mersenne_rows}


def run():
    scores, origins, failed, roots = source_order(4095)
    require(not failed, 'source-order small first test')
    require(origins[31] == 27, 'cross-source repair at 31')
    require(scores[31] == 211 and scores[27] == 214, 'retained source and quotient scores')
    # With no exception, the smaller-source constructor honestly leaves 27
    # unknown; later anchors cannot retroactively certify a smaller point.
    raw, _, raw_failed, _ = source_order(256, W=lambda n: 2*n.bit_length()**2)
    require(27 not in raw and 31 not in raw, 'uncorrected guard fails')
    diagonal_checks=0
    for W in (window,lambda n:1,lambda n:2*n.bit_length()**2):
        long_scores, _, _, _ = source_order(256,W=W)
        for n in (2,3,7,16,27,31,41,62,127):
            short_scores, _, _, _ = source_order(n,W=W)
            require(short_scores.get(n,0)==long_scores.get(n,0),'diagonal source stability')
            for x in range(2,n+1):
                certified=x in short_scores
                lhs=short_scores.get(x,0)
                # The target can exceed the current finite constructor's
                # limit; use its own query, not a guessed zero.
                target=step(x)
                target_scores, _, _, _=source_order(target,W=W)
                rhs=target_scores.get(target,0)
                require((lhs>=rhs+1)==certified,'pointwise exact payment criterion')
                diagonal_checks+=1

    packet = json.loads((STEM / 'joint_energies/evidence/assets/finite_sources.json').read_text())['packet']
    inputs = json.loads((STEM / 'finite_windows/evidence/assets/inputs.json').read_text())
    native = set(packet) | {2, 14, 16, 20, 178, 514, 560, 517, 523, 644, 541, 1082, 82, 62, 190, 728, 41, 31, 95, 91, 103, 175, 27, 2**128}
    for k in (7,15,31,63,95,127):
        for u in (1,3,5,7,17,65):
            n = (u << (k+1)) - 2
            if n % 3:
                native.add(n)
    for key in ('core_sources', 'blind_sources', 'reset_sources', 'adjacent_sources'):
        native.update(inputs[key])
    native.update((7 << (k+1)) - 2 for k in (95, 127))
    native.update((1 << k) - 1 for k in (3,5,7,9,13,21,33,95,127,255,511))
    native.update((1 << (2*s-1)) - 1 for s in (3,7,15,23,55,87,291))
    native.update(2*3**D+1 for D in (1,2,3,4,5,9,13,17,21,33,65))
    # Independent finite paths supply explicit certificates; no rank value
    # is accepted merely because it is a stopping-time output.
    cert_scores, certificates, cert_origins = {1:0}, [], {1:1}
    sparse_descent_certificate(27, cert_scores, certificates, cert_origins)
    for n in sorted(native):
        sparse_descent_certificate(n, cert_scores, certificates, cert_origins)
    replay = replay_sparse_by_source(certificates)
    require(all(n in replay for n in native), 'all declared inputs have source-order certificates')
    rows, distinct_edges = [], set()
    for n in sorted(native):
        xs = trajectory(n)
        val = 0
        for x in reversed(xs[:-1]):
            val = max(x.bit_length()**2, val + 1)
            require(replay.get(x) == val, 'whole-score and certificate agreement')
            require(replay[x] >= replay[step(x)] + 1, 'certified literal payment')
            distinct_edges.add(x)
        if n in {514,560,517,523,541,82,190,16,14,178,27,31}:
            rows.append([n, step(n), replay[n], replay[step(n)], replay[n]-replay[step(n)]-1])
    controls = []
    for a,b,seed in ((3,-1,5),(3,-1,17),(5,1,13),(5,1,17)):
        d, _, _, _ = source_order(256,a,b)
        cyc, x = [], seed
        while x not in cyc:
            cyc.append(x)
            x=step(x,a,b)
        require(x==seed and all(v not in d for v in cyc), 'cycle cannot receive a halt certificate')
        controls.append({'a':a,'b':b,'cycle':cyc,'values':[0]*len(cyc)})
    out = {
        'dense_test_limit':4095,
        'dense_failures': failed,
        'diagonal_and_exact_payment_checks':diagonal_checks,
        'without_27_exception_missing_below_257': raw_failed,
        'n31':{'window':window(31),'glide':56,'assigned_by':origins[31],'rank':scores[31]},
        'packet_edges':len(packet), 'declared_inputs':len(native),
        'source_ordered_sparse_certificates':len(certificates),
        'distinct_certified_edges':len(distinct_edges),
        'native_rows': rows, 'controls':controls,
        'nine_eighths_bounded_cut':block_cut_tests(),
        'source_compatible_repair':inverse_and_forward_tests(),
        'scope':'Total reserve proved, all-input coverage open; finite certificates are not a universal bound.'
    }
    declared = json.loads((HERE.parent / 'assets/inputs.json').read_text())
    require(sorted(native) == declared, 'exact declared original inputs')
    return out
