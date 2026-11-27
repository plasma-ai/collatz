"""Finite diagnostic tests, retaining actual sources and original thresholds.

Orbit and parity arithmetic is integer-exact; moments and FFTs are exploratory
floating point. b_M includes all reset ancestry from sources m <= M only.
Every unfinished computation raises, rather than being counted as stopped.
"""

import json
import math
from pathlib import Path

import numpy as np

L3 = math.log2(3)
OUT = Path(__file__).resolve().parents[1] / "output" / "diagnostics.jsonl"


def emit(row):
    line = json.dumps(row)
    print(line, flush=True)
    with OUT.open("a") as f:
        f.write(line + "\n")


def require(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def step_array(y):
    require(int(y.max(initial=0)) <= (2**63 - 2) // 3, "pre-step overflow")
    odd = y & 1
    return np.where(odd, (3*y + 1)//2, y//2), odd


def prices(n):
    a = np.ones(n.size)
    z = n + 1
    live = z % 3 == 0
    while live.any():
        a[live] *= 2
        z[live] //= 3
        live = z % 3 == 0
    return a / (n + 1).astype(float)**1.25, np.log2(a)


def fourier():
    for h in (8, 12, 16, 20):
        n = np.arange(2**h, 2**(h+1), dtype=np.int64)
        v, valuation = prices(n)
        y = n.copy()
        odds = np.zeros_like(n)
        alive = np.ones(n.size, dtype=bool)
        for _ in range(h):
            y, odd = step_array(y)
            odds += odd
            alive &= 2*y > n
        z = y.copy()
        second_odds = np.zeros_like(n)
        for _ in range(h):
            y, odd = step_array(y)
            second_odds += odd
        for scope, mask in (("all", np.ones(n.size, dtype=bool)), ("late", alive)):
            for label, weight in (("flat", np.ones(n.size)), ("v", v),
                                  ("v_lambda_h", v * np.exp2((L3*odds-h)/4))):
                w = weight * mask
                mass = w.sum()
                row = {"test": "fourier", "h": h, "scope": scope,
                       "weight": label, "sources": int(mask.sum()),
                       "second_odd_fraction": float(w @ second_odds / (mass*h)),
                       "modes": []}
                for j in sorted(set((4, min(8,h), min(12,h), h))):
                    bins = np.bincount(z % 2**j, weights=w, minlength=2**j)
                    ft = np.fft.rfft(bins) / mass
                    loc = 1 + int(np.argmax(abs(ft[1:])))
                    row["modes"].append({"j": j, "max_nonzero": float(abs(ft[loc])),
                                         "frequency": loc,
                                         "parity_bias": float(abs(ft[-1])),
                                         "empty_fraction": float(np.mean(bins == 0))})
                emit(row)
        for threshold in (0, 1, 3, 5):
            mask = alive & (valuation >= threshold)
            if mask.any():
                emit({"test": "spike_correlation", "h": h,
                      "min_v3": threshold, "count": int(mask.sum()),
                      "mean_second_odd_fraction": float(second_odds[mask].mean()/h),
                      "v_weighted_second_odd_fraction": float(v[mask] @ second_odds[mask]/v[mask].sum()/h)})


def exact_checks():
    # BS checks both paths independently, with 0 allowed only as a residue.
    for h in range(1, 15):
        r = np.arange(2**h, dtype=np.int64)
        low, high = r.copy(), r + 2**h
        o = np.zeros_like(r)
        for _ in range(h):
            low, odd = step_array(low)
            high, odd2 = step_array(high)
            require(np.array_equal(odd, odd2), "BS parity")
            o += odd
        require(np.array_equal(high, 3**o + low), "BS endpoint")
    # Independent scalar half-descent and finite two-window inventories.
    controls = (13,20,27,31,703,63728127,193750432677795965819)
    controls += tuple(2**j-1 for j in (8,16,32,64,128))
    for n in controls:
        h, y, o, terms = n.bit_length()-1, n, 0, []
        while not terms or 2*y > n:
            require(len(terms) < 20000, "scalar horizon guard")
            terms.append((y,o))
            o += y % 2
            y = (3*y+1)//2 if y%2 else y//2
        sigma = len(terms)
        for H in sorted(set((0,h-1,h,2*h-1,2*h,sigma-1,sigma))):
            direct = [(t,terms[t][1]) for t in range(min(H+1,sigma))]
            split = [(t,terms[t][1]) for t in range(min(H+1,h,sigma))]
            if h < sigma and H >= h:
                z, o1 = terms[h]
                local = 0
                for j in range(min(H-h+1,h,sigma-h)):
                    split.append((h+j,o1+local))
                    local += z%2
                    z = (3*z+1)//2 if z%2 else z//2
            if 2*h < sigma and H >= 2*h:
                z, o2 = terms[2*h]
                local = 0
                for j in range(min(H-2*h+1,sigma-2*h)):
                    split.append((2*h+j,o2+local))
                    local += z%2
                    z = (3*z+1)//2 if z%2 else z//2
            require(split == direct, ("two-window inventory",n,H))
        emit({"test":"two_window_controls", "source":str(n), "sigma":sigma,
              "late_terms":max(0,sigma-h), "tail_after_2h":max(0,sigma-2*h)})
    emit({"test":"BS", "all_residues_through_h":14, "passed":True})


def incoming_measure():
    M = 2**21 - 1
    n = np.arange(2,M+1,dtype=np.int64)
    v_all, _ = prices(np.arange(1,M+1,dtype=np.int64))
    late = np.zeros(M+1)
    height = np.ones(M+1)
    dest = np.zeros(M+1,dtype=np.int64)
    q = np.zeros(M+1)
    h_all = np.zeros(M+1,dtype=np.int64)
    for k in range(1,21):
        h_all[2**k:min(M+1,2**(k+1))] = k
    y, o, t = n.copy(), np.zeros_like(n), 0
    while n.size:
        require(t < 20000, "vector horizon guard")
        gain = np.exp2((o*L3-t)/4)
        keep_late = t >= h_all[n]
        late[n[keep_late]] += gain[keep_late]
        height[n] = np.maximum(height[n], y/n)
        y, odd = step_array(y)
        o += odd
        t += 1
        stopped = 2*y <= n
        dest[n[stopped]] = y[stopped]
        q[n[stopped]] = np.exp2((o[stopped]*L3-t)/4)
        n,y,o = n[~stopped],y[~stopped],o[~stopped]
    b = np.zeros(M+1)
    b[1:] = v_all
    for m in range(M,1,-1):
        require(1 <= dest[m] <= m//2, "strict reset descent")
        b[dest[m]] += q[m]*b[m]
    # Check same finite incoming measure by an independent path sum for m<=1024.
    small = np.zeros(1025)
    for m in range(1,1025):
        a,w = m,v_all[m-1]
        while True:
            small[a] += w
            if a == 1:
                break
            w *= q[a]
            a = dest[a]
    small2 = np.zeros(1025)
    small2[1:] = v_all[:1024]
    for m in range(1024,1,-1):
        small2[dest[m]] += q[m]*small2[m]
    require(np.allclose(small,small2,rtol=1e-12,atol=1e-14),"incoming measure order")
    for k in (4,8,12,16,18,20):
        band = np.arange(2**k,2**(k+1))
        cost = late[band]
        weights = b[band]
        row = {"test":"finite_incoming_measure", "M":M,"k":k,
               "bM_mass":float(weights.sum()),"bM_late":float(weights@cost),
               "v_late":float(v_all[band-1]@cost),
               "flat_late":float(2**(-1.25*k)*cost.sum()),
               "max_late":float(cost.max()),
               "omitted_ancestry_bound":float(cost.max()*4/(1-2**(-.5))*2**((k+1)/4)*M**(-.5)),
               "normalized_moments": [{"p": p,
                   "bM": float(weights @ cost**p / weights.sum()),
                   "v": float(v_all[band-1] @ cost**p / v_all[band-1].sum())}
                   for p in (1.0,1.5,2.0)],
               "cost_top_fraction":[]}
        order = np.argsort(cost)[::-1]
        total = weights@cost
        for fraction in (.01,.001):
            idx = order[:max(1,int(len(order)*fraction))]
            row["cost_top_fraction"].append({"source_fraction":fraction,
                                             "mass_share":float(weights[idx].sum()/weights.sum()),
                                             "cost_share":float(weights[idx]@cost[idx]/total)})
        emit(row)
    emit({"test":"scope","full_b_computed":False,
          "max_original_source":M,"head_completion_guard":t,
          "analytic_tail_bound_needed":True})


def moment_stress_families():
    for family in ("all_odd", "ternary_spike"):
        records = []
        for J in (3,5,9,17,33,65,129):
            m = 2**J-1 if family == "all_odd" else 3**J-1
            log_v = (0 if family == "all_odd" else J) - 1.25*math.log2(m+1)
            n, prefix, best = m, 0.0, None
            while n >= 2:
                h, x, t, o, late = n.bit_length()-1, n, 0, 0, 0.0
                while t == 0 or 2*x > n:
                    require(t < 20000, ("stress head guard",family,J,n))
                    if t >= h:
                        late += math.exp2((o*L3-t)/4)
                    o += x%2
                    x = (3*x+1)//2 if x%2 else x//2
                    t += 1
                if late:
                    log_ratio = log_v + prefix/4 + 2*math.log2(late) + h/4
                    if best is None or log_ratio > best["log2_ratio"]:
                        best = {"head_source":str(n),"head_band":h,"late_cost":late,
                                "sigma":t,"log2_ratio":log_ratio}
                prefix += o*L3-t
                n = x
            records.append({"J":J,"maximum_single_original_charge":best})
        emit({"test":"moment_stress_family","family":family,"p":2,
              "ratio":"one original source contribution to b(n)L(n)^2 divided by 2^(-k/4)",
              "records":records,"scope":"finite family; no uniform claim"})


def run():
    OUT.write_text("")
    exact_checks()
    fourier()
    incoming_measure()
    moment_stress_families()
