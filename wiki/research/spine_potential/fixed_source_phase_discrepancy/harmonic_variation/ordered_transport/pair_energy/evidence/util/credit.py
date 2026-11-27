"""Rational enclosure of the complete cut-47 carry-credit witness."""
import json
from .energy import F, kap, root_interval, endpoints, check
from .rows import prod
from .cuts import row_energy, sub, isum, compact



def main():
    n = 14
    rows = endpoints(range(2, 3 * 2**n, 3), n)
    full = endpoints(range(2, 3 * 2**(n+2), 3), n+2)
    wi = {m: root_interval(o, n) for m, x, o in rows}
    wa = {m: root_interval(o, n+2) for m, x, o in full}
    parent = {m: 2 + 3 * (((m-2)//3) % 2**n) for m, x, o in full}
    wf = {m: ((kap[0]**2 * wi[parent[m]][0]).__floor__(),
              (kap[1]**2 * wi[parent[m]][1]).__ceil__()) for m, x, o in full}
    ideal = [(m + 3 * 2**n * j, F(x + 3**(o+1) * j, 4), o)
             for j in range(4) for m, x, o in rows]
    initial = row_energy(rows, n, wi)
    actual = row_energy(full, n+2, wa)
    fair = row_energy(full, n+2, wf)
    ideal_fair = row_energy(ideal, n+2, wf)
    ideal_biased = row_energy(ideal, n+2, wa)
    for cut in (2, 5, 31, 47, 95):
        e = isum(value for m, value in initial.items() if m <= cut)
        a = isum(value for m, value in actual.items() if parent[m] <= cut)
        f = isum(value for m, value in fair.items() if parent[m] <= cut)
        i = isum(value for m, value in ideal_fair.items() if parent[m] <= cut)
        z = isum(value for m, value in ideal_biased.items() if parent[m] <= cut)
        after = isum(value for m, value in actual.items() if m <= cut)
        leak = isum(value for m, value in actual.items() if parent[m] <= cut < m)
        credit = sub(i, f)
        strip = sub(i, prod((kap[0]**4, kap[1]**4), e))
        payment = prod((1-kap[1]**4, 1-kap[0]**4), e)
        raw = sub(sub(a, f), payment)
        corrected = sub(raw, credit)
        frozen = sub(sub(z, i), payment)
        residual = sub(sub(sub(after, e), corrected), sub(strip, leak))
        check(residual[0] <= 0 <= residual[1], ("credited recurrence", n, cut))
        check(residual[1]-residual[0] < F(1, 10**30), "tight recurrence")
        check(credit[0] > 0 and strip[0] > 0, "positive credit and strip")
        check(corrected[1] < 0, "negative credited cut")
        if cut == 47:
            check(raw[0] > F(9, 10000), "retained positive raw debt")
            check(credit[0] > F(54, 1000), "carry credit exceeds 0.054")
            check(corrected[1] < -F(53, 1000), "credited debt below -0.053")
            check(frozen[0] > F(35, 10000), "frozen-phase repair fails")
        print(json.dumps(dict(n=n, cut=cut, E=compact(e), R=compact(raw),
              strip=compact(strip), carry_credit=compact(credit), leakage=compact(leak),
              corrected=compact(corrected), frozen=compact(frozen),
              exact_identity_contains_zero=True)), flush=True)
