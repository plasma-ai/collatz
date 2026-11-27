"""Exact native-window, transport, inverse-price and arithmetic controls.

The complete retained return graphs are replayed without extending the
census. The owning entry point states the finite scope of these author checks.
"""

from fractions import Fraction as Q
from itertools import product
import importlib
import importlib.machinery
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
retained = ROOT / "wiki/research/g2_native_remainder/native_returns/evidence/util"
spec = importlib.machinery.ModuleSpec(
    "native_return_evidence", loader=None, is_package=True
)
package = importlib.util.module_from_spec(spec)
package.__path__ = [str(retained)]
sys.modules[spec.name] = package
returns = importlib.import_module("native_return_evidence.returns")
orbit, full_depths, value_at, candidate, test_source = (
    returns.orbit,
    returns.full_depths,
    returns.value_at,
    returns.candidate,
    returns.test_source,
)


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def raw_rows(values, cycle, a, b, c):
    """Integer count excesses and exact ratios, including failed gains."""
    C = 50 + (21 * (b + c) + 1) // 2
    ones = 0
    lo = -b
    hi3 = -3 * c
    rows = []
    for n in range(1, len(values) + 2 - a):
        ones += int(value_at(values, cycle, a + n - 1) % 2 == 0)
        if n % 7 == 0:
            k = n // 7
            f = 5 * k - ones
            lo = max(lo, -b - f)
            hi3 = max(hi3, 3 * f - 4 * k - 3 * c)
        end = value_at(values, cycle, a + n)
        if end % 2 == 0:
            continue
        h = Q(end**3, 2 ** (2 * n + C))
        g = Q(2 ** (n + 1), 3**ones)
        mask = "".join(
            (
                k
                for k, bad in [("c", max(lo, hi3) > 0), ("h", h > 1), ("g", g > 1)]
                if bad
            )
        )
        need(
            (not mask) == (candidate(values, cycle, a, n, b, c) is not None),
            "predicate disagreement",
        )
        rows.append(
            dict(
                N=n,
                end=end,
                ones=ones,
                lower_excess=lo,
                upper_excess_times3=hi3,
                height_ratio=h,
                gain_ratio=g,
                failed=mask,
            )
        )
    return rows


def graph_tests():
    fixtures = [
        (463964, 47120, "01", 17),
        (572072, 58100, "100", 291),
        (42663920682412258583204444, 4333054444307495012356700, "000011101000", 1612),
    ]
    out = []
    for r, u, code, edges in fixtures:
        graph = test_source(r, u, code)
        need(graph["all_return_edges"] == edges, "return graph changed")
        lam = Q(243, 128)
        Ri = Q(u)
        normalized = []
        for i, rec in enumerate(graph["binary_carry_prefix"], start=1):
            Ri = lam * Ri + Q(rec["innovation"], 128)
            ai = Q(rec["a"])
            bi = Q(rec["b"])
            Mi = lam**i * ai
            Fi = Ri / lam**i
            Gi = Q(int(rec["encoded_value"])) / Mi
            Ji = bi / Mi
            need(Gi - Fi == Ji, "normalized intercept identity")
            need(0 <= Fi - u < Q(172, 115), "bounded source forcing")
            need(Gi >= u and Ji > -Q(172, 115), "one-sided paid credit")
            normalized.append(dict(i=i, a=ai, b=bi, R=Ri, M=Mi, F=Fi, G=Gi, J=Ji))
        vs, cyc = orbit(u)
        b = (r.bit_length() + 1) // 2
        a = graph["stalled_anchor"]
        raw = raw_rows(vs, cyc, a, b, b)
        best = min(
            (
                row
                for row in raw
                if "h" not in row["failed"] and "c" not in row["failed"]
            ),
            key=lambda row: row["gain_ratio"],
        )
        masks = {}
        total = 0
        small_examples = {}
        for anchor in range(cyc):
            for row in raw_rows(vs, cyc, anchor, b, b):
                masks[row["failed"] or "pass"] = (
                    masks.get(row["failed"] or "pass", 0) + 1
                )
                total += 1
            for row in raw_rows(vs, cyc, anchor, 0, 0):
                if (
                    row["failed"] in ("c", "h", "g")
                    and row["failed"] not in small_examples
                ):
                    small_examples[row["failed"]] = dict(
                        anchor=anchor, start=vs[anchor], **row
                    )
        need(masks.get("pass", 0) == edges, "raw edge recount changed")
        for t, z in enumerate(vs):
            zp = value_at(vs, cyc, t + 1)
            need(Q(zp**3, 4 * z**3) <= Q(27, 32), "height debt not decreasing")
        out.append(
            dict(
                source=r,
                output=u,
                b=b,
                C=50 + 21 * b,
                edge_count=edges,
                windows=total,
                failure_masks=masks,
                stalled_anchor=a,
                stalled_value=vs[a],
                best_gain_attempt=best,
                tight_separate_failures=small_examples,
                normalized_credit=normalized,
            )
        )
    return out


