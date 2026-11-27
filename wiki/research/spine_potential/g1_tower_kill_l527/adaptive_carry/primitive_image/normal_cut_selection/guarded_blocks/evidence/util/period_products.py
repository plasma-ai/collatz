"""Period products: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from math import gcd, log2
import json

HERE = OUT
from bootstrap import cs
from guarded_transport import v2
from flint import fmpz_poly as Poly


def tm(i):
    return i.bit_count() & 1


def word_data(count):
    word = []
    anc = []
    O = E = 0
    for i in range(count):
        d = 4 + (i + 1).bit_length() - 1
        g = 1 + tm(i)
        anc.append((O, E, d, g))
        word.extend([1] * d + [0] * g)
        O += d
        E += g
    return (word, anc)


def evaluate(word, O, E, d, gaps, label):
    P = Poly([1])
    for g in gaps:
        P *= Poly([1] + [0] * (d - 1) + [-(1 << g)])
    n = O + P.degree()
    f = cs.word_coefficients(word, n + 1)
    FP = P * Poly([f.get(j, 0) for j in range(n + 1)])
    weights = [(1 << i) * 3 ** (n - i) for i in range(n + 1)]
    a = sum((int(P[i]) * weights[i] for i in range(n + 1)))
    b = a + sum((int(FP[i]) * weights[i] for i in range(n + 1)))
    D = sum((abs(int(P[i])) * weights[i] for i in range(n + 1)))
    g = gcd(a, b)
    _require(a & 1 and g & 1, "a & 1 and g & 1")
    aa, bb = (a // g, b // g)
    prec = 4 * n + 512
    _require(len(word) > prec, "len(word) > prec")
    rho = cs.word_source(word, prec)
    value = (aa * rho + bb) % (1 << prec)
    _require(value, "value")
    V = v2(value)
    ff = cs.word_coefficients(word, n + max(4 * d, 50))
    tail = P * Poly([ff.get(j, 0) for j in range(n + max(4 * d, 50))])
    first = next((j for j in range(n + 1, n + max(4 * d, 50)) if tail[j]))
    return dict(
        label=label,
        r=len(gaps),
        d=d,
        O=O,
        E=E,
        n=n,
        first_residual=first,
        valuation=V,
        cost=[hex(D), hex(g)],
        gcd_hex=hex(g),
        pair=[hex(aa), hex(bb)],
        root_positive=aa * bb < 0,
        root_integer=aa and -bb % aa == 0,
        gain_bits=V - log2(D) + log2(g),
        precision=prec,
        source_residue=hex(rho),
        P=[int(c) for c in P.coeffs()],
    )


def unpenalized_counterexamples():
    rows = []
    for L in (2, 4, 8, 12, 16):
        u = 1
        for h in range(1, L + 1):
            mod = 1 << h + 4
            target = 1 << L + 3 if h == L else 0
            if (pow(9, u, mod) + 7 - target) % mod:
                u += 1 << h
            _require(
                (pow(9, u, mod) + 7 - target) % mod == 0,
                "(pow(9, u, mod) + 7 - target) % mod == 0",
            )
        d0 = 2 * u
        _require(u & 1, "u & 1")
        _require((pow(3, d0, 16) - 1) % 16 == 8, "(pow(3, d0, 16) - 1) % 16 == 8")
        value = (pow(9, u, 1 << L + 4) + 7) % (1 << L + 4)
        _require(v2(value) == L + 3, "v2(value) == L + 3")
        rows.append(
            dict(
                L=L,
                u=u,
                depth0=d0,
                gap=3,
                next_depth=L,
                bank0=1,
                unpenalized_excess=L - 3 * (log2(3) - 1),
                eps001_upper_excess=L
                - 3 * (log2(3) - 1)
                - 0.01 * log2(3) * (L + 3 + d0),
            )
        )
    return rows


def run():
    word, anc = word_data(10000)
    rows = []
    for k in (3, 4, 5, 6, 7):
        I = (1 << k) - 1
        O, E, d, _ = anc[I]
        for r in (1, 2, 4, 8, 16):
            if r > 1 << k:
                continue
            gaps = [anc[I + j][3] for j in range(r)]
            row = evaluate(word, O, E, d, gaps, f"k{k}_r{r}")
            row["k"] = k
            row["anchor"] = I
            rows.append(row)
            print(
                row["label"],
                "V",
                row["valuation"],
                "first",
                row["first_residual"],
                "gain",
                round(row["gain_bits"], 6),
                "content_bits",
                int(row["gcd_hex"], 16).bit_length(),
                "positive_root",
                row["root_positive"],
                flush=True,
            )
    out = dict(products=rows, unpenalized_counterexamples=unpenalized_counterexamples())
    (HERE / "period_products.json").write_text(json.dumps(out, indent=2) + "\n")
    print("unpenalized", out["unpenalized_counterexamples"], flush=True)
