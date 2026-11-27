"""Check the four identities and a positive variable-count grammar witness."""

from fractions import Fraction as F
from affine_checks import affine, compose, cycle, fixed
from literal_edges import edge


def main():
    P = (1,) * 4 + (2,) * 4
    Q = (1,) * 3 + (2,) * 6
    H0 = (F(8, 9), F(-17, 9))
    H1 = (F(8), F(-13))
    H2 = (F(16, 3), F(-67, 3))
    V00 = edge(P, H0, H0)
    V01 = edge(Q, H0, H1)
    V12 = edge(P, H1, H2)
    V20 = edge(Q, H2, H0)
    if not all([V00, V01, V12, V20]):
        raise RuntimeError("Failed obligation: all([V00, V01, V12, V20])")
    R = P + Q
    q = fixed(R)
    if not (affine(P)[0] > 1 and affine(P)[1] > 0):
        raise RuntimeError("Failed obligation: affine(P)[0] > 1 and affine(P)[1] > 0")
    if not (0 < affine(R)[0] < 1 and q > 33):
        raise RuntimeError("Failed obligation: 0 < affine(R)[0] < 1 and q > 33")
    for r in range(1, 21):
        u = P * r + Q + P + Q
        v = V00 * r + V01 + V12 + V20
        if not compose(affine(v), H0) == compose(H0, affine(u)):
            raise RuntimeError(
                "Failed obligation: compose(affine(v), H0) == compose(H0, affine(u))"
            )
        if not (len(u) == len(v) and sum(u) == sum(v)):
            raise RuntimeError(
                "Failed obligation: len(u) == len(v) and sum(u) == sum(v)"
            )
    pars = (2,) + (1,) * 6
    u = ()
    v = ()
    for r in pars:
        u += P * r + Q + P + Q
        v += V00 * r + V01 + V12 + V20
    xs = cycle(u)
    ys = cycle(v)
    if not xs[0] == min(xs) > q:
        raise RuntimeError("Failed obligation: xs[0] == min(xs) > q")
    if not 0 < min(ys) <= H0[0] * min(xs) + H0[1] < min(xs):
        raise RuntimeError(
            "Failed obligation: 0 < min(ys) <= H0[0] * min(xs) + H0[1] < min(xs)"
        )
    if not compose(affine(v), H0) == compose(H0, affine(u)):
        raise RuntimeError(
            "Failed obligation: compose(affine(v), H0) == compose(H0, affine(u))"
        )
    for r in range(2, 21):
        sr, br = affine(P * r + Q)
        s1, b1 = affine(R)
        if not (sr > s1 and br > b1):
            raise RuntimeError("Failed obligation: sr > s1 and br > b1")
    print("four literal identities", V00, V01, V12, V20)
    print("q", q, "R slope", affine(R)[0])
    print(
        "variable-count native witness",
        "flexible r",
        pars,
        "source clocks",
        len(u),
        sum(u),
        "source_min",
        min(xs),
        "target_min",
        min(ys),
        "boundary_dip",
        H0[0] * min(xs) + H0[1],
        flush=True,
    )


if __name__ == "__main__":
    main()
