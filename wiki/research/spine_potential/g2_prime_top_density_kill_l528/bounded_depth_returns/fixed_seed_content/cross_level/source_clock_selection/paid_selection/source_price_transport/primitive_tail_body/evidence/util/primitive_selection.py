"""Complete finite primitive original bodies and their actual return transport.

For p=3 and the native p=5 control, enumerate all odd-leading primitive
originals with quality >= 1/q and an eligible old-bank precision. Exact
convex slice searches include bounded odd cores and precision below the
current cut. Brute-force complete slices independently check this optimizer.
Selected rays retain whole original banks, odd clearing scalars, both gcds,
actual endpoints and both paid certificates. Nonmonotone finite renewal and
fixed-quality repairs are checked without inferring any cofinal rate.
"""

from fractions import Fraction as F
from math import gcd, lcm
import json


def need(ok, message):
    if not ok:
        raise AssertionError(message)


def vp(x, p):
    x = abs(x)
    need(x > 0, "zero valuation")
    k = 0
    while x % p == 0:
        x //= p
        k += 1
    return k


def orbit(z, p, H):
    ys, aa, ee, ks = [z], [1], [0], [0]
    for t in range(H):
        even = ys[-1] % 2 == 0
        ys.append(p*ys[-1]//2 if even else (ys[-1]+1)//2)
        aa.append(p*aa[-1] if even else aa[-1])
        ee.append(p*ee[-1] if even else ee[-1]+2**t)
        ks.append(ks[-1]+int(even))
        need(aa[-1]*z+ee[-1] == 2**(t+1)*ys[-1], "whole original prefix")
    return ys, aa, ee, ks


def det(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])
            -M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])
            +M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))


def embed(z, ys, aa, ee, T, A, nu, core=1):
    M = T+vp(ys[T], 2)
    inds = (M-1, M, M+1)
    mat = [[2**i*ys[i] for i in inds], [aa[i+1] for i in inds],
           [2**(i+1)*ys[i+1] for i in inds]]
    DD = det(mat)
    need(DD != 0 and nu >= M, "eligible first rank-three bank")
    target = [0, A, 2**nu*core]
    sol = []
    for j in range(3):
        mm = [row[:] for row in mat]
        for i in range(3):
            mm[i][j] = target[i]
        sol.append(F(det(mm), DD))
    scalar = lcm(*(x.denominator for x in sol))
    cs = [int(scalar*x) for x in sol]
    B = 2**nu*core-z*A
    out = [sum(c*aa[i+1] for i, c in zip(inds, cs)),
           sum(c*ee[i+1] for i, c in zip(inds, cs))]
    need(out == [scalar*A, scalar*B], "complete literal output")
    need(gcd(*out) == scalar and gcd(*cs) == 1, "output content and row content")
    need(sum(c*2**i*ys[i] for i, c in zip(inds, cs)) == 0, "literal root")
    need(scalar % 2 == 1 and sum(cs) % 2 == 1, "odd output scalar and odd initial root")
    U = max(i for i, c in zip(inds, cs) if c)
    Jc = F(sum(abs(c)*(aa[i+1]+ee[i+1]) for i, c in zip(inds, cs)), scalar)
    Je = F((aa[U+1]+ee[U+1])*sum(abs(c) for c in cs), scalar)
    need(F(2**nu, A+abs(B)) >= F(2**nu, Jc) >= F(2**nu, Je),
         "signed quality and both complete paid certificates")
    return {"support": list(inds), "actual_endpoint": U, "scalar": scalar,
            "row_gcd": gcd(*cs), "row": cs,
            "column_certificate": str(F(2**nu, Jc)),
            "endpoint_certificate": str(F(2**nu, Je))}


