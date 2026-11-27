"""Prove every final sampled-pencil equality as a literal local identity."""

from shared_exact import need, OUTPUT, UTIL
from fractions import Fraction as F
from pathlib import Path
import json

from source import strip

HERE = OUTPUT


def run():
    w = json.loads((HERE / "source190537.json").read_text())
    records = json.loads((HERE / "phase_reduction.json").read_text())[
        "remaining_replays"
    ]
    patterns = {}
    for item in records:
        i = item["anchor"]
        k, ell = item["thirds"]
        m, n = item["exponents"]
        left, right = min(i, k, ell), max(i, k, ell)
        affine = {i: (F(1), F(0))}
        for j in range(i, right):
            a, b = affine[j]
            affine[j + 1] = (3 * a / (1 << w[j]), (3 * b + 1) / (1 << w[j]))
        for j in range(i - 1, left - 1, -1):
            a, b = affine[j + 1]
            affine[j] = ((1 << w[j]) * a / 3, ((1 << w[j]) * b - 1) / 3)
        forms = []
        for j, e in ((k, m), (ell, n)):
            a, b = affine[j]
            t = max(0, -e - 1)
            f = e + 1 + t
            forms.append(
                ((1 << t) * (2 * a - 1) - (1 << f), (1 << t) * (2 * b + 1) - (1 << f))
            )
        A, B = forms[0]
        C, D = forms[1]
        need(A and C and A * D == B * C, "phase_aliases: A and C and (A * D == B * C)")
        ratio = C / A
        need(
            strip(ratio.numerator) == strip(ratio.denominator) == 1,
            "phase_aliases: strip(ratio.numerator) == strip(ratio.denominator) == 1",
        )
        key = (k - i, ell - i, m, n, tuple(w[left:right]))
        patterns[key] = dict(
            offsets=[k - i, ell - i],
            exponents=[m, n],
            word=w[left:right],
            first_form=[str(A), str(B)],
            second_form=[str(C), str(D)],
            second_over_first=str(ratio),
        )
    # The cross-block 121 alias is a shared-row difference: q/4, so it has
    # norm one at q=3 and norm five at q=5, for either sign of the forcing.
    controls = []
    for q in (3, 5):
        for c in (-1, 1):
            a, b = F(1), F(0)
            rows = [(a, b)]
            for e in (1, 2, 1):
                a, b = q * a / (1 << e), (q * b + c) / (1 << e)
                rows.append((a, b))
            p = (2 * rows[2][0] - 2, 2 * rows[2][1])
            r = (rows[3][0] - rows[1][0], rows[3][1] - rows[1][1])
            need(
                r[0] == F(q, 4) * p[0] and r[1] == F(q, 4) * p[1],
                "phase_aliases: r[0] == F(q, 4) * p[0] and r[1] == F(q, 4) * p[1]",
            )
            controls.append(dict(q=q, c=c, ratio=str(F(q, 4)), ratio_norm=strip(q)))
    out = dict(
        replays=len(records),
        distinct_patterns=list(patterns.values()),
        controls=controls,
        passed=True,
    )
    (HERE / "phase_aliases.json").write_text(json.dumps(out, indent=2) + "\n")
    print(
        json.dumps(
            dict(
                replays=len(records),
                patterns=len(patterns),
                controls=controls,
                passed=True,
            )
        )
    )
