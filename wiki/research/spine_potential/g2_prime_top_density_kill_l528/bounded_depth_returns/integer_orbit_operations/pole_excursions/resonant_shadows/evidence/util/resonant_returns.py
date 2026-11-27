"""First test of exact 17-unit cancellation and deep-pole resonance.

Two output zeros cancel the odd prime 17 exactly when R=2 mod 16 for
the output prefix 0 1^R 0. Continue by the pole's own word until an
integer landing or a return to -1. Original positive realizers are
reconstructed only for returns; each is one fixed finite pair.
"""

from fractions import Fraction as F
import json
from util.arithmetic import OUT, need


def step(x):
    return (3 * x + 1) // 2 if x & 1 else x // 2


def data(w):
    C = 0
    for k, b in enumerate(w):
        if b == "1":
            C = 3 * C + 2**k
    return len(w), w.count("1"), C


def tq(x):
    return (3 * x + 1) / 2 if x.numerator & 1 else x / 2


def v2(x):
    x = abs(x)
    return (x & -x).bit_length() - 1


def vq(x, p):
    n, d = x.numerator, x.denominator
    r = 0
    while n and n % p == 0:
        n //= p
        r += 1
    while d % p == 0:
        d //= p
        r -= 1
    return r


def evolve(J, c, f):
    e = c.numerator & 1
    a = F(17, 32) * F(3) ** J
    cp = (F(3) ** e * c + e) / 2 - (F(3) ** e / (2 * a) if not f else 0)
    need(cp.denominator % 2 == 1, "literal input parity from the pole")
    return J + f - e, cp, str(e)


def return_row(J0, R):
    J = J0
    c = F(-1)
    w = ""
    z = "0" + "1" * R + "0"
    for b in z:
        J, c, e = evolve(J, c, int(b))
        w += e
    post = (J, c)
    need(c.denominator % 17 != 0, "exact 17 cancellation")
    extra = 0
    while c.denominator != 1:
        need(extra < 10000, "finite clearing cap")
        J, c, e = evolve(J, c, 1)
        w += e
        z += "1"
        extra += 1
    land = int(c)
    seen = set()
    while c != -1 and c not in seen and len(seen) < 10000:
        seen.add(c)
        J, c, e = evolve(J, c, 1)
        w += e
        z += "1"
    need(c == -1 or c in seen, "integer continuation resolved before its cap")
    returned = c == -1
    res = dict(
        J0=J0,
        R=R,
        post_J=post[0],
        post_pole=str(post[1]),
        land=land,
        returned=returned,
        final_J=J,
        L=len(w),
        O=w.count("1"),
        final_pole=str(c),
        Ebase=str(3**R + 2 ** (R + 1)),
    )
    if returned:
        res.update(W=w, Z=z)
        if J0 == 0:
            # The endpoint five-one guard forces literal integrality of P_J.
            guarded = w + "11111"
            L, O, C = data(guarded)
            q = 2**L
            n = (-C * pow(3**O, -1, q)) % q + q
            m = (17 * n - 15) // 32
            need(
                (17 * n - 15) % 32 == 0 and 0 < m < n,
                "original positive smaller source",
            )
            x, y = n, m
            px = F(1)
            py = F(1)
            minpx = px
            for e, f in zip(w, z):
                need(
                    x & 1 == int(e) and y & 1 == int(f),
                    "same original literal histories",
                )
                px *= F(3 if x & 1 else 1, 2)
                py *= F(3 if y & 1 else 1, 2)
                x, y = step(x), step(y)
                minpx = min(minpx, px)
            need(
                F(y + 1) == F(17, 32) * F(3) ** J * (x + 1),
                "returned fixed point state",
            )
            need(
                F(y + 1) / py == F(17, 32) * F(x + 1) / px, "complete original payment"
            )
            res.update(
                source=str(n),
                companion=str(m),
                min_input_P=str(minpx),
                input_P=str(px),
                paid_ratio="17/32",
            )
    return res


def resonance(depth):
    # Depth at offset five is v2(17*3^J-243)-1. Lift the unique odd
    # residue J mod 2^depth which gives depth >= depth.
    modulus = 2 ** (depth + 1)
    period = 2 ** (depth - 1)
    J = 1
    for k in range(3, depth + 2):
        oldperiod = 2 ** (k - 3)
        if (17 * pow(3, J, 2**k) - 243) % (2**k):
            J += oldperiod
        need((17 * pow(3, J, 2**k) - 243) % (2**k) == 0, "binary exponent lift")
    return J % period


def main():
    need(
        [r for r in range(16) if (pow(3, r, 17) + 2 * pow(2, r, 17)) % 17 == 0] == [2],
        "all two-zero cancellation residues",
    )
    rows = []
    for J0 in (0, 1, 3, 7, 15, 31):
        for k in range(65):
            r = return_row(J0, 2 + 16 * k)
            rows.append(r)
        subset = [r for r in rows if r["J0"] == J0]
        print(
            json.dumps(
                dict(
                    J0=J0,
                    total=len(subset),
                    returned=sum(r["returned"] for r in subset),
                    positive_J_returns=[
                        {k: r[k] for k in ("R", "final_J", "L", "O")}
                        for r in subset
                        if r["returned"] and r["final_J"] > J0
                    ][:12],
                ),
                sort_keys=True,
            ),
            flush=True,
        )
    for R, target, length, weight in ((18, 9, 30, 19), (34, 16, 53, 35)):
        row = next(r for r in rows if r["J0"] == 0 and r["R"] == R)
        need(
            (row["final_J"], row["L"], row["O"], row["min_input_P"])
            == (target, length, weight, "1"),
            "two specified originally paid returns",
        )
    resonances = []
    for depth in range(3, 21):
        J = resonance(depth)
        need(
            (17 * pow(3, J, 2 ** (depth + 1)) - 243) % 2 ** (depth + 1) == 0,
            "deep deviation pole",
        )
        resonances.append(dict(depth=depth, J=J, period=2 ** (depth - 1)))
    print(json.dumps(dict(resonances=resonances), sort_keys=True), flush=True)
    (OUT / "resonant_returns.json").write_text(
        json.dumps(dict(rows=rows, resonances=resonances), indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
