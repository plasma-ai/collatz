"""Finite one-edge floor-cycle filter; no claim about longer cycles."""
from checks import require
import json
import math
from endpoint_centers import LOCAL, lg

def floor_ok(C, K):
    bits = C.bit_length()
    if 1000 * (bits - 1) > 951 * K:
        return False
    if 1000 * bits <= 951 * K:
        return True
    return C ** 1000 <= 1 << 951 * K

def main():
    result = {}
    require(3 ** 1000 < 1 << 49 * 12 + 1000, 'per_bank_cycle_controls: 3 ** 1000 < 1 << 49 * 12 + 1000')
    for M in [1, 5, 7]:
        cases = []
        p, D = (1, 0)
        for K in range(1, 4097):
            while p * 3 < 1 << K:
                p *= 3
                D += 1
            ds = range(1, D + 1) if K < 12 else [D]
            for d in ds:
                if d < 1:
                    continue
                C = M * ((1 << K) - 3 ** d)
                if floor_ok(C, K):
                    require(C > 0 and math.gcd(C, 6) == 1, 'per_bank_cycle_controls: C > 0 and math.gcd(C, 6) == 1')
                    cases.append(dict(D=d, K=K, C=str(C)))
        largest = max(cases, key=lambda x: min(x['D'], x['K']))
        result[str(M)] = dict(clock_cap=4096, count=len(cases), largest_min_clock=largest, cases=cases)
        print('bank', M, 'cases', len(cases), 'largest witnessed minimum clock', largest, flush=True)
    (LOCAL / 'per_bank_cycle_controls.json').write_text(json.dumps(result, indent=2) + '\n')
if __name__ == '__main__':
    main()
