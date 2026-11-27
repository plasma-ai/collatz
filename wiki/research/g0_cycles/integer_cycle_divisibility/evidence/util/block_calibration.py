"""Complete finite remainder of L1095: K=1,...,511 and every positive block split, retaining all nonunit gcds."""
import json
import math
from pathlib import Path

def convergence_floor():
    known = {1}
    steps = 0
    largest = 1
    for n in range(1, 1025):
        trail = []
        seen = set()
        x = n
        while x not in known:
            if not x not in seen:
                raise ValueError('Failed exact obligation: x not in seen')
            seen.add(x)
            trail.append(x)
            x = (3 * x + 1) // 2 if x % 2 else x // 2
            largest = max(largest, x)
            steps += 1
        known.update(trail)
    return dict(starts=1024, distinct_steps=steps, largest=largest)

def main():
    floor = convergence_floor()
    m1 = []
    m2 = []
    candidates = 0
    gcd_blocks = 0
    for K in range(1, 512):
        A = (3 ** K).bit_length()
        L = A - K
        D = 2 ** A - 3 ** K
        if not D > 0:
            raise ValueError('Failed exact obligation: D > 0')
        if (2 ** L - 1) % D == 0:
            m1.append((A, K, (2 ** L - 1) // D))
        if K < 2 or L < 2:
            continue
        p2L = pow(2, L, D)
        residue_map = {}
        v = 2
        for ell in range(1, L):
            residue_map.setdefault(v, []).append(ell)
            v = 2 * v % D
        two = three = 1
        for k2 in range(1, K):
            two = 2 * two % D
            three = 3 * three % D
            B = (three - two) % D
            R = (three - two * p2L) % D
            g = math.gcd(B, D)
            if R % g:
                continue
            if g == 1:
                exponents = residue_map.get(R * pow(B, -1, D) % D, [])
            else:
                gcd_blocks += 1
                modulus = D // g
                want = R // g * pow(B // g, -1, modulus) % modulus if modulus > 1 else 0
                exponents = []
                v = 2 % modulus
                for ell in range(1, L):
                    if v == want:
                        exponents.append(ell)
                    v = 2 * v % modulus
            for l1 in exponents:
                candidates += 1
                k1 = K - k2
                l2 = L - l1
                V = 2 ** (k2 + l1) * (2 ** l2 - 1) + 3 ** k2 * (2 ** l1 - 1)
                if not V % D == 0:
                    raise ValueError('Failed exact obligation: V % D == 0')
                a1 = V // D
                n = 2 ** k1 * a1 - 1
                m2.append((A, K, k1, l1, k2, l2, n))
    if not m1 == [(2, 1, 1)]:
        raise ValueError(m1)
    if not m2 == [(4, 2, 1, 1, 1, 1, 1)]:
        raise ValueError(m2)
    result = dict(floor=floor, K_max=511, m1=m1, m2=m2, modular_candidates=candidates, nonunit_blocks=gcd_blocks)
    output_path('block_calibration.json').write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result))
    return result

def output_path(name):
    path = Path(__file__).resolve().parents[1] / 'output' / name
    path.parent.mkdir(parents=True, exist_ok=True)
    return path
