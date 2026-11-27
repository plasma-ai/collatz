"""Exact first tests for the fixed-window slack bank; no convergence inference.

Fourth powers keep bank comparisons
rational. Decimal output is diagnostic, not a certificate.
"""

from fractions import Fraction as F
from functools import lru_cache
import json

from .finite_centers import require, trajectory


@lru_cache(maxsize=None)
def parity_floor(x, depth):
    if depth == 0:
        return F(1)
    r = ((x + 1) & -(x + 1)).bit_length() - 1
    next_x = (3**r * ((x + 1) // 2**r) - 1) // 2
    return 1 + F(2, 3)**r * (2 * parity_floor(next_x, depth - 1) - 1)


def induced_bank_checks():
    checked = 0
    for x in range(1, 2001):
        next_x = (3 * x + 1) // 2 if x % 2 else x // 2
        for depth in range(1, 5):
            phi = parity_floor(x, depth)
            require(1 < phi <= 2**depth, "bounded state-dependent parity floor")
            require(phi > parity_floor(x, depth - 1), "nested parity floors")
            gain = (1 + 2 * parity_floor(next_x, depth)) / 3 - phi if x % 2 else (
                2 * parity_floor(next_x, depth) - phi)
            require(gain >= 0 and (gain == 0) == bool(x % 2),
                    "state-dependent bank monotonicity")
            checked += 1
    witnesses = []
    for z, n in ((F(44), 6), (F(50), 11)):
        mask = []
        for j in range(2, int(z) + 1, 3):
            x, _, lam, theta = trajectory(j, n)[-1]
            if theta > z:
                continue
            y = lam * z - x
            first = next((depth for depth in range(65) if parity_floor(x, depth) > y), None)
            require(first is not None, "finite test only: induced bank covers witness source")
            deficit = parity_floor(x, first) - y
            # Global bank coefficient depends on the even count, not on the
            # total number of odd steps in the lookahead window.
            require(lam <= 2**first * lam / deficit, "induced bank domination")
            mask.append({"m": j, "first_even_depth": first, "deposit_fourth": str(lam / deficit)})
        witnesses.append({"z": str(z), "n": n, "complete_mask": mask})
    return {"one_step_checks": checked, "fixed_cut_certificates": witnesses}


def long_prefix_bank(m, horizon):
    rows = trajectory(m, horizon)
    z = rows[-1][3]
    depth = 4
    previous_gap = None
    first_paid = None
    for n, (x, _, lam, theta) in enumerate(rows):
        phi = parity_floor(x, depth)
        gap = theta + phi / lam - z
        if previous_gap is not None:
            require(gap >= previous_gap, "same-source long-prefix bank monotonicity")
        previous_gap = gap
        if gap > 0:
            first_paid = n if first_paid is None else first_paid
            if theta <= z:
                require(lam * gap <= 2**depth, "same-source terminal bank domination")
    return {"m": m, "H": horizon, "even_depth": depth,
            "first_paid": first_paid, "checks": horizon + 1,
            "scope": "one fixed source, not a complete large companion mask"}


def source_window(m, z, horizon, lookaheads=(0, 1, 4, 8, 16, 32)):
    rows = trajectory(m, horizon + max(lookaheads))
    entry = None
    exit_time = None
    identities = 0
    bank_checks = 0
    finite_windows = 0
    for n in range(horizon + 1):
        x, _, lam, theta = rows[n]
        slack = lam * z - x
        rho = theta + 1 / lam
        require(slack == lam * (z - theta), "exact source-window slack")
        if theta > z and exit_time is None:
            exit_time = n
        if 0 <= slack < 1:
            if entry is None:
                entry = {"n": n, "slack": str(slack), "deposit_fourth": str(1 / (rho - z))}
            bank4 = 1 / (rho - z)
            require(bank4 >= lam, "bank dominates surviving atom fourth power")
        if n < horizon:
            xx, _, ll, tt = rows[n + 1]
            bit = x % 2
            next_slack = ll * z - xx
            next_rho = tt + 1 / ll
            require(next_slack == ((3 if bit else 1) * slack - bit) / 2,
                    "slack recurrence")
            require(next_rho - rho == (1 - bit) / lam, "upper-center even carry")
            if 0 <= slack < 1 and 0 <= next_slack < 1:
                next_bank4 = 1 / (next_rho - z)
                require(next_bank4 <= bank4, "paid strip bank monotonicity")
                require((next_bank4 == bank4) == bool(bit), "bank equality exactly at odd input")
                bank_checks += 1
            identities += 1
        for length in lookaheads:
            future_x, _, future_lam, future_theta = rows[n + length]
            psi = (future_x + 1) * lam / future_lam - x
            even_sum = 1 + sum((lam / rows[k][2] for k in range(n, n + length)
                                if rows[k][0] % 2 == 0), F(0))
            require(psi == even_sum and 1 <= psi <= 2**length,
                    "finite-window floor with all even carries")
            deficit = psi - slack
            require(deficit == lam * (future_theta + 1 / future_lam - z),
                    "lookahead terminal endpoint retained")
            if deficit > 0:
                bank4 = lam / deficit
                # At or after the lookahead endpoint, any surviving atom is
                # in the paid strip. Before it use the exact finite prefix.
                for k in range(n + length, min(horizon, n + length + 8) + 1):
                    if rows[k][3] <= z:
                        require(rows[k][2] <= bank4, "lookahead all-later strip payment")
                finite_windows += 1
    return {"m": m, "z": str(z), "H": horizon, "entry": entry, "exit": exit_time,
            "identities": identities, "paid_bank_transitions": bank_checks,
            "positive_finite_window_deficits": finite_windows}


def complete_cut(z, n):
    cap = z.numerator // z.denominator
    require(cap < 10000, "bounded complete source population")
    output = []
    for j in range(2, cap + 1, 3):
        rows = trajectory(j, n + 64)
        x, _, lam, theta = rows[n]
        if theta > z:
            continue
        slack = lam * z - x
        flags = []
        for length in (0, 1, 4, 8, 16, 32, 64):
            xx, _, ll, _ = rows[n + length]
            psi = (xx + 1) * lam / ll - x
            flags.append(psi > slack)
        output.append({"m": j, "slack": str(slack), "paid_with_lookahead": flags})
    return {"z": str(z), "n": n, "complete_mask": output,
            "lookahead_lengths": [0, 1, 4, 8, 16, 32, 64]}


def moving_query():
    anchor = trajectory(2, 22)
    z, zn = anchor[21][3], anchor[22][3]
    records = []
    for j in (2, 41):
        rows = trajectory(j, 22)
        x, _, lam, theta = rows[21]
        xx, _, ll, tt = rows[22]
        gap = theta + 1 / lam - z
        gap_next = tt + 1 / ll - zn
        require(gap_next == gap + (1 - x % 2) / lam - (zn - z),
                "full moving-query debit")
        if j == 2:
            require(gap == 1 / lam and gap_next == 1 / ll,
                    "anchor bank exactly own atom")
            require(1 / gap_next > 1 / gap, "positive anchor bank query cost")
        records.append({"j": j, "old_gap": str(gap), "new_gap": str(gap_next),
                        "old_membership": theta <= z, "new_membership": tt <= zn})
    return records


def all_odd():
    output = []
    for length in (22, 55, 120):
        m = 2**length - 1
        rows = trajectory(m, length + 1)
        z = m + 1
        for n in range(length + 1):
            x, _, lam, _ = rows[n]
            require(lam * z - x == 1, "all-odd critical slack persists")
        require(rows[length][0] % 2 == 0, "ordinary integer first even input")
        x, _, lam, theta = rows[length + 1]
        require(lam * z - x == F(1, 2), "post-burst strip entry")
        require(1 / (theta + 1 / lam - z) == F(3, 2)**length,
                "exact growing translated deposit")
        first_lookahead = (x + 1) / lam - m
        require(first_lookahead == 1 + F(2, 3)**length,
                "mandatory-even finite-window repair")
        output.append({"H": length, "m": str(m), "z": str(z),
                       "entry": length + 1, "deposit_fourth": str(F(3, 2)**length)})
    return output


def main():
    result = {"fixed_cuts": [], "original_terminal_queries": []}
    for z in (44, 50):
        for m in range(2, z + 1, 3):
            result["fixed_cuts"].append(source_window(m, F(z), 120))
    for m in (27, 31):
        canonical = (3 * m + 1) // 2
        for horizon in (22, 55):
            own = trajectory(m, horizon)[-1]
            shifted = trajectory(canonical, horizon - 1)[-1]
            require(own[3] * F(3, 2) == shifted[3], "original terminal source phase")
            z = shifted[3]
            result["original_terminal_queries"].append(
                source_window(canonical, z, horizon - 1))
            result["original_terminal_queries"].append(complete_cut(z, horizon - 1))
    result["no_exit_witnesses"] = [complete_cut(F(44), 6), complete_cut(F(50), 11)]
    result["moving_two_forty_one"] = moving_query()
    result["translated_all_odd"] = all_odd()
    result["induced_even_window_banks"] = induced_bank_checks()
    result["long_fixed_sources"] = [long_prefix_bank(m, horizon)
                                    for m in (27, 31) for horizon in (400, 2000)]
    # The minus cycle does not obey the positive slack recurrence: its carry
    # has the opposite sign, and its center need not be monotone.
    minus = trajectory(5, 3, carry=-1)
    require(minus[-1][0] == 5 and minus[-1][2] == F(9, 8), "minus control cycle")
    require(minus[-1][3] < minus[0][3], "minus center decreases")
    require((-1 + 2 * parity_floor(7, 1)) / 3 - parity_floor(5, 1) == -F(92, 81),
            "minus cycle refutes positive parity-floor monotonicity")
    # Exact lower brackets for the actual two fair branch weights.
    five_odd_lower, even_lower = F(1257, 1000), F(21, 25)
    require(five_odd_lower**4 < F(5, 2), "five-map odd branch lower bracket")
    require(even_lower**4 < F(1, 2), "even branch lower bracket")
    require((five_odd_lower + even_lower) / 2 > 1, "five-map fair-reference loss")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
