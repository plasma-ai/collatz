"""First test of the exact dyadic/ternary reset gates on seeded edges."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
import json

from exact_checks import U, kick
from outputs import output_path
from seed_ledger import build, valuation


def run():
    g, _roots, _parent = build(14)
    counts = {
        "right_defect": 0,
        "left_cancellation": 0,
        "ternary_cancellation": 0,
        "all_negative_edges": 0,
    }
    max2 = (0, None)
    max3 = (0, None)
    examples = {}
    for s, es in g.items():
        for t, a, b in es:
            if s[1] >= 0 or t[1] >= 0:
                continue
            counts["all_negative_edges"] += 1
            d = s[0]
            ul, ur = (U(s), U(t))
            nu, nup = (valuation(ul, 2), valuation(ur, 2))
            kl, kr = (kick(s[2], a), kick(s[3], b))
            if d >= 2:
                if kr:
                    counts["right_defect"] += 1
                    if not nu == 1:
                        raise AssertionError("nu == 1")
                    if not ul % 8 == 3 * kr % 8:
                        raise AssertionError("ul % 8 == 3 * kr % 8")
                    examples.setdefault("right_defect", (s, t, a, b, nu, nup))
                elif kl:
                    if nu != d + 1:
                        if not nup == min(nu, d + 1) - b:
                            raise AssertionError("nup == min(nu, d + 1) - b")
                    else:
                        counts["left_cancellation"] += 1
                        examples.setdefault("left_cancellation", (s, t, a, b, nu, nup))
                elif nup != nu - b:
                    raise AssertionError("nup == nu - b")
            us, ut = (valuation(ul, 3), valuation(ur, 3))
            if not ut >= 1:
                raise AssertionError("ut >= 1")
            J = (kr - kl * 2**d) // 3
            if J == 0:
                if not us == ut - 1:
                    raise AssertionError("us == ut - 1")
            else:
                tau = valuation(abs(J), 3)
                if not tau <= 1 + valuation(2**d - 1, 3):
                    raise AssertionError("tau <= 1 + valuation(2 ** d - 1, 3)")
                if ut - 1 != tau:
                    if not us == min(ut - 1, tau):
                        raise AssertionError("us == min(ut - 1, tau)")
                else:
                    counts["ternary_cancellation"] += 1
                    examples.setdefault(
                        "ternary_cancellation", (s, t, a, b, us, ut, tau)
                    )
            if nup - nu > max2[0]:
                max2 = (nup - nu, (s, t, a, b, nu, nup))
            if us - ut > max3[0]:
                max3 = (us - ut, (s, t, a, b, us, ut))
    result = {
        "counts": counts,
        "examples": examples,
        "max_forward_dyadic_jump": max2,
        "max_inverse_ternary_jump": max3,
    }
    output_path("reset_gates.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)


if __name__ == "__main__":
    run()
