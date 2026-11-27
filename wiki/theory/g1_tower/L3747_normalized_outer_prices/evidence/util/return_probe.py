"""Diagnostic complete-return test of common-outer selector gains.

Exact 256-bit phase reduction preserves the large integer source exponents.
All available time rows of b, bF, the literal reference, and the actual graph
are retained. Reported time tails and replication are diagnostics, not error
certificates. Each row concerns its own specified ordinary integer source.
"""

import json
import math
import random
from pathlib import Path

import numpy as np


def orbit(n, length, a=3, c=1):
    xs = [n]
    while len(xs) < length:
        x = xs[-1]
        xs.append(x // 2 if x % 2 == 0 else (a * x + c) // 2)
    return xs


def run(n, m, a=3, c=1, U=1024, L=8192, seed=175):
    xs = orbit(n, L, a, c)
    select = np.array([x % 2 == 0 for x in xs])
    den = 1 << 256
    rng = random.Random(seed)
    phases = [rng.getrandbits(256) for _ in range(U)]
    vals = []
    max_tail = 0.0
    max_factor_error = 0.0
    for lo in range(0, U, 16):
        ps = phases[lo : lo + 16]

        def coeff(mult, length, ps=ps):
            ans = np.zeros((len(ps), L), complex)
            for t in range(length):
                angles = np.array([((p * mult * xs[t]) % den) / den for p in ps])
                ans[:, t] = np.exp(2j * np.pi * angles)
            return ans

        fcoef, gcoef, vcoef = coeff(1, m), coeff(a, m), coeff(2, m + 1)
        f, g, v = [np.fft.ifft(q, axis=1) * L for q in [fcoef, gcoef, vcoef]]
        W = 1 + abs(f) ** 2 + abs(g) ** 2
        logcoef = np.fft.fft(np.log(W), axis=1) / L
        exponent = np.zeros_like(logcoef)
        exponent[:, 0] = -logcoef[:, 0] / 2
        exponent[:, 1 : L // 2] = -logcoef[:, 1 : L // 2]
        b = np.exp(np.fft.ifft(exponent, axis=1) * L)
        bc, q, w, bv = [np.fft.fft(z, axis=1) / L for z in [b, b * f, b * g, b * v]]
        toll = np.exp(2j * np.pi * np.array([((p * c) % den) / den for p in ps]))
        selected = np.where(select, q, toll[:, None] * w)
        ref = vcoef[:, 0, None] * bc
        ref[:, 1:] += selected[:, :-1]
        # Its last shifted row is included explicitly.
        ref_tail = abs(selected[:, -1]) ** 2
        eb = np.sum(abs(bc) ** 2, axis=1)
        ef, eg, es = [np.sum(abs(z) ** 2, axis=1) for z in [q, w, selected]]
        er = eb + np.sum(abs(ref) ** 2, axis=1) + ref_tail
        ev = eb + np.sum(abs(bv) ** 2, axis=1)
        imbalance = es - (ef + eg) / 2
        logjoint = logcoef[:, 0].real
        mass = np.mean(np.log(1 + abs(v) ** 2), axis=1)
        vals.extend(zip(imbalance, es, ef + eg, er, ev, logjoint, mass, eb))
        tail = np.sum(
            abs(q[:, L // 4 :]) ** 2
            + abs(w[:, L // 4 :]) ** 2
            + abs(bv[:, L // 4 :]) ** 2,
            axis=1,
        )
        max_tail = max(max_tail, float(tail.max()))
        max_factor_error = max(
            max_factor_error, float(np.max(abs(abs(b) ** 2 * W - 1)))
        )
    A = np.array(vals)
    avg = A.mean(axis=0)
    se = A.std(axis=0, ddof=1) / math.sqrt(U)
    return {
        "n": str(n),
        "m": m,
        "a": a,
        "c": c,
        "U": U,
        "L": L,
        "seed": seed,
        "imbalance": float(avg[0]),
        "imbalance_se": float(se[0]),
        "selected_fraction": float(avg[1] / avg[2]),
        "reference_energy": float(avg[3]),
        "actual_energy": float(avg[4]),
        "log_joint": float(avg[5]),
        "mass": float(avg[6]),
        "normalized_reference": float(avg[5] + math.log(avg[3])),
        "normalized_actual": float(avg[5] + math.log(avg[4])),
        "b_energy": float(avg[7]),
        "time_tail_diagnostic": max_tail,
        "factor_error": max_factor_error,
    }


if __name__ == "__main__":
    (Path(__file__).parents[1] / "output").mkdir(exist_ok=True)
    cases = [
        (5, 4, 3, 1),
        (9785245695, 17, 3, 1),
        (9785245695, 33, 3, 1),
        (28421783759099645432693444557934690303, 65, 3, 1),
        (28421783759099645432693444557934690303, 129, 3, 1),
        (1, 33, 3, 1),
        (5, 33, 3, -1),
        (13, 33, 5, 1),
    ]
    rows = []
    for n, m, a, c in cases:
        row = run(n, m, a, c)
        rows.append(row)
        print(json.dumps(row), flush=True)
    # Independent phases and doubled time resolution for the largest return.
    row = run(cases[4][0], 129, U=1024, L=16384, seed=176)
    rows.append(row)
    print(json.dumps(row), flush=True)
    (Path(__file__).parents[1] / "output" / "probe.json").write_text(
        json.dumps(rows, indent=2) + "\n"
    )
