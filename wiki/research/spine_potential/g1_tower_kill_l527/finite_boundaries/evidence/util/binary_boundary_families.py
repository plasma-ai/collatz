"""Exact families testing nonlinear finite-word repairs to the H1 supplier."""
from __future__ import annotations

import importlib.util
import json
from fractions import Fraction
from pathlib import Path

MODULE_DIR = Path(__file__).resolve().parent
BASE = MODULE_DIR.parent / 'output'
BASE.mkdir(exist_ok=True)
spec = importlib.util.spec_from_file_location("drift", MODULE_DIR / "binary_features.py")
drift = importlib.util.module_from_spec(spec)
spec.loader.exec_module(drift)
CHECKS = 0


def check(test: bool, description: str) -> None:
    global CHECKS
    CHECKS += 1
    if not test:
        raise AssertionError(description)


def prefix(n: int, zero_cost: Fraction) -> Fraction:
    score = Fraction(0)
    best = score
    for j in range(n.bit_length()):
        score += 1 if (n >> j) & 1 else -zero_cost
        best = max(best, score)
    return best


def advance(n: int, count: int) -> int:
    for _ in range(count):
        n = drift.step(n)
    return n


def exact_duals() -> list[dict]:
    records = json.loads((MODULE_DIR.parent / "assets" / "finite_duals.json").read_text())
    check(len(records) == 5 and {(r["width"], r["cutoff"]) for r in records}
          == {(1, 2), (2, 3), (3, 4), (4, 4), (4, 8)},
          "exact dual asset coverage")
    verified = []
    for record in records:
        dual = record.get("dual")
        if not dual:
            continue
        q = 1 << record["width"]
        delta = [Fraction(0)] * (3 * q)
        total = Fraction(0)
        reward = Fraction(0)
        for item in dual:
            n, w = item["n"], Fraction(item["weight"])
            check(n > 0 and w > 0, "positive actual finite inputs")
            check(drift.step(n) == item["next"], "actual shortcut step")
            check(int(drift.v2(n + 1) >= record["cutoff"]) == item["reward"],
                  "actual checkpoint depth")
            old = drift.features(n, record["width"])
            new = drift.features(item["next"], record["width"])
            delta = [z + w * (b - a) for z, a, b in zip(delta, old, new)]
            total += w
            reward += w * item["reward"]
        check(total == 1, "dual weights sum to one")
        check(all(v >= 0 for v in delta[:q]), "count-coordinate slack")
        check(all(v == 0 for v in delta[q:]), "both boundary terms cancel")
        check(reward == Fraction(record["exact_lower_bound"]), "dual lower rate")
        check(reward > Fraction(2, 5), "supplier threshold is defeated")
        verified.append({"width": record["width"], "cutoff": record["cutoff"],
                         "support": len(dual), "lower_bound": str(reward)})
    return verified


def one_step_families() -> list[dict]:
    rows = []
    for d in (4, 8, 16):
        for length in (20, 40, 80, 160):
            m = ((1 << length) - 1) // 3
            n = (m << d) - 1
            y = drift.step(n)
            check(drift.v2(n + 1) == d, "exact initial depth")
            check(y == (1 << (d + length - 1)) - (1 << (d - 1)) - 1,
                  "one-step full carry formula")
            values = {}
            for zero_cost in (Fraction(1, 2), Fraction(1), Fraction(2)):
                before, after = prefix(n, zero_cost), prefix(y, zero_cost)
                check(after - before > Fraction(length, 3), "unbounded prefix-potential gain")
                values[str(zero_cost)] = [str(before), str(after), str(after - before)]
            rows.append({"depth": d, "length": length, "values": values})
    return rows


