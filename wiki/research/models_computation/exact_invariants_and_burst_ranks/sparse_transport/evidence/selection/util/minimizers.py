"""Exact first test of the proposed two-sided/zero-block supplier.

All binary words through L=15; replay every minimizer including its letters.
Finite exhaustive diagnostic only. No asymptotic inference from this finite enumeration.
"""
from fractions import Fraction
from pathlib import Path
import json
import mixed

A, B = 3**40, 2**63
HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
CHECKS = 0


def require(ok, message):
    global CHECKS
    CHECKS += 1
    mixed.require(ok, message)


def zero_run(digits):
    best = current = 0
    for d in digits:
        current = current + 1 if d == 0 else 0
        best = max(best, current)
    return best


def run(limit=15):
    rows = []
    for length in range(1, limit+1):
        modulus = B**length
        inv = pow(A, -1, modulus)
        powers = [pow(B*inv, j, modulus) for j in range(length)]
        best = None
        low = []
        # Complement symmetry lets eps_0=0 cover both signs of W.
        for code in range(1, 1 << length):
            eps = [0] + [(code >> i) & 1 for i in range(length)]
            digits = [b-a for a, b in zip(eps, eps[1:])]
            w = (-inv*sum(p*d for p, d in zip(powers, digits))) % modulus
            if w > modulus//2:
                w = modulus-w
                eps = [1-e for e in eps]
                digits = [-d for d in digits]
            if best is None or w < best[0]:
                best = w, eps, digits
            if w < 2**(62*length):
                low.append(zero_run(digits))
        w, eps, digits = best
        states = [w]
        for d in digits:
            nxt, remainder = divmod(A*states[-1]+d, B)
            require(remainder == 0 and nxt > 0, "actual positive recurrence")
            states.append(nxt)
        carry = sum(d*B**j*A**(length-1-j) for j, d in enumerate(digits))
        require(B**length*states[-1]-A**length*w == carry, "two-prime identity")
        require(abs(carry) <= A**(length-1), "alternating carry bound")
        require(abs(Fraction(states[-1], A**length)-Fraction(w, B**length))
                <= Fraction(1, A*B**length), "normalized endpoints are redundant")
        drops = []
        for k in range(1, length+1):
            residue = w % B**k
            residue = min(residue, B**k-residue)
            if residue < 2**(62*k):
                drops.append(k)
        rows.append(dict(L=length, W=str(w), W_last=str(states[-1]),
                         eps=eps, digits=digits, longest_zero=zero_run(digits),
                         bits=w.bit_length(),
                         low62_count=len(low), low62_min_zero=min(low, default=None),
                         prefix62_drops=drops))
    output = dict(checks=CHECKS, rows=rows)
    (OUTPUT / "minimizers.json").write_text(json.dumps(output, indent=2)+"\n")
    for row in rows:
        print({k: row[k] for k in ('L', 'bits', 'longest_zero', 'low62_count',
                                 'low62_min_zero', 'prefix62_drops')})
    print("checks", CHECKS)


if __name__ == "__main__":
    run()
