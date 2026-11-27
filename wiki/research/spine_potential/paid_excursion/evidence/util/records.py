"""Finite checks: signed record recurrences and original-source controls.

All orbit, record, cylinder and
certificate comparisons are exact. Displayed logarithms are diagnostics.
This is finite evidence, not a stopping or asymptotic theorem.
"""

from fractions import Fraction as Q
import math
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CASES = [(27, 22), (27, 55), (27, 100), (31, 22), (31, 55), (31, 100),
         (63728127, 100), (63728127, 375), (63728127, 800),
         (2**22 - 1, 21), (2**55 - 1, 54)]


def need(p, context):
    if not p:
        raise AssertionError(context)


def v2(n):
    need(n != 0, "valuation of zero")
    return (abs(n) & -abs(n)).bit_length() - 1


def orbit(m, H, multiplier=3, sign=1):
    xs, ps, qs = [m], [1], [1]
    alive = [True]
    for u in range(H):
        bit = xs[-1] & 1
        xs.append((multiplier * xs[-1] + sign) // 2 if bit else xs[-1] // 2)
        ps.append(ps[-1] * (multiplier if bit else 1))
        qs.append(qs[-1] * 2)
        alive.append(alive[-1] and ps[-1] >= qs[-1])
    return xs, [Q(p, q) for p, q in zip(ps, qs)], alive


def logq(x):
    return math.log(x.numerator) - math.log(x.denominator)


def signed_records(m, H):
    xs, lam, alive = orbit(m, H)
    last = max(u for u, live in enumerate(alive) if live)
    gamma = [Q(x + 1) / l for x, l in zip(xs, lam)]
    acc = Q(m + 1)
    for u in range(H + 1):
        need(gamma[u] == acc, (m, u, "shifted carry"))
        if not xs[u] & 1:
            acc += 1 / lam[u]
    aligned = [u for u in range(0, H + 1, 4) if alive[u]]
    best_u = max(aligned, key=lambda u: lam[u] / (u + 1))
    optimum = lam[best_u] / (best_u + 1)

    # Each record-setting odd run is counted once, through its last live
    # point. The final run can be truncated by the requested horizon.
    records = []
    record = Q(1)
    u = 0
    while u < last:
        if not xs[u] & 1:
            u += 1
            continue
        rho = u
        a = v2(xs[rho] + 1)
        tau = min(rho + a, last)
        core = (xs[rho] + 1) >> a
        need(lam[tau] == lam[rho] * Q(3, 2)**(tau - rho), (m, rho, "run"))
        if lam[tau] > record:
            need(lam[rho] <= record, (m, rho, "admission below past record"))
            records.append(dict(rho=rho, tau=tau, a=a, core=core,
                                previous=str(record), start=str(lam[rho]),
                                peak=str(lam[tau]), gamma=str(gamma[rho])))
            record = lam[tau]
        u = tau

    eta = math.log(3) / math.log(2)
    kap = eta - 1
    signed_bound = unsigned_bound = local_gamma_bound = 0.0
    predicted_error = 0.0
    for r in records:
        start, peak, previous = Q(r["start"]), Q(r["peak"]), Q(r["previous"])
        a = r["a"]
        unused = a - (r["tau"] - r["rho"])
        core, gi = r["core"], Q(r["gamma"])
        # The signed recurrence is an inequality because the admission
        # coefficient is replaced by the previous record. No core term is
        # clipped at zero. Truncation is paid exactly.
        signed_term = kap * (logq(gamma[last]) - math.log(core))
        signed_bound = eta * signed_bound + signed_term - unused * math.log(1.5)
        unsigned_bound = eta * unsigned_bound + max(0, signed_term)
        local_gamma_bound = eta * local_gamma_bound + kap * (logq(gi) - math.log(core)) - unused * math.log(1.5)
        drawdown = logq(previous / start)
        predicted_error = eta * (predicted_error + drawdown)
        need(abs(local_gamma_bound - logq(peak) - predicted_error) < 1e-8 * max(1, abs(local_gamma_bound)),
             (m, r, "exact derived error (float display check only)"))
        # Integer identities establish the ingredients of the recurrence.
        need(Q(2**a * core) == gi * start, (m, r, "core identity"))
        need(gamma[last] >= gi, (m, r, "terminal gamma ceiling"))
    return dict(m=m, H=H, last_live=last, optimum=str(optimum), peak_u=best_u,
                Pi=logq(optimum), record_count=len(records),
                true_peak=logq(record), full_signed_bound=signed_bound,
                clipped_bound=unsigned_bound, local_gamma_bound=local_gamma_bound,
                admission_error=predicted_error, records=records)


def repeated_110(r):
    m = 2**(3*r) - 5
    xs, lam, alive = orbit(m, 3*r)
    need(all(alive), (r, "live repeated word"))
    need([x & 1 for x in xs[:-1]] == [1, 1, 0] * r, (r, "literal word"))
    for j in range(r + 1):
        need(xs[3*j] + 5 == 9**j * 2**(3*(r-j)), (r, j, "anchored displacement"))
        need(lam[3*j] == Q(9, 8)**j, (r, j, "coefficient"))
    for j in range(1, r):
        need(lam[3*j-1] / lam[3*j] == 2, (r, j, "one-halving drawdown"))
    return signed_records(m, 3*r)


def scan(cap, structured=False):
    sources = range(1, cap + 1)
    if structured:
        data = (ROOT.parent / 'assets/structured_sources.txt').read_text()
        sources = [int(s) for s in data.split()]
    same_phase = []
    original_aligned = []
    first_unrestricted = None
    max_price_ratio = Q(0)
    budget_counters = {}
    price_witness = None
    count = prefixes = capped = 0
    for m in sources:
        count += 1
        x, p, q = m, 1, 1
        seen, by_phase = {}, [{}, {}, {}, {}]
        for u in range(2001):
            if p < q:
                break
            prefixes += 1
            y = x + 1
            a = v2(y)
            core = y >> a
            row = (u, x, a, p, q)
            if core in seen and first_unrestricted is None:
                first_unrestricted = dict(m=m, core=core, start=seen[core], end=row)
            if core in by_phase[u % 4] and len(same_phase) < 8:
                same_phase.append(dict(m=m, core=core, start=by_phase[u % 4][core], end=row))
            if u % 4 == 0 and core in by_phase[0] and len(original_aligned) < 8:
                original_aligned.append(dict(m=m, core=core, start=by_phase[0][core], end=row))
            seen[core] = row
            by_phase[u % 4][core] = row
            if p * max_price_ratio.denominator > max_price_ratio.numerator * q * (u+1) * (m+1):
                max_price_ratio = Q(p, q*(u+1)*(m+1))
                price_witness = dict(m=m, u=u, x=x, coefficient=str(Q(p,q)))
            if u % 4 == 0 and u > 0:
                # The exponent-2/3 supplier is a proposed repair, not a premise.
                # Its violation is an exact integer comparison.
                if "two_thirds" not in budget_counters and p**3 > (q*(u+1))**3 * (m+1)**2:
                    budget_counters["two_thirds"] = dict(m=m, u=u, x=x, coefficient=str(Q(p,q)),
                                                          ratio=str(Q(p**3, (q*(u+1))**3 * (m+1)**2)))
                # 2**b >= m+1 implies (3/2)**b >= (m+1)**log_2(3/2).
                # Beating that larger rational cap refutes the proposed initial
                # reserve exponent with no floating logarithm in the decision.
                b = (m+1).bit_length()
                if m+1 == 2**(b-1):
                    b -= 1
                if "initial_reserve" not in budget_counters and p * 2**b > q*(u+1)*3**b:
                    budget_counters["initial_reserve"] = dict(m=m, u=u, x=x, b=b,
                                                               coefficient=str(Q(p,q)),
                                                               ratio=str(Q(p*2**b,q*(u+1)*3**b)))
            bit = x & 1
            x = (3*x + 1)//2 if bit else x//2
            p *= 3 if bit else 1
            q *= 2
        else:
            capped += 1
    return dict(count=count, prefixes=prefixes, cap=2000, capped=capped,
                original_aligned=original_aligned, same_phase=same_phase,
                first_unrestricted=first_unrestricted,
                source_price_max_ratio=str(max_price_ratio), price_witness=price_witness,
                budget_counters=budget_counters)