def batched_families() -> list[dict]:
    rows = []
    for d in (2, 3, 4, 5, 6):
        period = 2 * 3 ** (d - 1)
        for repeats in (2, 4, 8):
            length = period * repeats
            m = ((1 << length) - 1) // 3**d
            n = (m << d) - 1
            check(3**d * m == (1 << length) - 1, "exact repunit numerator")
            check(m % 2 == 1 and drift.v2(n + 1) == d, "exact bank and depth")
            exit_state = advance(n, d)
            check(exit_state == (1 << length) - 2, "complete odd run")
            next_anchor = drift.step(exit_state)
            check(next_anchor == (1 << (length - 1)) - 1, "one even reset")
            check(drift.v2(exit_state) == 1, "exact gap")
            before, after = prefix(n, Fraction(1)), prefix(next_anchor, Fraction(1))
            check(before <= d + period, "bounded prefix imbalance before the batch")
            check(after == length - 1, "terminal prefix imbalance")
            # One period of 1/3^d is balanced: 2^(period/2)=-1 modulo 3^d.
            check(pow(2, period // 2, 3**d) == 3**d - 1, "complementary half-period")
            rows.append({"depth": d, "period": period, "length": length,
                         "batch_steps": d + 1, "before": str(before),
                         "after": str(after), "gain": str(after - before)})
    return rows


def prefix_reverse_drift() -> list[dict]:
    rows = []
    # A period with one zero is sent by multiplication by three to a period
    # with two zeros. This defeats the height-minus-prefix-imbalance repair.
    period = 8
    modulus = 2**period - 1
    block = modulus - 2
    check((3*block) % modulus == modulus-6, "one zero becomes two per period")
    for length in (40, 80, 160, 320):
        m = block * ((2**length-1)//modulus)
        d = 8
        n = 2**d*m-1
        y = drift.step(n)
        check(drift.v2(n+1) == d, "reverse family has actual deep starting state")
        for cost in (Fraction(1,2), Fraction(1), Fraction(2)):
            before, after = prefix(n,cost), prefix(y,cost)
            # Exact finite lower bound on the unbounded loss in W itself.
            check(before-after >= (1+cost)*length/period - 10,
                  "positive jump for negative prefix potential")
            rows.append({"length": length, "period": period, "depth": d,
                         "zero_cost": str(cost), "before": str(before),
                         "after": str(after), "W_change": str(after-before)})
    return rows


def modular_pattern_frequencies() -> list[dict]:
    rows = []
    for power in range(1, 9):
        modulus = 3**power
        period = 2 * 3**(power - 1)
        residues = []
        x = 1
        for _ in range(period):
            residues.append(x)
            x = 2 * x % modulus
        check(x == 1 and len(set(residues)) == period, "2 generates all units")
        for width in (1, 2, 3, 4):
            q = 1 << width
            counts = [0] * q
            for x in residues:
                counts[(q * x) // modulus] += 1
            check(sum(counts) == period, "all blocks counted")
            check(max(abs(Fraction(c, period) - Fraction(1, q)) for c in counts)
                  <= Fraction(2, period), "uniform periodic block discrepancy")
            rows.append({"power": power, "width": width, "counts": counts})
    return rows


def control_cycles() -> list[dict]:
    result = []
    for a, eta, seed in ((3, 1, 1), (3, -1, 5), (5, 1, 1), (5, 1, 13)):
        values = []
        x = seed
        for _ in range(100):
            if x in values:
                break
            values.append(x)
            x = drift.step(x, a, eta)
        check(x == seed, "stated positive cyclic control")
        for cutoff in (2, 3, 4, 8):
            reward = sum(drift.v2(n + 1) >= cutoff for n in values)
            for theta in (Fraction(1, 2), Fraction(1), Fraction(2)):
                change = sum(prefix(drift.step(n, a, eta), theta) - prefix(n, theta)
                             for n in values)
                check(change == 0, "finite potential telescopes on the whole cycle")
            result.append({"multiplier": a, "offset": eta, "cycle": values,
                           "cutoff": cutoff, "deep_fraction": str(Fraction(reward, len(values)))})
    return result


def main() -> None:
    out = {"exact_duals": exact_duals(), "one_step": one_step_families(),
           "reverse_prefix_drift": prefix_reverse_drift(),
           "whole_reset": batched_families(), "periodic_blocks": modular_pattern_frequencies(),
           "controls": control_cycles()}
    out["checks"] = CHECKS
    (BASE / "binary_boundary_families.json").write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps({"checks": CHECKS, "exact_duals": out["exact_duals"],
                      "one_step_examples": out["one_step"][-2:],
                      "whole_reset_examples": out["whole_reset"][-3:]}, indent=2))


if __name__ == "__main__":
    main()