def fixed_candidates(z, y, k, t, p, nu):
    need(nu >= t, "nonnegative local binary precision")
    V = 2**nu
    out = []
    for r in range(k+1):
        pr = p**r
        S = 2**(nu-t)*p**(k-r)
        max_alpha = (3*V)//((z+1)*pr)
        if max_alpha < 1:
            continue
        # The l-infinity cost is convex with minimum at S/(y+1).
        # Allowed alpha have period 2p (or 2 at r=k); 4p on either
        # side covers the nearest two allowed points on both sides.
        center = min(max_alpha, max(1, S//(y+1)))
        candidates = []
        for alpha in range(max(1, center-4*p), min(max_alpha, center+4*p)+1):
            if alpha % 2 == 0 or (r < k and alpha % p == 0):
                continue
            beta = S-alpha*y
            need(gcd(alpha, beta) == 1, "primitive local pair")
            A, B = pr*alpha, V-z*pr*alpha
            need(gcd(A, B) == 1, "primitive original")
            Q = F(V, A+abs(B))
            need(Q >= F(1, 2), "exact good-quality interval")
            candidates.append({"A": A, "B": B, "nu": nu,
                               "local": [alpha, beta], "price": max(alpha, abs(beta)),
                               "Q": str(Q), "binary_order": nu-t,
                               "native_prime_order": k-r})
        out += sorted(candidates, key=lambda row: (row["price"], row["A"]))[:2]
    return sorted(out, key=lambda row: (row["price"], row["A"]))[:2]


def pair_check(rows, y):
    a, b = rows
    al, be = a["local"]
    ga, de = b["local"]
    need(al*de-ga*be != 0, "two independent nonconstant rays")
    B = max(a["price"], b["price"])
    d2 = b["binary_order"]-a["binary_order"]
    dp = b["native_prime_order"]-a["native_prime_order"]
    crossed = d2*dp < 0
    if not crossed:
        need(y <= 3*B*B, "elementary aligned-powers price bound")
    return {"price": B, "crossed_valuations": crossed,
            "beats_aligned_lower_bound": y > 3*B*B}


def core_candidates(z, y, k, t, p, nu, core, quality_den=2):
    """Two least-price rows in a complete (nu, core) slice."""
    V = 2**nu
    binary_scale = 2**max(t-nu, 0)
    answer = []
    for r in range(k+1):
        if r and core % p == 0:
            continue
        pr = p**r
        S = 2**max(nu-t, 0)*p**(k-r)*core
        low = max(1, -(-(V*(core-quality_den))//((z-1)*pr)))
        high = V*(core+quality_den)//((z+1)*pr)
        if low > high:
            continue
        center = S//(binary_scale*(y+1))
        found = []
        for start, step in ((min(high, center), -1), (max(low, center+1), 1)):
            alpha, accepted = start, 0
            while low <= alpha <= high and accepted < 2:
                allowed = (alpha % 2 and gcd(alpha, core) == 1
                           and (r == k or alpha % p != 0))
                if allowed:
                    local_alpha = binary_scale*alpha
                    beta = S-local_alpha*y
                    A, B = pr*alpha, V*core-z*pr*alpha
                    need(gcd(local_alpha, beta) == gcd(A, B) == 1, "both complete primitive pairs")
                    Q = F(V, A+abs(B))
                    need(Q >= F(1, quality_den), "exact bounded-core quality interval")
                    found.append({"A": A, "B": B, "nu": nu, "core": core,
                                  "local": [local_alpha, beta], "price": max(local_alpha, abs(beta)),
                                  "Q": str(Q), "binary_order": max(nu-t, 0),
                                  "native_prime_order": k-r+vp(core, p)})
                    accepted += 1
                alpha += step
        answer += sorted(found, key=lambda row: (row["price"], row["A"]))[:2]
    return sorted(answer, key=lambda row: (row["price"], row["A"]))[:2]


# Validate the convex enumeration against brute force over COMPLETE fixed
# slices on a modest actual prefix, including quality and primitive content.
brute_checks = 0
for p, z in ((3, 28), (5, 22)):
    ys, aa, ee, ks = orbit(z, p, 16)
    for t in range(1, 9):
        for nu in range(t, t+4):
            if 3*2**nu//(z+1) > 2000:
                continue
            brute = []
            for A in range(1, 3*2**nu//(z+1)+1, 2):
                r = min(ks[t], vp(A, p))
                alpha = A//p**r
                beta = 2**(nu-t)*p**(ks[t]-r)-alpha*ys[t]
                brute.append((max(alpha, abs(beta)), A))
            got = fixed_candidates(z, ys[t], ks[t], t, p, nu)
            need([(r["price"], r["A"]) for r in got] == sorted(brute)[:2],
                 "complete fixed-slice optimizer against brute force")
            if len(got) == 2:
                pair_check(got, ys[t])
            brute_checks += 1

results = []
for p, x, proposed in ((3, 27, (7, 9, 20, 30, 40)),
                        (3, 871, (20, 35, 50, 65, 80)),
                        (3, 837799, (30, 60, 90, 120, 150)),
                        (5, 7, (20, 40, 60, 80, 100))):
    z = (p-2)*x+1
    ys, aa, ee, ks = orbit(z, p, 800 if p == 3 else 180)
    if p == 3:
        need(ys[-1] in (2, 3), "entire future is the verified shifted 2,3 cycle")
    for proposed_t in proposed:
        t = proposed_t
        while ys[t] % 2 or vp(ys[t], 2) > 3:
            t += 1
        M = t+vp(ys[t], 2)
        # For S = 2**floor(log2(y)) and 2*S, (1,S-y) gives two
        # admissible good rows of price <= y. Any improving row has
        # 0 < local_value <= y*(y+1), bounding its binary valuation.
        max_nu = t+(ys[t]*(ys[t]+1)).bit_length()-1
        candidates, fixed_checks = [], 0
        for nu in range(M, max_nu+1):
            best = fixed_candidates(z, ys[t], ks[t], t, p, nu)
            if len(best) == 2:
                pair_check(best, ys[t])
                fixed_checks += 1
            candidates += best
        best = sorted(candidates, key=lambda row: (row["price"], row["nu"], row["A"]))[:2]
        need(len(best) == 2, "finite selected pair exists")
        comparison = pair_check(best, ys[t])
        need(comparison["price"] <= ys[t], "exhaustive precision-window certificate")
        for row in best:
            row["paid_embedding"] = embed(z, ys, aa, ee, t, row["A"], row["nu"])
            alpha, beta = row["local"]
            raw = (alpha*aa[t], alpha*ee[t]+2**t*beta)
            content = gcd(*raw)
            need((raw[0]//content, raw[1]//content) == (row["A"], row["B"]),
                 "complete local-to-original pullback")
            row["local_pullback_content"] = content
        fullpd = None
        if p == 3:
            need(ys[-1] in (2, 3), "ordinary three fixture reaches cycle")
            fullpd = all(3*vp(ys[j], 2) <= 3*vp(ys[t], 2)+2*(j-t)
                         for j in range(t, len(ys)))
        results.append({"p": p, "x": x, "z": z, "cut": t, "state": ys[t],
                        "depth": vp(ys[t], 2), "full_pd": fullpd,
                        "finite_original_floor": min(ys[:M+3]) >= z,
                        "precision_window": [M, max_nu], "fixed_slice_checks": fixed_checks,
                        **comparison, "selected": best})

core_brute_checks = 0
for p, z in ((3, 28), (5, 22)):
    ys, aa, ee, ks = orbit(z, p, 16)
    for t in (2, 4, 6, 8):
        for nu in range(max(1, t-3), t+3):
            for core in range(1, 2*z, 2):
                high = 2**nu*(core+2)//(z+1)
                brute = []
                for A in range(1, high+1, 2):
                    if gcd(A, core) != 1:
                        continue
                    B = 2**nu*core-z*A
                    if A+abs(B) > 2**(nu+1):
                        continue
                    r = min(ks[t], vp(A, p))
                    alpha = 2**max(t-nu, 0)*A//p**r
                    beta = 2**max(nu-t, 0)*p**(ks[t]-r)*core-alpha*ys[t]
                    brute.append((max(alpha, abs(beta)), A))
                got = core_candidates(z, ys[t], ks[t], t, p, nu, core)
                need([(r["price"], r["A"]) for r in got] == sorted(brute)[:2],
                     "complete bounded-core optimizer against brute force")
                core_brute_checks += 1

core_results, all_anchor_results, transitions = [], [], []
for p, x, cuts in ((3, 27, (7, 9, 11, 14, 20, 23, 26, 42, 49)),
                    (3, 31, (6, 8, 12, 20)), (5, 7, (20, 40, 61))):
    z = (p-2)*x+1
    ys, aa, ee, ks = orbit(z, p, 800 if p == 3 else 180)
    if p == 3:
        need(ys[-1] in (2, 3), "entire future cycle for every complete-body fixture")
    selected_cuts = set()
    for T in cuts:
        while ys[T] % 2 or vp(ys[T], 2) > 3:
            T += 1
        selected_cuts.add(T)
        N = T+vp(ys[T], 2)
        while ys[N] % 2:
            N += 1
        selected_cuts.add(N)
    group = []
    for T in sorted(selected_cuts):
        need(ys[T] % 2 == 0, "positive-depth core-selection anchor")
        M = T+vp(ys[T], 2)
        candidates, slices = [], 0
        for core in range(1, 2*z, 2):
            max_nu = T+(ys[T]*(ys[T]+1)//core).bit_length()-1
            for nu in range(M, max_nu+1):
                candidates += core_candidates(z, ys[T], ks[T], T, p, nu, core)
                candidates = sorted(candidates, key=lambda row: (row["price"], row["nu"], row["core"], row["A"]))[:2]
                slices += 1
        need(len(candidates) == 2, "complete current-anchor core selection")
        a, b = candidates
        al, be = a["local"]
        ga, de = b["local"]
        need(al*de-ga*be != 0, "independent selected bounded-core pair")
        B = max(a["price"], b["price"])
        need(B <= ys[T], "global precision truncation remains valid")
        d2 = b["binary_order"]-a["binary_order"]
        dp = b["native_prime_order"]-a["native_prime_order"]
        crossed = d2*dp < 0
        if not crossed:
            need(ys[T] <= 3*(2*z)**2*B*B, "bounded-core aligned price bound")
        for row in candidates:
            row["paid_embedding"] = embed(z, ys, aa, ee, T, row["A"], row["nu"], row["core"])
            alpha, beta = row["local"]
            raw = (alpha*aa[T], alpha*ee[T]+2**T*beta)
            content = gcd(*raw)
            need((raw[0]//content, raw[1]//content) == (row["A"], row["B"]),
                 "bounded-core complete local pullback")
            row["local_pullback_content"] = content
        fullpd = (all(3*vp(ys[j], 2) <= 3*vp(ys[T], 2)+2*(j-T)
                      for j in range(T, len(ys))) if p == 3 else None)
        result = {"p": p, "x": x, "cut": T, "state": ys[T],
                             "full_pd": fullpd, "finite_original_floor": min(ys[:M+3]) >= z,
                             "all_core_slices": slices, "core_bound": 2*z,
                             "complete_current_anchor_price": B,
                             "crossed_valuations": crossed, "selected": candidates}
        core_results.append(result)

        # Retain every earlier available original, embedding it in the
        # whole source's first E/C bank. Releasing the current floor can
        # change which pair is cheapest; all prior coefficients remain paid.
        first_floor = vp(z, 2)
        need(first_floor >= 1, "these ordinary fixtures start at positive depth")
        low_nu = max(first_floor, T-(ys[T].bit_length()-1))
        all_candidates, all_slices = [], 0
        for core in range(1, 2*z, 2):
            remaining = ys[T]*(ys[T]+1)//core
            if not remaining:
                continue
            max_nu = T+remaining.bit_length()-1
            for nu in range(low_nu, max_nu+1):
                all_candidates += core_candidates(z, ys[T], ks[T], T, p, nu, core)
                all_candidates = sorted(all_candidates, key=lambda row: (row["price"], row["nu"], row["core"], row["A"]))[:2]
                all_slices += 1
        all_B = max(r["price"] for r in all_candidates)
        need(all_B <= B <= ys[T], "complete earlier-anchor inclusion")
        need(all_candidates[0]["A"]*all_candidates[1]["B"] != all_candidates[1]["A"]*all_candidates[0]["B"],
             "earlier-anchor selected rays independent")
        for row in all_candidates:
            row["paid_embedding"] = embed(z, ys, aa, ee, 0, row["A"], row["nu"], row["core"])
            alpha, beta = row["local"]
            raw = (alpha*aa[T], alpha*ee[T]+2**T*beta)
            content = gcd(*raw)
            need((raw[0]//content, raw[1]//content) == (row["A"], row["B"]),
                 "earlier-anchor complete local pullback")
            row["local_pullback_content"] = content
        original_body = {"p": p, "x": x, "cut": T, "state": ys[T], "full_pd": fullpd,
                         "complete_all_anchor_price": all_B, "current_anchor_price": B,
                         "first_available_floor": first_floor, "all_core_slices": all_slices,
                         "selected": all_candidates}
        all_anchor_results.append(original_body)
        group.append(original_body)
    by_cut = {r["cut"]: r for r in group}
    for T, left in by_cut.items():
        N = T+vp(ys[T], 2)
        while ys[N] % 2:
            N += 1
        if N not in by_cut:
            continue
        transported = []
        for row in left["selected"]:
            A, B = row["A"], row["B"]
            raw = (2**N*A, aa[N]*B-A*ee[N])
            h = gcd(*raw)
            loc = [raw[0]//h, raw[1]//h]
            stepped = row["local"][:]
            for j in range(T, N):
                alpha, beta = stepped
                step_raw = ((2*alpha, p*beta) if ys[j] % 2 == 0
                            else (2*alpha, beta-alpha))
                step_content = gcd(*step_raw)
                need((2*p if ys[j] % 2 == 0 else 2) % step_content == 0,
                     "complete single-step local content")
                stepped = [v//step_content for v in step_raw]
            need(stepped == loc, "stepwise body transport equals whole original transport")
            transported.append({"ray": [A, B], "local": loc,
                                "price": max(abs(v) for v in loc),
                                "current_anchor_eligible": row["nu"] >= N+vp(ys[N], 2)})
        retained_price = max(r["price"] for r in transported)
        need(by_cut[N]["complete_all_anchor_price"] <= retained_price,
             "exact transported pair is in the enlarged original body")
        transitions.append({"p": p, "x": x, "T": T, "N": N,
                            "full_pd_T": left["full_pd"], "full_pd_N": by_cut[N]["full_pd"],
                            "whole_floor_through_return": min(ys[:N+2]) >= z,
                            "old_optimum": left["complete_all_anchor_price"],
                            "retained_pair_price": retained_price,
                            "renewed_optimum": by_cut[N]["complete_all_anchor_price"],
                            "transported": transported})

quality_repairs = []
for x, cuts in ((27, (23, 26)), (31, (11, 15))):
    p, z = 3, x+1
    ys, aa, ee, ks = orbit(z, p, 100)
    for quality_den in (4, 8, 16):
        at_cuts = []
        for T in cuts:
            best = []
            low_nu = max(vp(z, 2), T-(ys[T].bit_length()-1))
            for core in range(1, quality_den*z, 2):
                remaining = ys[T]*(ys[T]+1)//core
                if not remaining:
                    continue
                for nu in range(low_nu, T+remaining.bit_length()):
                    best += core_candidates(z, ys[T], ks[T], T, p, nu, core, quality_den)
                    best = sorted(best, key=lambda row: (row["price"], row["nu"], row["core"], row["A"]))[:2]
            need(len(best) == 2 and max(r["price"] for r in best) <= ys[T],
                 "complete quality-buffer body")
            for row in best:
                row["paid_embedding"] = embed(z, ys, aa, ee, 0, row["A"], row["nu"], row["core"])
            at_cuts.append({"cut": T, "price": max(r["price"] for r in best), "selected": best})
        quality_repairs.append({"x": x, "quality": str(F(1, quality_den)), "cuts": at_cuts})

small_box = []
ys, aa, ee, ks = orbit(28, 3, 40)
for T, box in ((23, 1), (26, 2)):
    rows = []
    for alpha in range(1, box+1):
        for beta in range(-box, box+1):
            if gcd(alpha, beta) != 1:
                continue
            raw = (alpha*aa[T], alpha*ee[T]+2**T*beta)
            content = gcd(*raw)
            A, B = raw[0]//content, raw[1]//content
            V = A*28+B
            need(V > 0, "positive small-box value")
            nu = vp(V, 2)
            core = V//2**nu
            Q = F(2**nu, A+abs(B))
            rows.append({"local": [alpha, beta], "core": core, "Q": str(Q)})
    need(sum(F(r["Q"]) >= F(1, 2) for r in rows) == (0 if T == 23 else 1),
         "manual lower-bound witness for nonmonotone renewal")
    small_box.append({"cut": T, "box": box, "rows": rows})

print(json.dumps({"brute_slice_checks": brute_checks, "fixtures": results,
                  "bounded_core_brute_slices": core_brute_checks,
                  "complete_current_anchor_fixtures": core_results,
                  "complete_all_anchor_fixtures": all_anchor_results,
                  "first_return_transitions": transitions,
                  "quality_buffer_repairs": quality_repairs,
                  "monotonicity_small_box": small_box}, indent=2))
