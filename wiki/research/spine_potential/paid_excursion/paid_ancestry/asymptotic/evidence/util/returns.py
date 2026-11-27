"""Exact native primitive-segment and original-source chain-cut tests.

Finite controls only; universal assertions are in the owning proofs.
Every obligation fails explicitly even under python -O.
"""

from fractions import Fraction as F
import json
from pathlib import Path


import height

PAID = Path(__file__).resolve().parents[4]
CASES = json.loads((PAID / "evidence/assets/inputs.json").read_text())["finite_optima"]
Q_PRICE = F(8, 5)


def need(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def boundaries(ls, end):
    out, best = [], None
    for j in range(end, 0, -1):
        if best is None or ls[j] < best:
            out.append(j)
            best = ls[j]
    return [0] + out[::-1]


def primitive_edges(xs, ls, os, end):
    cuts = boundaries(ls, end)
    out = []
    for start, stop in zip(cuts, cuts[1:]):
        ratio = ls[stop] / ls[start]
        need(F(1) < ratio <= F(3, 2), (start, stop, "primitive terminal coefficient"))
        need(all(ls[j] > ls[stop] for j in range(start + 1, stop)),
             (start, stop, "primitive proper-prefix coefficients"))
        need(xs[start] < xs[stop] <= xs[end], (start, stop, "primitive boundary states"))
        h, t = os[stop] - os[start], stop - start
        need(2 ** t < 3 ** h <= 3 * 2 ** (t - 1), (start, stop, "unique primitive length at fixed odd count"))
        # This is a first-arrival path; it does not discard repeated vertices
        # in a different word or pretend all incoming paths form disjoint sets.
        need(len(set(xs[start:stop+1])) == stop-start+1,
             (start, stop, "first-arrival segment"))
        out.append(dict(start=start, stop=stop, original=xs[start], endpoint=xs[stop],
                        odd=h, length=t, coefficient=str(ratio),
                        peak=max(xs[start:stop+1]),
                        peak_over_endpoint=str(F(max(xs[start:stop+1]), xs[stop]))))
    need(sum(row["odd"] for row in out) == os[end], "all segment odd counts are paid")
    need(len(out) == height.primitive_count(ls, end), "independent factor count")
    return out


def chain_charge(m, xs, ls, times):
    need(all(ls[j] > 1 for j in range(1, times[-1]+1)), "unchanged source stays live")
    gammas = [F(x+1)/lam for x, lam in zip(xs, ls)]
    bad, split_chains = [], [[times[0]]]
    reciprocal_cost = F(0)
    source_weight = F(0)
    marker_cost = F(0)
    for i, j in zip(times, times[1:]):
        dips = [v for v in range(i+1, j+1) if ls[v] < ls[i]]
        if not dips:
            need(all(ls[v] > ls[i] for v in range(i+1, j+1)), "no nontrivial equal coefficients")
            split_chains[-1].append(j)
            continue
        v = dips[0]
        need(xs[v-1] % 2 == 0 and ls[v] == ls[v-1]/2,
             (m, i, j, v, "first dip is an even step"))
        need(ls[i] <= ls[v-1] < 2*ls[i], (m, i, j, v, "dip marker range"))
        charge = gammas[v] - gammas[v-1]
        need(charge == 1/ls[v-1] and charge > 1/(2*ls[i]),
             (m, i, j, v, "positive native shifted charge"))
        need(F(m, xs[i]) <= 1/ls[i], (m, i, "original carry lower bound"))
        reciprocal_cost += 1/ls[i]
        source_weight += F(m, xs[i])
        marker_cost += charge
        bad.append(dict(first=i, next=j, marker=v,
                        first_state=xs[i], next_state=xs[j],
                        coefficient=str(ls[i]), marker_charge=str(charge)))
        split_chains.append([j])
    span = gammas[times[-1]] - gammas[times[0]]
    need(marker_cost <= span, "disjoint markers are fully charged to original Gamma")
    need(reciprocal_cost < 2*span if bad else reciprocal_cost == 0,
         "weighted bad-link bound")
    need(source_weight <= reciprocal_cost, "source weights keep original m")
    X = max(xs[i] for i in times) + 1
    need(len(bad) < 2*X*span/m if bad else len(bad) == 0,
         "linear height bound with complete endpoint mass")
    need(len(split_chains) == len(bad)+1, "every selected visit belongs to exactly one chain")
    for chain in split_chains:
        for i, j in zip(chain, chain[1:]):
            need(all(ls[v] > ls[i] for v in range(i+1, j+1)), "retained chain is native live")
    return dict(selected=len(times), bad_links=len(bad), chains=len(split_chains),
                longest_chain=max(map(len, split_chains)), height=X,
                reciprocal_cost=str(reciprocal_cost), source_weight=str(source_weight),
                marker_cost=str(marker_cost), gamma_span=str(span),
                linear_upper=str(2*X*span/m), first_bad=bad[:2])


def fixed_cases():
    out = []
    for case in CASES:
        m, horizon = case["m"], case["H"]
        xs, ls, os, sigma = height.trace(m, horizon)
        end = min(horizon, sigma-1 if sigma is not None else horizon)
        need(len(set(xs[:end+1])) == end+1, (m, horizon, "distinct source prefix"))
        selected = list(range(0, end+1, 4))
        need(str(max(ls[i]/(i+1) for i in selected)) == case["optimum"], "original optimum retained")
        edges = primitive_edges(xs, ls, os, end)
        max_h = max((row["odd"] for row in edges), default=0)
        need(os[end] <= len(edges)*max_h, "long path requires a long primitive segment")
        out.append(dict(m=m, H=horizon, last_live=end, total_odd=os[end],
                        primitive_count=len(edges), maximum_primitive_odd=max_h,
                        longest_edge=max(edges, key=lambda row: row["odd"]) if edges else None,
                        largest_peak_ratio=max(edges, key=lambda row: F(row["peak_over_endpoint"])) if edges else None,
                        cover=chain_charge(m, xs, ls, selected)))
    return out


def high_interior_family():
    out = []
    # The formula, rather than a graph search, supplies arbitrary h for which
    # 1 < 3^h / 2^floor(log_2 3^h) <= 3/2.  If h does not qualify, h+1 does.
    for first_h in (2, 4, 7, 11, 20, 40, 80, 160, 320):
        h = first_h
        P = 3**h
        t = P.bit_length()-1
        if 2*P > 3*2**t:
            h += 1
            P = 3**h
            t = P.bit_length()-1
        e = t-h
        need(e >= 1 and 2**t < P and 2*P <= 3*2**t, "primitive coefficient choice")
        residue = pow(P, -1, 2**e)
        A = 2**e + residue
        m = 2**h*A-1
        xs, ls, os, sigma = height.trace(m, t)
        z = (P*A-1)//2**e
        need([x % 2 for x in xs[:-1]] == [1]*h+[0]*e, (h, "full original admission"))
        need(sigma is None and xs[-1] == z and os[-1] == h, (h, "actual live terminal"))
        need(len(set(xs)) == t+1, (h, "first arrival, no repeated-state shortcut"))
        need(xs[0] < z and all(x > z for x in xs[1:-1]), (h, "primitive excursion geometry"))
        need(P < z < 2*P and max(xs) == 2**e*z, (h, "exact unbounded peak ratio"))
        need(height.primitive_count(ls, t) == 1, (h, "whole word has one primitive factor"))
        need(Q_PRICE**h < 2**h <= m+1, (h, "uniform price budget at original"))
        need(all(Q_PRICE**height.primitive_count(ls, u) <= xs[u]+1 for u in range(t+1)),
             (h, "price C=1 at every original live prefix"))
        out.append(dict(h=h, length=t, even_tail=e, source=str(m), endpoint=str(z),
                        A=str(A), admission_residue=str(residue), peak=str(max(xs)),
                        peak_over_endpoint=str(2**e), total_rank=1, all_prefix_price_C=1))
    return out


def controls():
    xs, ls, _, _ = height.trace(11, 4)
    witness = chain_charge(11, xs, ls, [1, 4])
    need(xs == [11,17,26,13,20] and witness["bad_links"] == 1
         and witness["marker_cost"] == "4/9", "original first-selected failure is paid")
    neg_xs, neg_ls, _, _ = height.trace(5, 3, sign=-1)
    negative_gamma = [F(x-1)/lam for x, lam in zip(neg_xs, neg_ls)]
    need(neg_xs == [5,7,10,5] and negative_gamma[-1]-negative_gamma[-2] == -F(4,9),
         "native minus reverses the shifted charge")
    five_xs, five_ls, _, _ = height.trace(7, 30, multiplier=5)
    five_gamma = [(F(x)+F(1,3))/lam for x, lam in zip(five_xs, five_ls)]
    for i, x in enumerate(five_xs[:-1]):
        need(five_gamma[i+1]-five_gamma[i] == (F(0) if x % 2 else F(1,3)/five_ls[i]),
             (i, "native five has its own multiplier and shifted charge"))
    # A single odd primitive step in multiplier five exceeds the native-three
    # 3/2 ceiling; no 8/5 consumer can be copied across this test.
    need(five_ls[1] == F(5,2) > Q_PRICE, "native five primitive coefficient control")
    return dict(first_selected_failure=witness,
                minus_cycle=neg_xs, minus_even_charge="-4/9",
                five_shift="1/3", five_primitive_ceiling="5/2",
                scope="Finite controls; no infinite native-five trajectory is asserted")
