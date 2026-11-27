from fractions import Fraction as F
import sys
from affine_checks import carry as C, decode as isC


def q(w):
    return F(C(w), 2 ** sum(w) - 3 ** len(w))


def words(A, k):

    def rec(pre, s, l):
        if pre:
            yield pre
        if l == k:
            return
        for b in range(1, A - s + 1):
            if not pre and b == 1:
                continue
            yield from rec(pre + (b,), s + b, l + 1)

    yield from rec((), 0, 0)


def main():
    rot = {F(3**r, 4**r) for r in range(0, 12)}
    hits = 0
    for a0 in range(1, 7):
        for c in range(1, 7):
            u = (2,) * a0 + (1,) * c
            A = sum(u)
            k = len(u)
            D = 2**A - 3**k
            seen = set()
            for w in words(A, k):
                x = F(-1)
                for b in w:
                    x = (3 * x + 1) / F(2**b)
                lam = (1 - x) / 2
                if lam <= 0 or lam in rot or lam in seen:
                    continue
                seen.add(lam)
                v = isC(lam * C(u) + (1 - lam) * D, k, A)
                if v is None:
                    continue
                for j in range(0, k):
                    suf = (1,) * j + w
                    if len(suf) <= len(v) and v[len(v) - len(suf) :] == suf:
                        hits += 1
                        print("HIT", a0, c, v, suf, lam)
                        sys.stdout.flush()
                        break
        print("done", a0, flush=True)
    print("nonrotation hits", hits)
    if hits != 0:
        raise RuntimeError("Nonrotation bridge in the declared panel")
    return {"anchors": 36, "nonrotation_hits": hits}


if __name__ == "__main__":
    main()
