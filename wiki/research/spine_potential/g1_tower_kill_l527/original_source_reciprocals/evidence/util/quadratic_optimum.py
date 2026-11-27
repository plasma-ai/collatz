"""Complete D=2 progression optimizer on three fixed original-source fixtures.

Completeness comes from the mathematical reduction to every ternary order and
both parities when the complete toll has no outside-three factor. The signed
bounded replay is supplemental. It does not replace that reduction.
"""

from fractions import Fraction as F
from math import log2
from .checking import require
from .fixtures import base_fixtures, build
from .lower_moments import evaluate, primitive, vq
from .prefix_costs import full_lift
from .quadratic_prefixes import expand_form


def minimum_class(u, v, residue, modulus):
    """Minimize the exact norm on a progression for positive prefix forms.

    When a=b, the second endpoint square is constant. Keeping that term in
    height while omitting its undefined center also covers a minimum plateau.
    """
    b, a = u
    d, c = v
    centers = [-F(c + d, a + b)]
    if a != b:
        centers.append(-F(c - d, a - b))

    def height(B):
        raw = expand_form(u, v, B * B + 2, B, 1)
        H = sum((abs(x) for x in raw))
        require(
            H
            == max(
                ((a + b) * B + c + d) ** 2 + 2 * (a + b) ** 2,
                ((a - b) * B + c - d) ** 2 + 2 * (a - b) ** 2,
            ),
            "exact signed coefficient norm",
        )
        return H

    left = ((min(centers) - residue) / modulus).__floor__() - 2
    right = ((max(centers) - residue) / modulus).__ceil__() + 2
    while left < right:
        mid = (left + right) // 2
        if height(residue + modulus * mid) <= height(residue + modulus * (mid + 1)):
            right = mid
        else:
            left = mid + 1
    B = residue + modulus * left
    H = height(B)
    require(
        H <= height(B - modulus) and H <= height(B + modulus),
        "complete convex progression minimum",
    )
    return (B, H)


def constant_branch_controls():
    """Six finite regressions; these are not a general-input coverage claim."""
    u, v = [1, 1], [1, 9]
    rows = []
    for modulus in (1, 2, 17):
        for residue in (0, 1):
            selected, height = minimum_class(u, v, residue, modulus)
            brute = min(
                sum(abs(x) for x in expand_form(u, v, b * b + 2, b, 1))
                for j in range(-20, 21)
                for b in (residue + modulus * j,)
            )
            require(height == brute, "constant P(-1) branch finite regression")
            rows.append(
                dict(modulus=modulus, residue=residue, B=selected, height=height)
            )
    return rows


def run():
    constant_controls = constant_branch_controls()
    all_rows = []
    for f in (
        base_fixtures()[0],
        base_fixtures()[2],
        build("long_gap", (6, 7, 40), ("E", "E")),
    ):
        forms = [primitive([b, 3**s])[0] for b, s in zip(f["B"], f["S"])]
        u, v = forms[-2:]
        N = f["N"][-2]
        Ai = f["A"][-1]
        require(Ai // 3 ** vq(Ai, 3) == 1, "pure ternary complete toll hypothesis")
        delta = u[1] * v[0] - v[1] * u[0]
        sigma = vq(delta, 3)
        require(delta == 2**N * 3**sigma, "complete determinant has only two and three")
        roots = {0}
        q = 1
        candidates = []
        for L in range(sigma + 1):
            if L:
                roots = {
                    z + j * q
                    for z in roots
                    for j in range(3)
                    if ((z + j * q) ** 2 + 2) % (3 * q) == 0
                }
                q *= 3
            require(
                q == 3**L and (len(roots) == 2 or L == 0), "all ternary roots retained"
            )
            for rho in sorted(roots):
                target = (rho - v[0] * pow(u[0], -1, q)) % q if q > 1 else 0
                for parity in (0, 1):
                    residue = target + q * ((parity - target) % 2)
                    B, H = minimum_class(u, v, residue, 2 * q)
                    raw = expand_form(u, v, B * B + 2, B, 1)
                    g, t = primitive(raw)
                    value = evaluate(g, f["M"])
                    nu = vq(value)
                    require(
                        t % q == 0 and vq(t) == parity,
                        "requested content and exact binary content",
                    )
                    require(
                        t == 2**parity * 3 ** vq(t, 3),
                        "no uncharged outside-three content",
                    )
                    require(
                        nu == 2 * N + (1 if parity == 0 else -1),
                        "exact full source valuation",
                    )
                    guaranteed = F(2 ** (2 * N + (1 - parity)) * q, H)
                    actual = F(2**nu, sum((abs(x) for x in g)))
                    require(
                        actual >= guaranteed,
                        "branch guarantee below full primitive ratio",
                    )
                    candidates.append(
                        dict(
                            L=L,
                            parity=parity,
                            B=B,
                            H=H,
                            t=t,
                            nu=nu,
                            g=g,
                            guaranteed=guaranteed,
                            actual=actual,
                        )
                    )
        ceiling = max((c["guaranteed"] for c in candidates))
        best = max(candidates, key=lambda c: c["actual"])
        require(
            best["actual"] == ceiling,
            "finite branch ceiling equals achieved global all-B optimum",
        )
        for B in range(-32, 33):
            g, t = primitive(expand_form(u, v, B * B + 2, B, 1))
            ratio = F(2 ** vq(evaluate(g, f["M"])), sum((abs(x) for x in g)))
            require(
                ratio <= ceiling,
                "signed finite controls below certified global optimum",
            )
        cp, cc, image, kappa = full_lift(f, best["g"])
        row = dict(
            fixture=f["name"],
            source=str(f["M"]),
            N=f["N"],
            S=f["S"],
            B_prefix=f["B"],
            banks=[str(x) for x in f["banks"]],
            sigma=sigma,
            branch_count=len(candidates),
            optimum_ratio=str(ceiling),
            optimum_gain=(log2(ceiling.numerator) - log2(ceiling.denominator)) / 2,
            selected_L=best["L"],
            selected_B=str(best["B"]),
            content=str(best["t"]),
            source_valuation=best["nu"],
            primitive=[str(x) for x in best["g"]],
            height=str(sum((abs(x) for x in best["g"]))),
            full_multiplier=str(cp),
            residues=[str(x) for x in cc],
            residue_bits=max((abs(x).bit_length() for x in cc)),
            image=str(image),
            image_log2=log2(image.numerator) - log2(image.denominator),
            kappa=str(kappa),
            certificate=[
                {
                    key: str(value)
                    if key in ("B", "H", "t", "guaranteed", "actual")
                    else value
                    for key, value in c.items()
                    if key != "g"
                }
                for c in candidates
            ],
        )
        all_rows.append(row)
    return dict(rows=all_rows, constant_branch_controls=constant_controls)
