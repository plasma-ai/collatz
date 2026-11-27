"""Exact first test of the unbounded balanced-order lemma."""

import json
from pathlib import Path

from util import boundary, module
from util.boundary import require

from .nonlinear import digits

EVID = Path(__file__).resolve().parent.parent
ROOT = boundary.ROOT
BASE = boundary.BASE
HERE = EVID / "output" / "auxiliaries"


def order_error(row, code):
    A, B = row
    for n in range(len(code)):
        e = sum((B[j] * code[n - j] for j in range(min(n + 1, len(B))))) - (
            A[n] if n < len(A) else 0
        )
        if e:
            return n
    return None


def main():
    t1, _, _ = digits(1, 3, 2, 1024)
    lac = [int(n > 0 and n & n - 1 == 0) for n in range(1024)]
    thue = [n.bit_count() % 2 for n in range(1024)]
    fourth = [int(n in {1, 4, 16, 64, 256}) for n in range(1024)]
    out = []
    for name, code in [
        ("T1", t1),
        ("powers_of_two", lac),
        ("Thue_Morse", thue),
        ("powers_of_four", fourth),
    ]:
        for m in (17, 33, 65, 97):
            rows, ds, _, _ = module.build(tuple(code[:m]))
            i = min(range(2), key=lambda j: ds[j])
            ell = ds[i]
            h = order_error(rows[i], code)
            require(h is not None and h >= m, "h is not None and h >= m")
            n = 2 * (h - ell)
            require(n >= m and n <= len(code), "n >= m and n <= len(code)")
            _, newds, _, _ = module.build(tuple(code[:n]))
            require(newds == [n // 2, n // 2], "newds == [n // 2, n // 2]")
            out.append(
                {
                    "code": name,
                    "m": m,
                    "degrees": ds,
                    "lower_degree": ell,
                    "error_order": h,
                    "predicted_balanced_order": n,
                    "actual_degrees": newds,
                }
            )
    periodic = tuple(map(int, "000101100" * 120))
    rows, ds, _, _ = module.build(periodic[:32])
    i = min(range(2), key=lambda j: ds[j])
    require(
        order_error(rows[i], periodic) is None, "order_error(rows[i], periodic) is None"
    )
    out.append(
        {
            "code": "periodic",
            "m": 32,
            "degrees": ds,
            "tested_exact_error_zero_terms": len(periodic),
        }
    )
    (HERE / "balanced.json").write_text(json.dumps(out, indent=2) + "\n")
