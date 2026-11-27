"""Exact mathematical helpers; invoked by the owning evidence entry point."""
import json


import math


from pathlib import Path


from class_checks import cycle_search, check, minimum_bound


def run(bmax=301, ratio_cap=50, period_cap=120):
    examined = 0
    cycles = []
    qualifying = []
    failures = []
    skipped = []
    for b in range(3, bmax + 1, 2):
        for z in range(b + 2, ratio_cap * b + 1, 2):
            examined += 1
            if math.gcd(z, b) != 1:
                continue
            x, A = z, 0
            es, xs = [], []
            for K in range(1, period_cap + 1):
                xs.append(x)
                num = 3 * x + b
                a = (num & -num).bit_length() - 1
                es.append(a)
                x = num >> a
                A += a
                if x < z:
                    break
                if x != z:
                    continue
                g = math.gcd(K, A)
                row = dict(b=b, root=z, K=K, A=A, g=g)
                cycles.append(row)
                if g > 1:
                    k, a = K // g, A // g
                    D0, D = (1 << a) - 3 ** k, (1 << A) - 3 ** K
                    E = D // D0
                    if D0 % b == 0 and math.gcd(b, E) == 1:
                        record = dict(**row, k=k, a=a, D0=D0, E=E, word=es, phases=xs)
                        search = cycle_search(k, a, b, max_repeats=1, max_min=500000)
                        if search is None:
                            skipped.append(record)
                        else:
                            B, found = search
                            record['bound'] = B
                            record['base_cycles'] = found.get(1, [])
                            record['splices'] = []
                            if not record['base_cycles']:
                                for i in range(K):
                                    sa, all_two = 0, True
                                    for t in range(1,K):
                                        letter = es[(i+t-1)%K]
                                        sa += letter
                                        all_two = all_two and letter == 2
                                        du = 2**sa-3**t
                                        if du > 0 and not all_two and (xs[(i+t)%K]-xs[i]) % du == 0:
                                            record['splices'].append(dict(i=i,k=t,a=sa))
                            qualifying.append(record)
                            if not record['base_cycles']:
                                failures.append(record)
                                print('FOLD FAILURE', {key:record[key] for key in ('b','root','K','A','k','a')},
                                      'splices',len(record['splices']),flush=True)
                break
        if b % 50 == 1:
            print('through b', b, 'cycles', len(cycles), 'qualified', len(qualifying),
                  'failures', len(failures), flush=True)
    return dict(seed_trials=examined, cycles=cycles, qualifying=qualifying,
                failures=failures, skipped=skipped,
                scope=dict(b_min=3, b_max=bmax, min_ratio_lower=1,
                           min_ratio_upper=ratio_cap, period_cap=period_cap))
