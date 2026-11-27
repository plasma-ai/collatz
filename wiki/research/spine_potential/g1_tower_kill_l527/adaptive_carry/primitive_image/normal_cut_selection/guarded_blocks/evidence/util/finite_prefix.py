"""Finite prefix: exact finite checks."""

# ruff: noqa: E402
from bootstrap import OUT, _require
from fractions import Fraction as F
from math import log2
import json

HERE = OUT
import random
from bootstrap import exchange, norms, integral, cs
from flint import fmpz_mat


def save(name, value):
    (OUT / (name + ".json")).write_text(json.dumps(value, indent=2) + "\n")


def lg(x):
    return log2(abs(x))


def v2(x):
    return (abs(x) & -abs(x)).bit_length() - 1


def realizer():
    d = norms.forms.depths("tm", 2000)
    prec = 1200
    M = norms.verify_forms.original_seed(d, prec)
    _require(0 < M < 2**prec, "0 < M < 2 ** prec")
    rows = []
    for N in (100, 200, 400):
        S = exchange.setup("tm", N)
        _require(S is not None, "S is not None")
        _require(
            cs.orbit_coefficients(M, N + 1) == S["f"],
            "cs.orbit_coefficients(M, N + 1) == S['f']",
        )
        _require(
            (M - S["rho"]) % (1 << S["H"]) == 0, "(M - S['rho']) % (1 << S['H']) == 0"
        )
        root = (1, (S["rho"] - M) // (1 << S["H"]))
        (guarded, zz), _ = integral.minimum(
            S["latticeT"], excluded=root, odd_first=True
        )
        _require(
            F(S["denom"], guarded) == S["first_gain"],
            "F(S['denom'], guarded) == S['first_gain']",
        )
        rows.append(
            dict(
                N=N,
                H=S["H"],
                gain_bits=exchange.lg(S["first_gain"]),
                fixed_M_bits=M.bit_length(),
            )
        )
    S = exchange.setup("seed63728127", 152)
    _require(
        S is not None and S["first_is_actual_root"],
        "S is not None and S['first_is_actual_root']",
    )
    H, oldM = (S["H"], S["M"])
    newM = oldM + (1 << H)
    _require(
        cs.orbit_coefficients(newM, S["N"] + 1) == S["f"],
        "cs.orbit_coefficients(newM, S['N'] + 1) == S['f']",
    )
    oldr = (1, (S["rho"] - oldM) // (1 << H))
    newr = (1, (S["rho"] - newM) // (1 << H))
    (oldguard, _), _ = integral.minimum(S["latticeT"], excluded=oldr, odd_first=True)
    (newguard, _), _ = integral.minimum(S["latticeT"], excluded=newr, odd_first=True)
    _require(oldguard > newguard, "oldguard > newguard")
    out = dict(
        fixed_M_hex=hex(M),
        precision=prec,
        fixed_realizer=rows,
        guard_counterexample=dict(
            N=152,
            H=H,
            oldM=oldM,
            newM_hex=hex(newM),
            old_guard_gain_bits=exchange.lg(F(S["denom"], oldguard)),
            new_guard_gain_bits=exchange.lg(F(S["denom"], newguard)),
        ),
    )
    save("realizer", out)
    print(json.dumps(out, indent=2), flush=True)


def word_data(letters):
    anchors = []
    J = 0
    t = 0
    while t < len(letters):
        if letters[t]:
            e = t
            while e < len(letters) and letters[e]:
                e += 1
            anchors.append((t, J, e - t))
            J += e - t
            t = e
        else:
            t += 1
    return anchors


def det_row(f, s, w, meta):
    _require(s >= 0, "s >= 0")
    A = fmpz_mat([[f.get(s + i + j, 0) for j in range(w)] for i in range(w)])
    D = int(A.det())
    row = dict(meta, start=s, size=w, nonzero=D != 0)
    if D:
        row.update(
            v2=v2(D),
            bits=abs(D).bit_length(),
            odd_bits=(abs(D) >> v2(D)).bit_length(),
            product_log2=lg(D) - v2(D),
        )
    elif meta["word"] != "random":
        adjacency = [[j for j in range(w) if f.get(s + i + j, 0)] for i in range(w)]
        matched = [-1] * w

        def augment(i, seen):
            for j in adjacency[i]:
                if j in seen:
                    continue
                seen.add(j)
                if matched[j] < 0 or augment(matched[j], seen):
                    matched[j] = i
                    return True
            return False

        matching = sum((augment(i, set()) for i in range(w)))
        row["support_matching_rank"] = matching
        row["actual_rank"] = A.rank()
        rnd = random.Random(7919 + s + w)
        generic_nonzero = False
        for trial in range(3):
            coeff = {
                j: rnd.randrange(1, 10000)
                for j in range(s, s + 2 * w - 1)
                if f.get(j, 0)
            }
            generic = fmpz_mat(
                [[coeff.get(s + i + j, 0) for j in range(w)] for i in range(w)]
            )
            generic_nonzero |= bool(generic.det())
        row["generic_same_support_nonzero"] = generic_nonzero
        if matching < w:
            _require(not generic_nonzero, "not generic_nonzero")
    return (row, D)


def hankel():
    ds = norms.forms.depths("tm", 70)
    tm = [b for d in ds for b in [1] * d + [0]]
    burst = cs.burst_word(70)
    rnd = random.Random(817)
    random_word = [int(rnd.random() < 0.7) for _ in range(15000)]
    words = dict(tm=tm, burst=burst, random=random_word)
    fs = {k: cs.word_coefficients(v, sum(v) - 256) for k, v in words.items()}
    rows = []
    for kind in ("tm", "burst"):
        anchors = word_data(words[kind])
        selected = [a for a in anchors if kind == "tm" or a[2] >= 16]
        for ii in (4, 8, 12, 20, 40):
            t, J, d = selected[ii]
            _require(fs[kind].get(J, 0), "fs[kind].get(J, 0)")
            _require(
                all((fs[kind].get(j, 0) == 0 for j in range(J + 1, J + d))),
                "all((fs[kind].get(j, 0) == 0 for j in range(J + 1, J + d)))",
            )
            for center_type, center in (("anchor", J), ("run_middle", J + d // 2)):
                for w in (max(1, d // 2), d, 2 * d):
                    s = center - w + 1
                    if s < 0:
                        continue
                    for comparison in (kind, "random"):
                        row, D = det_row(
                            fs[comparison],
                            s,
                            w,
                            dict(
                                word=comparison,
                                anchor_word=kind,
                                anchor=ii,
                                J=J,
                                depth=d,
                                center=center_type,
                            ),
                        )
                        if comparison == kind and center_type == "anchor" and (w <= d):
                            expected = (-1) ** (w * (w - 1) // 2) * fs[kind][J] ** w
                            _require(D == expected, "D == expected")
                            row["triangular_identity"] = True
                        rows.append(row)
    save("hankel", rows)
    for kind in ("tm", "burst", "random"):
        subset = [r for r in rows if r["word"] == kind]
        print(
            kind,
            "total",
            len(subset),
            "nonzero",
            sum((r["nonzero"] for r in subset)),
            "triangle",
            sum((r.get("triangular_identity", False) for r in subset)),
            flush=True,
        )
    for r in rows:
        if r["anchor"] == 20 and r["word"] != "random":
            print(json.dumps(r), flush=True)


def actual_orbit(M, a=3, eta=1):
    x = M
    vals = []
    seen = set()
    while x not in seen:
        seen.add(x)
        vals.append(x)
        x = (a * x + eta) // 2 if x & 1 else x // 2
        if len(vals) > 10000 or x.bit_length() > 20000:
            return None
    return vals


def profile(M):
    vals = actual_orbit(M)
    _require(vals is not None and 1 in vals, "vals is not None and 1 in vals")
    depths = [v2(x + 1) for x in vals]
    scores = [3 * d - 2 * t for t, d in enumerate(depths)]
    pd = [False] * len(vals)
    best = -(10**9)
    for t in range(len(vals) - 1, -1, -1):
        pd[t] = scores[t] >= best
        best = max(best, scores[t])
    anchors = []
    odds = 0
    for t, x in enumerate(vals):
        if pd[t] and depths[t] and (t == 0 or not vals[t - 1] & 1):
            d = depths[t]
            anchors.append(
                dict(
                    t=t,
                    d=d,
                    y=x + 1,
                    odd_before=odds,
                    deficit=d - (odds * log2(3) - t) - log2(M),
                    logm=log2(x + 1 >> d),
                )
            )
        odds += x & 1
    best_stretches = {}
    for threshold in (2, 3, 4, 6, 8):
        best_run = []
        current = []
        last_t = None
        for row in anchors:
            t, d = (row["t"], row["d"])
            if last_t is not None and any(
                (pd[s] and depths[s] < threshold for s in range(last_t, t))
            ):
                current = []
            if d >= threshold:
                current = current + [row]
                if len(current) > len(best_run):
                    best_run = current
            else:
                current = []
            last_t = t
        if best_run:
            best_stretches[str(threshold)] = dict(
                M=M,
                count=len(best_run),
                total_deficit=sum((r["deficit"] for r in best_run)),
                anchors=best_run,
            )
    return best_stretches


def size_tests():
    rnd = random.Random(91273)
    seeds = sorted(
        set(range(1, 16384, 2))
        | {2**h - 1 for h in range(2, 32)}
        | {27, 9663, 63728127}
        | {rnd.randrange(1, 2**32) for _ in range(4096)}
    )
    winners = {}
    for M in seeds:
        for D, r in profile(M).items():
            if D not in winners or r["count"] > winners[D]["count"]:
                winners[D] = r
    shells = []
    for k in (0, 4, 12):
        for K in (4, 8, 12, 16):
            I = range(1 << K, 1 << K + 1)
            ys = [(1 << (i + 1 - 1).bit_length() + k) * (2 * i + 1) for i in I]
            _require(len(set(ys)) == len(ys), "len(set(ys)) == len(ys)")
            _require(
                all((v2(y) == i.bit_length() + k for i, y in zip(I, ys))),
                "all((v2(y) == i.bit_length() + k for i, y in zip(I, ys)))",
            )
            counts = {}
            for y in ys:
                L = y.bit_length() - 1
                counts[L] = counts.get(L, 0) + 1
            occupied = []
            for L, count in sorted(counts.items()):
                d = K + 1 + k
                capacity = 1 << L - d - 1
                _require(count <= capacity, "count <= capacity")
                occupied.append(dict(L=L, count=count, exact_depth_capacity=capacity))
            shells.append(dict(k=k, K=K, anchor_count=len(ys), shells=occupied))
    result = dict(seed_count=len(seeds), winners=winners, size_only_models=shells)
    save("size", result)
    print(json.dumps(result, indent=2), flush=True)