def direct_tests():
    out = {}
    for r, selected in [(28, [5, 6, 45, 59]), (448, [22, 39, 40])]:
        zs, zc = orbit(r)
        ys, yc = orbit(r // 2)
        dz = full_depths(zs, zc)
        dy = full_depths(ys, yc)
        O = V = 0
        rows = []
        Kold, Bold = (1, Q(0))
        for t in range(1, len(zs)):
            O += int(value_at(zs, zc, t - 1) % 2 == 0)
            if t >= 2:
                V += int(value_at(ys, yc, t - 2) % 2 == 0)
            z, y = (value_at(zs, zc, t), value_at(ys, yc, t - 1))
            K = O - V
            B = Q(3) ** K * y - z
            if t > 1:
                bp = int(value_at(zs, zc, t - 1) % 2 == 0)
                ep = int(value_at(ys, yc, t - 2) % 2 == 0)
                need(K == Kold + bp - ep, "count recurrence")
                need(
                    2 * B == 3**bp * Bold + Q(3) ** K * (1 - ep) - (1 - bp),
                    "carry recurrence",
                )
            Kold, Bold = (K, B)
            o = v = 0
            for N in range(1, min(25, len(zs) - t)):
                o += int(value_at(zs, zc, t + N - 1) % 2 == 0)
                v += int(value_at(ys, yc, t + N - 2) % 2 == 0)
                ze = value_at(zs, zc, t + N)
                ye = value_at(ys, yc, t + N - 1)
                Ke = K + o - v
                Be = Q(3) ** Ke * ye - ze
                need(
                    Q(3**v, 2**N) == Q(3**o, 2**N) / Q(3) ** (Ke - K), "gain transport"
                )
                need(
                    Q(ye, y) == Q(ze, z) / (Q(ze, ye) / Q(z, y)), "value lag transport"
                )
                need(Q(ye**3, ze**3) == 1 / Q(ze, ye) ** 3, "height transport")
                need(ye == (ze + Be) / Q(3) ** Ke, "endpoint intercept retained")
                if N % 7 == 0:
                    need(
                        5 * (N // 7) - v == 5 * (N // 7) - o + Ke - K, "cone transport"
                    )
            if t in selected:
                w = (B - Q(1, 5)) / Q(3) ** K
                a = t - 1
                rr = raw_rows(
                    ys, yc, a, (r.bit_length() + 1) // 2, (r.bit_length() + 1) // 2
                )
                best = min(rr, key=lambda x: x["gain_ratio"]) if rr else None
                rows.append(
                    dict(
                        t=t,
                        z=z,
                        y=y,
                        K=K,
                        B=B,
                        lag_ratio=Q(z, y),
                        terminal_height=max(abs(w.numerator), w.denominator),
                        source_D=dz[t],
                        output_D=value_at(dy, yc, a),
                        best_gain_attempt=best,
                    )
                )
        bank = set()
        owners = {}
        for u in range(2, r):
            vs, cyc = orbit(u)
            need(sorted(vs[cyc:]) == [2, 3], "bank not closed")
            for s, z in enumerate(vs):
                bank.add(z)
                owners.setdefault(z, (u, s))
        first = next((t for t, z in enumerate(zs) if z in bank))
        out[r] = dict(
            rows=rows,
            bank_size=len(bank),
            bank_max=max(bank),
            first_merge_time=first,
            first_merge_value=zs[first],
            first_owner=owners[zs[first]],
            first_descent=next((t for t, z in enumerate(zs) if z < r)),
        )
    return out


def v3(n):
    k = 0
    while n % 3 == 0:
        n //= 3
        k += 1
    return k


def inverse_tests():
    samples = []
    for x, ell, k, r in [
        (1535, 1, 2, 448),
        (1364, 1, 3, 448),
        (693, 0, 2, 448),
        (24, 0, 1, 28),
    ]:
        A = 2**ell * (x - 1) + 1
        need(A % 3**k == 0, "inverse guard")
        xp = 2**k * A // 3**k
        ratio = Q(xp, r)
        need(
            ratio == Q(x, r) * Q(2) ** ell * Q(2, 3) ** k * Q(A, 2**ell * x),
            "inverse debt transport",
        )
        zz = xp
        for _ in range(k):
            need(zz % 2 == 0, "inverse one legality")
            zz = 3 * zz // 2
        for _ in range(ell):
            need(zz % 2 == 1, "inverse zero legality")
            zz = (zz + 1) // 2
        need(zz == x, "inverse replay")
        samples.append(
            dict(
                endpoint=x,
                zeros=ell,
                ones=k,
                ancestor=xp,
                original=r,
                price_ratio=ratio,
            )
        )
    need(
        808 % 3 == 1 and all(((2**ell * (808 - 1) + 1) % 3 == 1 for ell in range(30))),
        "greedy inverse trap",
    )
    return samples


def compression_tests():
    p, q = (243, 128)
    contexts = []
    correlated_cells = []
    for m in [1, 2, 3]:
        mod = q**m
        residues = []
        for word in product([106, 107], repeat=m):
            residue = 0
            for d in reversed(word):
                residue = (q * residue - d) * pow(p, -1, mod) % mod
            residues.append(residue)
        need(len(set(residues)) == 2**m, "distinct binary residues")
        pairs = []
        for k in [1, 2, 13, 64, 127, 128, 129]:
            a, b = (residues[0], residues[1])
            diff = k * (a - b) % mod
            distance = Q(min(diff, mod - diff), mod)
            if k % q:
                need(distance >= Q(1, q), "uncompressed last digit")
            else:
                need(distance == 0, "last digit cancels")
            pairs.append(dict(k=k, last_digit_distance=distance))
        contexts.append(dict(m=m, residue_count=len(residues), pairs=pairs))

        def terminal_residue(word):
            D = 0
            for j, digit in enumerate(word):
                D = p * D + q**j * digit
            return D * pow(q**m, -1, p**m) % p**m

        hh = terminal_residue([106] * m)
        kkrows = []
        for kk in [1, 3, 13, 128, 243, 243**2, 243**3]:
            pp = p**m
            width = Q(kk, 115 * pp)
            if kk % pp == 0:
                need(width > Q(1, p), "one cell is already too wide")
                kkrows.append(
                    dict(k=kk, interval_width=width, reason="whole cell too wide")
                )
            else:
                j = 0
                reduced = kk
                while reduced % p == 0:
                    reduced //= p
                    j += 1
                word = [106] * m
                word[j] = 107
                diff = kk * (terminal_residue(word) - hh) % pp
                dist = Q(min(diff, pp - diff), pp)
                need(dist >= Q(1, p), "correlated cell separation")
                kkrows.append(
                    dict(
                        k=kk,
                        flipped_position=j,
                        cell_separation=dist,
                        interval_width=width,
                        reason="two positive-width cells separated by at least 1/p",
                    )
                )
        correlated_cells.append(dict(m=m, checks=kkrows))
    tm = []
    for m in [2, 4, 8, 16, 32]:
        N = 5 * m
        bits = [i.bit_count() % 2 for i in range(N)]
        factors = {tuple(bits[i : i + m]) for i in range(4 * m + 1)}
        need(len(factors) <= 4 * m, "Thue--Morse finite factor cover")
        mod = q**N
        residue = 0
        for e in reversed(bits):
            residue = (q * residue - (107 - e)) * pow(p, -1, mod) % mod
        u = residue
        for e in bits:
            need((p * u + 107 - e) % q == 0, "Thue--Morse integer guard")
            u = (p * u + 107 - e) // q
        need(
            q ** (5 * m) < (residue + 1) * p ** (4 * m),
            "finite complexity height bound",
        )
        tm.append(
            dict(
                m=m,
                prefix_length=N,
                distinct_factors=len(factors),
                least_initial_bits=residue.bit_length(),
                initial_source=residue,
            )
        )
    return dict(
        raw_residue_contexts=contexts, correlated_cells=correlated_cells, thue_morse=tm
    )


def additional_languages():
    results = []
    for words, shift, scale in [
        (("110", "101"), 4, 2),
        (("11110111000", "11110110100"), 16, 128),
    ]:
        cs = []
        for word in words:
            E = 0
            for t, ch in enumerate(word):
                E = 3 * E if ch == "1" else E + 2**t
            cs.append(E)
        p = 3 ** words[0].count("1")
        q = 2 ** len(words[0])
        need(
            cs[0] == shift * (p - q) and cs[1] - cs[0] == scale, "new target dictionary"
        )
        digits = [0, 0, 1, 1, 0, 0]
        dep = 0
        for j, s in enumerate(digits):
            dep = p * dep + q**j * cs[s]
        modulus = q ** len(digits)
        r = -dep * pow(p ** len(digits), -1, modulus) % modulus
        need(r >= 2, "positive finite source")
        z = r
        vs = []
        for s in digits:
            need((z + shift) % scale == 0, "canonical integrality")
            vs.append((z + shift) // scale)
            native = ""
            for _ in words[s]:
                native += "1" if z % 2 == 0 else "0"
                z = 3 * z // 2 if z % 2 == 0 else (z + 1) // 2
            need(native == words[s], "new target native prefix")
        shadow_rows = []
        D = 0
        for N, s in enumerate(digits[:-1], start=1):
            need(q * vs[N] == p * vs[N - 1] + s, "new target transformed recurrence")
            D = p * D + q ** (N - 1) * s
            shadow = -Q(D, p**N)
            H = max(abs(shadow.numerator), shadow.denominator)
            norm = shadow.denominator * vs[0] - shadow.numerator
            need(
                norm % q**N == 0 and 0 < norm <= (vs[0] + 1) * H,
                "new target original shadow price",
            )
            shadow_rows.append(dict(N=N, shadow=shadow, height=H, norm=norm))
        results.append(
            dict(
                words=words,
                p=p,
                q=q,
                deposits=cs,
                source=r,
                transformed_original=vs[0],
                fixed_points=[-Q(c, p - q) for c in cs],
                shadow_checks=shadow_rows,
            )
        )
    return results
