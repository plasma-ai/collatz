"""Exact finite tests: complete n=27 paid bank and arithmetic GE_bin maps.

All arithmetic is integral
or Fraction. These are finite tests, not evidence for an infinite supplier.
"""

import argparse
import itertools
import json
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parents[1] / "output"


def check(condition, message):
    if not condition:
        raise RuntimeError(message)


def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2


def odds(seed, count):
    p, states = [], []
    x, t = seed, 0
    while len(p) < count:
        if x % 2:
            p.append(t)
            states.append(x)
        x = step(x)
        t += 1
    return p, states


def cycle_entry(seed):
    x, t, k = seed, 0, 0
    while x != 1:
        check(t < 10000, "unproved convergence used by control")
        k += x % 2
        x = step(x)
        t += 1
    return t, k


def run_lengths(p):
    ans = [0] * len(p)
    first = 0
    while first < len(p):
        last = first
        while last + 1 < len(p) and p[last + 1] == p[last] + 1:
            last += 1
        for j in range(first, last + 1):
            ans[j] = last - first + 1
        first = last + 1
    return ans


def guards(p, q, runs, K):
    sigma = {p[0]: q[0]}
    erased = []
    for k in range(1, K + 1):
        g, h = p[k] - p[k - 1] - 1, q[k] - q[k - 1] - 1
        for t in range(p[k - 1] + 1, p[k]):
            sigma[t] = q[k - 1] + min(t - p[k - 1], h + 1)
        sigma[p[k]] = q[k]
        if g > 0 and h == 0:
            erased.append([k, p[k - 1], p[k], runs[k - 1], runs[k]])
    lag = [sigma[t] - t for t in range(p[K] + 1)]
    peak, drawdown = lag[0], 0
    for delta in lag:
        drawdown = max(drawdown, peak - delta)
        peak = max(peak, delta)
    guard = max((max(row[3:]) for row in erased), default=0)
    return drawdown, guard, erased


