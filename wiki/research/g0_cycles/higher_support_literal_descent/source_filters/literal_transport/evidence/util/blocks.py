"""Two disjoint literal block edits with a joint full-conductor residue match."""

from collections import defaultdict

from . import common as C


def search(w, G, m=3, b=1, cap=6):
    w = tuple(w)
    K, A = len(w), sum(w)
    D = C.det(w, m)
    xs = C.cycle(w, m, b)
    if min(xs) <= 0:
        return dict(positive=False)
    source_N = C.carry(w, m)
    source_M = max(C.carry(w[i:] + w[:i], m) for i in range(K))
    s = [0]
    for a in w:
        s.append(s[-1] + a)
    moves = []
    residues = defaultdict(list)
    for start in range(K):
        for length in range(2, min(cap, K - start) + 1):
            old = w[start : start + length]
            oldC = C.carry(old, m)
            multiplier = 2 ** s[start] * m ** (K - start - length)
            for new in C.compositions(length, sum(old)):
                if new == old:
                    continue
                delta = multiplier * (C.carry(new, m) - oldC)
                move = (start, start + length, new, delta)
                moves.append(move)
                residues[delta % G].append(move)
    # The empty second block includes a single closing edit in the same operation.
    residues[0].append((K, K, (), 0))
    matches = height_reject = 0
    for first in moves:
        for second in residues.get(-first[3] % G, ()):
            if first[1] > second[0]:
                continue
            matches += 1
            target = list(w)
            target[first[0] : first[1]] = first[2]
            target[second[0] : second[1]] = second[2]
            target = tuple(target)
            root = source_N + first[3] + second[3]
            C.need(
                root == C.carry(target, m) and (root - source_N) % G == 0,
                'exact joint root and entire modulus',
            )
            x = root
            vals = []
            for e in target:
                if x >= source_M:
                    height_reject += 1
                    break
                vals.append(x)
                x, rem = divmod(m * x + D, 2**e)
                C.need(rem == 0, 'literal adjacent numerator')
            else:
                C.need(x == root, 'full closure')
                ys = C.cycle(target, m, b)
                C.need(max(ys) < max(xs), 'actual native maximum')
                if C.period(target) == 1:
                    continue
                return dict(
                    moves=len(moves),
                    joint_pairs_tested=matches,
                    height_reject=height_reject,
                    witness=dict(
                        source=w,
                        target=target,
                        modulus=G,
                        m=m,
                        offset=b,
                        first=first,
                        second=second,
                        source_max=str(max(xs)),
                        target_max=str(max(ys)),
                        source_q=xs[0].denominator,
                        target_q=ys[0].denominator,
                        primitive_source=C.period(w),
                        primitive_target=C.period(target),
                        delta_N=first[3] + second[3],
                    ),
                )
    return dict(
        moves=len(moves),
        joint_pairs_tested=matches,
        height_reject=height_reject,
        witness=None,
    )
