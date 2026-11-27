"""Exact first tests: persistent boundaries and evaluated Pade lattices.

Finite exact evidence. Explicit failure guards remain active under Python optimization.
Large original powers are evaluated modulo a paid denominator times a modulus,
never replaced by smaller ordinary sources.
"""

import importlib.util
import json
from fractions import Fraction
from itertools import product
from math import gcd, log2
from pathlib import Path

from flint import fmpz_mat

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file()
)
BASE = (
    ROOT
    / "wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns"
)


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def vp(x, p=2):
    x = abs(int(x))
    if not x:
        return None
    if p == 2:
        return (x & -x).bit_length() - 1
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def data(word, base=3, sign=1):
    S = O = E = 0
    for d in word:
        E = base**d * E + sign * 2 ** (S + d)
        S += d + 1
        O += d
    return S, O, E


def in_D(z):
    return z >= 4 and z % 16 in (4, 8, 12)


def source_mod(N, S, O, E, modulus):
    den = 22 * 2**S
    num = (7 * pow(3, N + O, den * modulus) + 22 * E - 7 * 3**O) % (den * modulus)
    require(num % den == 0, "original-power integer numerator")
    return num // den


def power_test(N):
    word = []
    S = O = E = 0
    rows = []
    while True:
        low = source_mod(N, S, O, E, 256)
        d = vp(low)
        require(d in (2, 3), "current accepted anchor")
        Sd, Od, Ed = data(word + [d])
        next_low = source_mod(N, Sd, Od, Ed, 256)
        if next_low % 16 not in (4, 8, 12):
            return {
                "N": N,
                "word": "".join(map(str, word)),
                "rows": rows,
                "exit_depth": vp(next_low),
                "one_boundary": "Z_N",
                "primitive_past": f"3^{(N - 2) // 3}2",
                "past_n": 1,
                "past_o": N,
                "past_t": 4 * ((N - 2) // 3) + 3,
                "past_C": "(7*(3^N-2^t)+9)/22",
            }
        after = source_mod(N, Sd, Od, Ed, 81)
        v3 = vp((2 * after - 1) % 81, 3)
        require(
            (2 * after - 1) % 27 == 0 if d == 3 else (2 * after - 1) % 27 != 0,
            "actual edge is the greedy edge",
        )
        # Verify the inverse returns the very same symbolic original source.
        # g_d(f_d(z))=z is checked by coefficient equality, not a fresh root.
        require(
            2 ** (d + 1) * 7 * 3**Od == 3**d * 7 * 3**O * 2 ** (d + 1),
            "power coefficient equality",
        )
        require(
            22 * Ed - 7 * 3**Od - 22 * 2 ** (Sd - 1) == 3**d * (22 * E - 7 * 3**O),
            "constant coefficient equality",
        )
        word.append(d)
        S, O, E = Sd, Od, Ed
        rows.append(
            {
                "time": S,
                "odd": O,
                "greedy_edge": d,
                "v3_2z_minus_1_mod81": v3,
                "boundary": "same Z_N",
            }
        )


def numeric_greedy(z, base=3, sign=1):
    for d in (3, 2):
        num = 2**d * (2 * z - sign)
        q, r = divmod(num, base**d)
        if not r and q >= 4:
            return d, q
    return None


def numeric_chain(start, word, base=3, sign=1):
    z = start
    rows = []
    for d in word:
        require(in_D(z) and vp(z) == d, "literal departure")
        num = base**d * z + sign * 2**d
        y, r = divmod(num, 2 ** (d + 1))
        require(not r and in_D(y), "literal endpoint")
        g = numeric_greedy(y, base, sign)
        require(g == (d, z), "same greedy predecessor")
        rows.append({"d": d, "greedy": g[0]})
        z = y
    return {
        "blocks": len(word),
        "same_greedy_edges": len(rows),
        "end_bits": z.bit_length(),
        "strict_growth": z > start,
    }


def controls():
    out = {}
    for name in ("weak_fake", "strong_fake"):
        obj = json.loads(
            (BASE / f"terminal_bank/evidence/assets/{name}.json").read_text()
        )
        U = int(obj["U_hex"], 16)
        z, r = divmod(7 * (U - 1), 22)
        require(r == 0, "nonpower integrality")
        out[name] = numeric_chain(z, tuple(map(int, obj["word"][:128])))
        out[name]["source_v3"] = vp(U, 3)
    out["signed_cycle"] = numeric_chain(4, (2,) * 16, sign=-1)
    require(not out["signed_cycle"]["strict_growth"], "signed control keeps cycle")
    out["quinary"] = numeric_chain(14743768, (3, 3, 2, 2, 2, 3), base=5)
    spec = importlib.util.spec_from_file_location(
        "cuts", BASE / "power_separation/joint_residue_transfer/evidence/util/cuts.py"
    )
    cuts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cuts)
    periodic = []
    for u, n, C in (
        ((2, 3), 58, 68),
        ((2, 3), 59, 76),
        ((2, 2, 3), 151, 268),
        ((2, 2, 3), 149, 352),
        ((2, 2, 3), 213, 940),
        ((2, 3, 3), 33, 2512),
        ((2, 3, 3), 37, 2044),
    ):
        item = cuts.periodic_fixture(u, n, C)
        require(item is not None, "first-boundary periodic fixture")
        rec, endpoint = item
        w = tuple(map(int, rec["future_word"]))
        periodic.append(
            {
                "u": "".join(map(str, u)),
                "n": n,
                "C": C,
                "word": rec["future_word"],
                "guards": [rec[k] for k in ("s", "d", "kappa", "delta", "e")],
                **numeric_chain(endpoint, w),
            }
        )
    out["periodic"] = periodic
    return out


