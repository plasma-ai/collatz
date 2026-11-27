"""Exact cyclic-successor composition of complete source/image rows."""
import bisect
from hf_native import classes, replay

def compose_min(u, v):
    p, q, left = classes(u, 'g')
    pp, qq, right = classes(v, 'g')
    inv = pow(p, -1, qq)
    target = sorted((inv * r % qq for r, z in right))
    if not len(target) == len(set(target)):
        raise ValueError('exact evidence condition failed')
    best = None
    witness = None
    certificate = []
    for r, image in left:
        lo = 1 if r == 0 else 0
        b = inv * image % qq
        start = (b + lo) % qq
        at = bisect.bisect_left(target, start)
        nxt = target[at] if at < len(target) else target[0] + qq
        t = lo + nxt - start
        candidate = r + q * t
        if not candidate > 0:
            raise ValueError('exact evidence condition failed')
        certificate.append((r, image, t))
        if best is None or candidate < best:
            best, witness = (candidate, (r, image, t))
    tt = replay(u + v, best)
    r, image, t = witness
    if not tt[len(u)] == image + p * t:
        raise ValueError('exact evidence condition failed')
    return (dict(mu=best, prefix_rows=len(left), suffix_rows=len(right), source_modulus=q, target_modulus=qq, witness=witness, first_image=tt[len(u)], final=tt[-1]), certificate)