def bank():
    n, K = 27, 16
    p, xs = odds(n, 128)
    runs = run_lengths(p)
    hn = Fraction(2 ** p[K] * xs[K], 3 ** K)
    rows = []
    t1n, k1n = cycle_entry(n)
    for m in range(1, n):
        q, ys = odds(m, 128)
        qp = qm = 0
        for k in range(K):
            diff = 2 ** q[k] - 2 ** p[k]
            qp = 3 * qp + max(diff, 0)
            qm = 3 * qm + max(-diff, 0)
        qp, qm = Fraction(qp, 3 ** K), Fraction(qm, 3 ** K)
        hm = Fraction(2 ** q[K] * ys[K], 3 ** K)
        check(hm - hn == m - n + qp - qm, "height-charge identity")
        drawdown, guard, erased = guards(p, q, runs, K)
        t1, k1 = cycle_entry(m)
        check(t1 - 2 * k1 > t1n - 2 * k1n, "eventual positive charge growth")
        settled = max(k1, k1n)
        whole_C, whole_V, whole_erased = guards(p, q, runs, settled)
        check(xs[settled] == ys[settled] == 1, "certified common cycle phase")
        check(all(p[j + 1] - p[j] == q[j + 1] - q[j] == 2
                  for j in range(settled, 127)), "periodic tails of guard calculation")
        rows.append(dict(m=m, q=q[K], H=str(hm), Qplus=str(qp), Qminus=str(qm),
                         C=drawdown, V=guard, erased=erased,
                         fails_C1=drawdown > 1, fails_V3=guard > 3,
                         factor_two_pass=hm <= 2 * hn,
                         eventual_Qplus="infinity", t1=t1, k1=k1,
                         whole_C=whole_C, whole_V=whole_V, whole_erased=whole_erased,
                         cycle_coefficient=str(Fraction(2) ** (t1 - 2 * k1))))
    check(p[K] == 21 and xs[K] == 593, "n27 odd-clock witness")
    check(all(not row["factor_two_pass"] for row in rows), "full paid bank fails")
    check(min(Fraction(row["H"]) for row in rows) == Fraction(4 ** K, 3 ** K),
          "least height is the cycle source")
    result = dict(n=n, K=K, p=p[K], Hn=str(hn), input_cycle=[t1n, k1n], members=rows)
    (HERE / "paid_bank.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: v for k, v in result.items() if k != "members"}))
    print("m q H Q+ Q- C V failures(C1,V3) whole(C,V)")
    for row in rows:
        print(*(row[k] for k in ("m", "q", "H", "Qplus", "Qminus", "C", "V")),
              (row["fails_C1"], row["fails_V3"]), (row["whole_C"], row["whole_V"]))


def local_rules():
    results = []
    for w in (1, 2, 3):
        passing = []
        for bits in itertools.product((0, 1), repeat=2 ** w):
            affine = True
            for i in range(w):
                for j in range(i + 1, w):
                    for mask in range(2 ** w):
                        if mask & ((1 << i) | (1 << j)):
                            continue
                        if bits[mask] - bits[mask | (1 << i)] - bits[mask | (1 << j)] + bits[mask | (1 << i) | (1 << j)]:
                            affine = False
            if affine:
                passing.append("".join(map(str, bits)))
        check(len(passing) == 2 + 2 * w, "Boolean affine classification")
        results.append(dict(window=w, tested=2 ** (2 ** w), affine=passing,
                            positive_slopes=[str(Fraction(243, 128) ** j) for j in range(w)]))
    (HERE / "local_rules.json").write_text(json.dumps(results, indent=2) + "\n")
    print(json.dumps(results, indent=2))


def ceildiv(a, b):
    return -((-a) // b)


def arithmetic_map(M, a, D):
    """Test all possible offsets for alpha=a/D, with D dividing 128*M.

    State=(input source modulo odd M, current input block). Output blocks
    must also be M0/M1. Whole-cylinder integrality and the bounded-offset
    interval of width <1 force at most one offset at each state.
    """
    carries = (287, 251)  # 1101110, 1110110; x, not shifted x+1
    inv128 = pow(128, -1, M) if M > 1 else 0
    input_res = [(-c * pow(243, -1, 128)) % 128 for c in carries]
    low = ceildiv(a * min(carries) - D * max(carries), 115)
    high = (a * max(carries) - D * min(carries)) // 115
    check(high - low < D, "offset uniqueness interval")
    b = {}
    for r in range(M):
        for e in (0, 1):
            x0 = input_res[e] + 128 * (((r - input_res[e]) * inv128) % M)
            residue = (-a * x0) % D
            value = residue + D * ceildiv(low - residue, D)
            if value > high:
                return None
            b[r, e] = value
    for r in range(M):
        for e in (0, 1):
            rnext = ((243 * r + carries[e]) * inv128) % M
            for f in (0, 1):
                out = 128 * b[rnext, f] - 243 * b[r, e] + a * carries[e]
                if out not in [D * c for c in carries]:
                    return None
    return {f"{r},{e}": str(Fraction(value, D)) for (r, e), value in b.items()}


def arithmetic_rules(moduli):
    results = []
    for M in moduli:
        check(M % 2 == 1, "odd modulus required")
        D = 128 * M
        successes = []
        for a in range(1, D):
            candidate = arithmetic_map(M, a, D)
            if candidate is not None:
                successes.append(dict(alpha=str(Fraction(a, D)), offsets=candidate))
        identity = arithmetic_map(M, D, D)
        forward = arithmetic_map(M, 243 * M, D)
        check(identity is not None and set(identity.values()) == {"0"}, "identity calibration")
        check(forward is not None, "one-block forward calibration")
        check(not successes, "unexpected contracting map: inspect, do not discard")
        results.append(dict(modulus=M, slopes_tested=D - 1, contractions=successes,
                            identity="pass", block_shift="pass"))
        print(json.dumps(results[-1]), flush=True)
    (HERE / "arithmetic_rules.json").write_text(json.dumps(results, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("bank", "local", "arithmetic"))
    parser.add_argument("moduli", nargs="*", type=int)
    args = parser.parse_args()
    if args.mode == "bank":
        bank()
    elif args.mode == "local":
        local_rules()
    else:
        arithmetic_rules(args.moduli or [1, 3, 5, 9, 23, 27, 115])