def e1_test():
    largest = Fraction(0)
    cases = 0
    for k in range(1, 9):
        for word in product((2, 3), repeat=k):
            S, O, E = data(word)
            largest = max(largest, Fraction(E, 3**O * 2**S))
            require(10 * E < 3**O * 2**S, "normalized deposit bound")
            for e in (2, 3):
                modulus = 2 ** (S + e + 1)
                z = (2 ** (S + e) - E) * pow(3**O, -1, modulus) % modulus
                y_num = 3**O * z + E
                require(y_num % 2**S == 0 and vp(y_num // 2**S) == e, "terminal guard")
                if 0 < z < 2**S:
                    yp = y_num // 2 ** (S + e)
                    require(0 < yp < 3**O, "terminal residue window")
                    require(
                        yp == E * pow(2 ** (S + e), -1, 3**O) % 3**O,
                        "least terminal residue",
                    )
                    cases += 1
    return {
        "largest_deposit_ratio": str(largest),
        "window_cases": cases,
        "start_modulus": "2^(S+e+1), not 2^(S+e+2)",
    }


def kernel(code, d):
    m = len(code)
    eqs = [
        [code[k - j] if 0 <= k - j < m else 0 for k in range(d + 1, m)]
        for j in range(d + 1)
    ]
    M = fmpz_mat(eqs)
    H, U = M.hnf(transform=True)
    require(H == U * M, "unimodular row HNF identity")
    require(abs(int(U.det())) == 1, "integer-kernel saturation")
    basis = []
    for i in range(d + 1):
        if all(H[i, j] == 0 for j in range(m - d - 1)):
            b = [int(U[i, j]) for j in range(d + 1)]
            a = [sum(b[j] * code[k - j] for j in range(k + 1)) for k in range(d + 1)]
            basis.append(a + b)
    return basis


def evaluated(row, d, a=243, b=128):
    weights = [a ** (d - j) * b**j for j in range(d + 1)]
    return tuple(
        sum(row[offset + j] * weights[j] for j in range(d + 1)) for offset in (0, d + 1)
    )


def gauss(v, w):
    def norm(t):
        return sum(x * x for x in t)

    for _ in range(1000):
        if norm(w) < norm(v):
            v, w = w, v
        dot = sum(x * y for x, y in zip(v, w))
        mu = (2 * dot + norm(v)) // (2 * norm(v))
        if not mu:
            return v, w
        w = tuple(y - mu * x for x, y in zip(v, w))
    raise AssertionError("Gauss reduction bound")


def image_test(code, d, label):
    m = len(code)
    basis = kernel(code, d)
    images = [evaluated(r, d) for r in basis]
    image_hnf = fmpz_mat(images).hnf()
    image_basis = [
        tuple(int(image_hnf[i, j]) for j in range(2))
        for i in range(len(images))
        if any(image_hnf[i, j] for j in range(2))
    ]
    short = fmpz_mat(basis).lll()
    short_rows = [
        [int(short[i, j]) for j in range(short.ncols())] for i in range(short.nrows())
    ]
    short_info = []
    for row in short_rows:
        p, q = evaluated(row, d)
        if q < 0:
            p, q = -p, -q
        short_info.append(
            {
                "height_coeff": max(map(abs, row)),
                "p": p,
                "q": q,
                "positive": p >= 0 and q > 0,
                "zero_eval": p == q == 0,
            }
        )
    out = {
        "label": label,
        "code": "".join(map(str, code)),
        "d": d,
        "m": m,
        "dimension": len(basis),
        "image_rank": len(image_basis),
        "small_vectors": short_info,
    }
    if len(image_basis) == 2:
        v, w = gauss(*image_basis)
        det = abs(v[0] * w[1] - v[1] * w[0])
        require(det % 2 ** (7 * m) == 0, "formal order forces full two-adic index")
        out.update(index=det, index_extra=det // 2 ** (7 * m), reduced_basis=[v, w])
        candidates = []
        # Explicit search is only a certified lower bound on obtainable gain.
        for i, j in product(range(-12, 13), repeat=2):
            p, q = i * v[0] + j * w[0], i * v[1] + j * w[1]
            if p >= 0 and q > 0:
                g = gcd(p, q)
                H = max(p // g, q // g)
                gain = 7 * m - vp(g) - log2(H)
                candidates.append((gain, p // g, q // g, vp(g)))
        if candidates:
            gain, p, q, loss = max(candidates)
            out["positive_candidate"] = {
                "p": p,
                "q": q,
                "guaranteed_gain": gain,
                "valuation_content_loss": loss,
            }
    return out


def main():
    out = {
        "power_boundaries": [
            power_test(N) for N in (122420, 5334230, 1215047510, 121428230)
        ],
        "controls": controls(),
        "digit_core": e1_test(),
    }
    tests = []
    for label, code, ds in (
        (
            "fixed N=261030139826440130462109128529553670",
            "1001011010110011",
            (8, 9, 10, 11, 12),
        ),
        ("fixed N=408986155237754265140", "000101100", (4, 5, 6)),
        (
            "formal Thue-Morse, not an ordinary infinite root",
            "01101001100101101001011001101001",
            (17, 20, 23),
        ),
    ):
        for d in ds:
            tests.append(image_test(tuple(map(int, code)), d, label))
    out["quotient_lattices"] = tests
    return out
