"""All known OOE excursion cuts, with one inverse E run and a full O tail.

This is an all-t,b,q test on two unchanged ordinary originals, NOT an
all-word test. Positivity and price prove b<q<N. At q>2t the source guard
forces 2^b=1/5 mod3^(2t), giving a finite cutoff for all later t."""
from pathlib import Path
import json
from .common import DATA, EVIDENCE_ROOT, TRITS, need, lift_exponents
F = DATA
M = 3 ** TRITS

def logs(target, ceiling):
    return lift_exponents(target, TRITS, ceiling)

def ht(N, t, mod):
    need(0 <= 3 * t <= N, 'actual known cut')
    return (pow(2, N + 2 - 3 * t, mod) * pow(3, 2 * t, mod) - 4) % mod

def replay(N, t, b, q):
    mod = 3 ** (q + 3)
    H = ht(N, t, mod)
    for _ in range(b):
        H = (2 * H - 1) % mod
    for _ in range(q):
        need(H % 3 == 0, 'every original divisor')
        H = 2 * H // 3
        mod //= 3
        H %= mod
    L = 3 ** q * 2 ** (3 * t + 36) - F['D'] * 2 ** (b + q + 2) * 3 ** (2 * t)
    K = 3 ** q * 2 ** (3 * t) * (F['D'] - F['C0']) + F['D'] * 2 ** (3 * t + q) * (5 * 2 ** b - 1)
    need(N > abs(K).bit_length() + 2, 'full original price')
    return dict(t=t, b=b, q=q, L=L, K=K, canonical=H % 3 != 0, pays=L > 0 or (L == 0 and K > 0), source_clock=34 + 3 * t, donor_clock=b + q)

def partial(N, t, mod):
    need(1 <= t and 3 * t <= N, 'actual partial-backtrack cut')
    return (pow(2, N + 4 - 3 * t, mod) * pow(3, 2 * t - 1, mod) - 6) % mod

def partial_replay(N, t, c, q):
    mod = 3 ** (q + 4)
    H = ht(N, t, mod)
    H = (2 * H - 1) % mod
    need(H % 3 == 0, 'native partial EO')
    H = 2 * H // 3
    mod //= 3
    H %= mod
    need(H == partial(N, t, mod), 'independent partial state')
    for _ in range(c):
        H = (2 * H - 1) % mod
    for _ in range(q):
        need(H % 3 == 0, 'full partial-tail divisor')
        H = 2 * H // 3
        mod //= 3
        H %= mod
    L = 3 ** q * 2 ** (3 * t + 36) - F['D'] * 2 ** (c + q + 4) * 3 ** (2 * t - 1)
    K = 3 ** q * 2 ** (3 * t) * (F['D'] - F['C0']) + F['D'] * 2 ** (3 * t + q) * (7 * 2 ** c - 1)
    need(N > abs(K).bit_length() + 2, 'partial-tail full price')
    return dict(t=t, c=c, q=q, L=L, K=K, canonical=H % 3 != 0, pays=L > 0 or (L == 0 and K > 0), source_clock=34 + 3 * t, donor_clock=2 + c + q)

def run_checks():
    rows, candidates = ([], [])
    for label, j in [('jstar', F['j']), ('j25', 25)]:
        N = F['N0'] + F['P'] * j
        first = logs(pow(5, -1, M), N)
        tcut = next((t for t in range(1, TRITS // 2 + 1) if first[2 * t] >= N))
        per_cut = []
        for t in range(tcut):
            target = -pow(ht(N, t, M) - 1, -1, M) % M
            raw = logs(target, N)
            qcut = next((q for q in range(1, TRITS + 1) if raw[q] >= N))
            cut_candidates = []
            for q in range(1, qcut):
                period = 2 * 3 ** (q - 1)
                for b in range(raw[q], q, period):
                    rr = replay(N, t, b, q)
                    cut_candidates.append(rr)
                    candidates.append(dict(source=label, **rr))
            per_cut.append(dict(t=t, cutoff_q=qcut, certified_b_lower=raw[qcut], candidates=cut_candidates))
        rows.append(dict(source=label, N=N, cutoff_t=tcut, certified_b_lower=first[2 * tcut], per_cut=per_cut))
    payers = [x for x in candidates if x['pays']]
    need(not payers, 'a new paying word was found: inspect it')
    out = dict(scope='All 0<=t<=N/3 and all b,q>=0 in E^b O^q at the actual H_t; fixed jstar,j25 only', bounds='Payer b<q<N; q<=2t cannot pay by size and one backtrack; q>2t forces log_2(1/5) mod3^(2t)', rows=rows, candidates=candidates, payers=payers)
    rows2, candidates2 = ([], [])
    for label, j in [('jstar', F['j']), ('j25', 25)]:
        N = F['N0'] + F['P'] * j
        first = logs(pow(7, -1, M), N)
        tcut = next((t for t in range(1, (TRITS + 1) // 2 + 1) if first[2 * t - 1] >= N))
        per_cut = []
        for t in range(1, tcut):
            raw = logs(-pow(partial(N, t, M) - 1, -1, M) % M, N)
            qcut = next((q for q in range(1, TRITS + 1) if raw[q] >= N))
            cut_candidates = []
            for q in range(1, qcut):
                for c in range(raw[q], q, 2 * 3 ** (q - 1)):
                    rr = partial_replay(N, t, c, q)
                    cut_candidates.append(rr)
                    candidates2.append(dict(source=label, **rr))
            per_cut.append(dict(t=t, cutoff_q=qcut, certified_c_lower=raw[qcut], candidates=cut_candidates))
        rows2.append(dict(source=label, N=N, cutoff_t=tcut, certified_c_lower=first[2 * tcut - 1], per_cut=per_cut))
    payers2 = [x for x in candidates2 if x['pays']]
    need(not payers2, 'new partial-tail payer found')
    out2 = dict(scope='All 1<=t<=N/3,c,q>=0 in EO E^c O^q at actual H_t; fixed jstar,j25 only', bounds='Payer c<q<N; q<=2t-1 cannot pay; q>2t-1 forces 2^c=1/7 mod3^(2t-1)', rows=rows2, candidates=candidates2, payers=payers2)
    return dict(direct=out, partial=out2)
