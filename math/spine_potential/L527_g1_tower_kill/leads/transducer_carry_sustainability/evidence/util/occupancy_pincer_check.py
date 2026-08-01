#!/usr/bin/env python3
"""Exact certificate for the occupancy--residue pincer.

The driver uses integer and Fraction arithmetic only.  It validates the
constant inequalities in derivation.md, finite cross-checks, and mutation
controls.  It does not claim to machine-prove the prose reductions.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import platform
import sys
from dataclasses import dataclass, replace
from fractions import Fraction
from pathlib import Path
from typing import Any


K0 = 4000
R = Fraction(3, 2)


@dataclass(frozen=True)
class Config:
    theta_num: int = 49
    theta_den: int = 50
    rho_num: int = 3
    rho_den: int = 5
    q_num: int = 197
    q_den: int = 100
    product_slack: int = 2
    residue_slack_num: int = 1
    residue_slack_den: int = 1

    @property
    def q(self) -> Fraction:
        return Fraction(self.q_num, self.q_den)

    @property
    def residue_slack(self) -> Fraction:
        return Fraction(self.residue_slack_num, self.residue_slack_den)


def compact_fraction(x: Fraction) -> dict[str, Any]:
    """Describe an exact fraction without decimal conversion of huge ints."""
    return {
        "sign": (x > 0) - (x < 0),
        "numerator_bits": abs(x.numerator).bit_length(),
        "denominator_bits": x.denominator.bit_length(),
    }


def comparison(name: str, lhs: Fraction, rhs: Fraction, relation: str) -> dict[str, Any]:
    if relation == "<":
        passed = lhs < rhs
    elif relation == "<=":
        passed = lhs <= rhs
    elif relation == ">":
        passed = lhs > rhs
    elif relation == ">=":
        passed = lhs >= rhs
    else:  # pragma: no cover - programmer error
        raise ValueError(relation)
    return {
        "name": name,
        "pass": passed,
        "relation": relation,
        "lhs": compact_fraction(lhs),
        "rhs": compact_fraction(rhs),
        "difference_lhs_minus_rhs": compact_fraction(lhs - rhs),
    }


def ceil_nth_root(x: int, n: int) -> int:
    if x < 0 or n <= 0:
        raise ValueError("ceil_nth_root domain")
    if x <= 1:
        return x
    lo = 0
    hi = 1 << ((x.bit_length() + n - 1) // n)
    while pow(hi, n) < x:
        hi <<= 1
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if pow(mid, n) >= x:
            hi = mid
        else:
            lo = mid
    return hi


def n_sequence(k_max: int) -> list[int]:
    ns = [0] * (k_max + 2)
    ns[1] = 1
    for k in range(1, k_max + 1):
        ns[k + 1] = (3 * ns[k] + 1) // 2
    return ns


def residue_ceiling_check(slack: Fraction) -> tuple[bool, dict[str, Any]]:
    checked = 0
    for s in range(1, 7):
        modulus = 1 << s
        for length in range(1, 2 * modulus + 3):
            for start in range(modulus):
                counts = [0] * modulus
                for value in range(start, start + length):
                    counts[value % modulus] += 1
                checked += modulus
                bound = Fraction(length, modulus) + slack
                for residue, count in enumerate(counts):
                    if Fraction(count) > bound:
                        return False, {
                            "checked_residue_cases_before_failure": checked,
                            "witness": {
                                "s": s,
                                "modulus": modulus,
                                "start": start,
                                "length": length,
                                "residue": residue,
                                "count": count,
                                "bound_num": bound.numerator,
                                "bound_den": bound.denominator,
                            },
                        }
    return True, {"checked_residue_cases": checked, "max_s": 6}


def small_entropy_enumeration(rho_num: int, rho_den: int, q: Fraction) -> tuple[bool, dict[str, Any]]:
    rows = []
    all_pass = True
    for s in range(1, 41):
        tail = sum(
            math.comb(s, j)
            for j in range(s + 1)
            if rho_den * j >= rho_num * s
        )
        ok = Fraction(tail) <= q**s
        all_pass &= ok
        rows.append({"s": s, "tail": tail, "pass": ok})
    digest = hashlib.sha256(json.dumps(rows, sort_keys=True).encode()).hexdigest()
    return all_pass, {"s_max": 40, "rows_sha256": digest, "last_row": rows[-1]}


def evaluate_core(cfg: Config) -> dict[str, dict[str, Any]]:
    a, b = cfg.theta_num, cfg.theta_den
    u, v = cfg.rho_num, cfg.rho_den
    eta = b - a
    q = cfg.q
    if not (0 <= a <= b and 0 < u < v and q > 0):
        raise ValueError("invalid configuration")

    predicates: dict[str, dict[str, Any]] = {}

    # N22 entropy base: B^v = v^v/(u^u (v-u)^(v-u)).
    entropy_power = Fraction(v**v, (u**u) * ((v - u) ** (v - u)))
    c = comparison("P1_ENTROPY_BASE", q**v, entropy_power, ">")
    c["exact_entropy_power"] = {
        "numerator": entropy_power.numerator,
        "denominator": entropy_power.denominator,
    }
    predicates[c["name"]] = c

    # C1, after raising to theta_den; ratio proves all k >= K0.
    c1_base = comparison(
        "C1_base",
        Fraction(2 * K0, 3) ** b,
        R ** (a * (K0 - 1)),
        "<=",
    )
    c1_ratio = comparison(
        "C1_step_ratio",
        (R**a) * Fraction(K0, K0 + 1) ** b,
        Fraction(1),
        ">",
    )
    predicates["P2_PRODUCT_THRESHOLD"] = {
        "name": "P2_PRODUCT_THRESHOLD",
        "pass": c1_base["pass"] and c1_ratio["pass"],
        "base": c1_base,
        "monotone_step_1": c1_ratio,
    }

    # C2, generalized so theta mutations rebuild the proof object.
    lcm = math.lcm(b, v)
    n_power = lcm * eta // b
    rho_power = lcm * u // v
    total_slack = 2 * cfg.product_slack  # y < 2 n_k, product <= slack
    c2_bases = []
    for k in (K0, K0 + 1):
        s = (k + 1) // 2
        lhs = Fraction(2) ** (lcm * s)
        rhs = (
            Fraction(total_slack) ** lcm
            * Fraction(2) ** n_power
            * R ** (n_power * (k - 1))
            * Fraction(3) ** (rho_power * s)
        )
        c2_bases.append(comparison(f"C2_base_k{k}", lhs, rhs, ">"))
    c2_ratio = comparison(
        "C2_step2_growth",
        Fraction(2) ** lcm,
        R ** (2 * n_power) * Fraction(3) ** rho_power,
        ">",
    )
    predicates["P3_PARITY_FORCE"] = {
        "name": "P3_PARITY_FORCE",
        "pass": all(x["pass"] for x in c2_bases) and c2_ratio["pass"],
        "theta": [a, b],
        "rho": [u, v],
        "lcm": lcm,
        "n_power": n_power,
        "rho_power": rho_power,
        "bases": c2_bases,
        "monotone_step_2": c2_ratio,
    }

    # C3, checked on the two parity chains.
    c3_bases = []
    c3_ratios = []
    for k in (K0, K0 + 1):
        s = (k + 1) // 2
        c3_bases.append(
            comparison(
                f"C3_base_k{k}",
                Fraction(4 * k * k) * (q / 2) ** s,
                Fraction(1),
                "<",
            )
        )
        c3_ratios.append(
            comparison(
                f"C3_step2_ratio_k{k}",
                (q / 2) * Fraction((k + 2) ** 2, k**2),
                Fraction(1),
                "<",
            )
        )
    predicates["P4_NODIP_RESIDUE_TERM"] = {
        "name": "P4_NODIP_RESIDUE_TERM",
        "pass": all(x["pass"] for x in c3_bases + c3_ratios),
        "bases": c3_bases,
        "monotone_step_2": c3_ratios,
    }

    # C4, again on the two parity chains.
    c4_bases = []
    c4_ratios = []
    for k in (K0, K0 + 1):
        s = (k + 1) // 2
        c4_bases.append(
            comparison(
                f"C4_base_k{k}",
                Fraction(8 * k * k) * q**s,
                R ** (k - 1),
                "<",
            )
        )
        c4_ratios.append(
            comparison(
                f"C4_step2_ratio_k{k}",
                q * Fraction((k + 2) ** 2, k**2),
                R**2,
                "<",
            )
        )
    predicates["P5_NODIP_WORD_TERM"] = {
        "name": "P5_NODIP_WORD_TERM",
        "pass": all(x["pass"] for x in c4_bases + c4_ratios),
        "bases": c4_bases,
        "monotone_step_2": c4_ratios,
    }

    # C5, raised to theta_den.
    c5_base = comparison(
        "C5_base",
        Fraction(16 * K0**3) ** b,
        R ** (eta * (K0 - 1)),
        "<",
    )
    c5_ratio = comparison(
        "C5_step_ratio",
        R**eta * Fraction(K0, K0 + 1) ** (3 * b),
        Fraction(1),
        ">",
    )
    predicates["P6_DIP_CAPACITY"] = {
        "name": "P6_DIP_CAPACITY",
        "pass": c5_base["pass"] and c5_ratio["pass"],
        "base": c5_base,
        "monotone_step_1": c5_ratio,
    }

    # The geometric-series payment for the +1 product.
    geom_worst = Fraction(1, 1 - Fraction(1, 2))
    c7 = comparison(
        "P7_SIGN_SITE_SLACK",
        Fraction(cfg.product_slack),
        geom_worst,
        ">=",
    )
    predicates[c7["name"]] = c7

    residue_ok, residue_details = residue_ceiling_check(cfg.residue_slack)
    predicates["P8_RESIDUE_CEILING"] = {
        "name": "P8_RESIDUE_CEILING",
        "pass": residue_ok,
        "slack": [cfg.residue_slack_num, cfg.residue_slack_den],
        **residue_details,
    }

    return predicates


def evaluate_crosschecks(cfg: Config) -> dict[str, dict[str, Any]]:
    predicates: dict[str, dict[str, Any]] = {}
    entropy_ok, entropy_details = small_entropy_enumeration(
        cfg.rho_num, cfg.rho_den, cfg.q
    )
    predicates["P9_SMALL_ENTROPY_ENUM"] = {
        "name": "P9_SMALL_ENTROPY_ENUM",
        "pass": entropy_ok,
        **entropy_details,
    }

    ns = n_sequence(K0 + 1)
    a, b = cfg.theta_num, cfg.theta_den
    u, v = cfg.rho_num, cfg.rho_den
    lcm = math.lcm(b, v)
    n_power = lcm * (b - a) // b
    rho_power = lcm * u // v
    total_slack = 2 * cfg.product_slack
    actual_rows = []
    actual_ok = True
    for k in (K0, K0 + 1):
        n = ns[k]
        sk = ns[k + 1] - n
        s = (k + 1) // 2
        lk = ceil_nth_root(pow(n, a), b)
        checks = {
            "root_minimal": pow(lk, b) >= pow(n, a)
            and (lk == 0 or pow(lk - 1, b) < pow(n, a)),
            "product_threshold": 2 * s <= 3 * lk,
            "parity_force_actual": Fraction(2) ** (lcm * s)
            > Fraction(total_slack) ** lcm
            * Fraction(n) ** n_power
            * Fraction(3) ** (rho_power * s),
            "nodip_residue_term_actual": Fraction(sk) * (cfg.q / 2) ** s
            < Fraction(sk, 4 * k * k),
            "nodip_word_term_actual": cfg.q**s < Fraction(sk, 4 * k * k),
            "dip_term_actual": s * lk < Fraction(sk, 2 * k * k),
        }
        row_ok = all(checks.values())
        actual_ok &= row_ok
        n_bytes = n.to_bytes((n.bit_length() + 7) // 8, "big")
        l_bytes = lk.to_bytes((lk.bit_length() + 7) // 8, "big")
        actual_rows.append(
            {
                "k": k,
                "s": s,
                "n_bits": n.bit_length(),
                "n_sha256": hashlib.sha256(n_bytes).hexdigest(),
                "s_k_bits": sk.bit_length(),
                "L_k_bits": lk.bit_length(),
                "L_k_sha256": hashlib.sha256(l_bytes).hexdigest(),
                "checks": checks,
                "pass": row_ok,
            }
        )
    predicates["P10_ACTUAL_BASE_CROSSCHECK"] = {
        "name": "P10_ACTUAL_BASE_CROSSCHECK",
        "pass": actual_ok,
        "rows": actual_rows,
    }

    terminal = [1]
    for _ in range(2):
        x = terminal[-1]
        terminal.append(x // 2 if x % 2 == 0 else (3 * x + 1) // 2)
    predicates["P11_TERMINAL_WITNESS"] = {
        "name": "P11_TERMINAL_WITNESS",
        "pass": terminal == [1, 2, 1] and len(set(terminal)) < len(terminal),
        "orbit_prefix": terminal,
        "injective": len(set(terminal)) == len(terminal),
        "named_failed_hypothesis": "divergent_orbit_injectivity",
    }
    return predicates


def run(out_dir: Path) -> int:
    out_dir.mkdir(parents=True, exist_ok=True)
    cfg = Config()
    predicates = evaluate_core(cfg)
    predicates.update(evaluate_crosschecks(cfg))

    mutations = [
        (
            "entropy_q_low",
            replace(cfg, q_num=49, q_den=25),
            "P1_ENTROPY_BASE",
        ),
        (
            "theta_nine_tenths",
            replace(cfg, theta_num=9, theta_den=10),
            "P3_PARITY_FORCE",
        ),
        (
            "theta_one",
            replace(cfg, theta_num=1, theta_den=1),
            "P6_DIP_CAPACITY",
        ),
        (
            "sign_slack_one",
            replace(cfg, product_slack=1),
            "P7_SIGN_SITE_SLACK",
        ),
        (
            "residue_slack_zero",
            replace(cfg, residue_slack_num=0, residue_slack_den=1),
            "P8_RESIDUE_CEILING",
        ),
    ]
    receipts = []
    mutations_ok = True
    for name, mutated, expected_failure in mutations:
        rebuilt = evaluate_core(mutated)
        observed = not rebuilt[expected_failure]["pass"]
        mutations_ok &= observed
        receipts.append(
            {
                "mutation": name,
                "expected_failed_predicate": expected_failure,
                "observed_failed": observed,
                "predicate_record": rebuilt[expected_failure],
            }
        )

    base_ok = all(record["pass"] for record in predicates.values())
    overall = base_ok and mutations_ok
    status = "PASS" if overall else "FAIL"

    payload = {
        "stamp": "occupancy-residue-pincer",
        "status": status,
        "arithmetic": "Python integers and fractions.Fraction only",
        "K": K0,
        "config": cfg.__dict__,
        "predicates": predicates,
    }
    (out_dir / "predicates.json").write_text(
        json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    (out_dir / "mutation_receipts.json").write_text(
        json.dumps(
            {"stamp": "occupancy-residue-pincer", "status": "PASS" if mutations_ok else "FAIL", "receipts": receipts},
            indent=2,
            sort_keys=True,
        )
        + "\n",
        encoding="utf-8",
    )
    (out_dir / "python_version.txt").write_text(
        f"{platform.python_implementation()} {platform.python_version()}\n",
        encoding="utf-8",
    )
    source_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
    run_lines = [
        "stamp=occupancy-residue-pincer",
        f"STATUS={status}",
        f"BASE_PREDICATES={'PASS' if base_ok else 'FAIL'}",
        f"MUTATIONS={'PASS' if mutations_ok else 'FAIL'}",
        f"SOURCE_SHA256={source_hash}",
    ]
    for name in sorted(predicates):
        run_lines.append(f"{name}={'PASS' if predicates[name]['pass'] else 'FAIL'}")
    for receipt in receipts:
        run_lines.append(
            f"MUTATION_{receipt['mutation']}="
            f"{'FIRED' if receipt['observed_failed'] else 'MISSED'}:"
            f"{receipt['expected_failed_predicate']}"
        )
    (out_dir / "run.log").write_text("\n".join(run_lines) + "\n", encoding="utf-8")
    print("\n".join(run_lines))
    return 0 if overall else 1


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--out-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "output",
        help="output directory (default: evidence/output beside this driver)",
    )
    return parser.parse_args()


if __name__ == "__main__":
    sys.exit(run(parse_args().out_dir))
