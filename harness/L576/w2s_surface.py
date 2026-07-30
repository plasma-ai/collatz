"""Definition-first W2S check plus frozen implementation-surface audit."""

from __future__ import annotations

import argparse
from pathlib import Path
import subprocess


PIN = "2d3af2e8fd11b7eb45d4180b5758a18ad6b8d5aa"
CF = (1, 1, 1, 2, 2, 3, 1, 5, 2, 23, 2, 2, 1, 1)
IMPLEMENTATIONS = {
    "L576.uniform_check": (
        "math/g0_cycles/L576_uniform_area2_exclusion/evidence/util/uniform_check.py",
        ("self.rho * self.D2 - rj2 * self.D", "two ="),
    ),
    "L587.cover": (
        "math/g0_cycles/L587_single_seam_shell_all_magnitudes/evidence/cover/main.py",
        ("lhs = r * L.D2 - r2 * L.D", "lhs == (-1) ** (j - 1)"),
    ),
    "L618.depth_m": (
        "math/g0_cycles/L618_depth_m_collapse_identity/evidence/main.py",
        ("clause_iv_w2s_anchor_at_aj1", "R[j] * D[j - 2] - R[j - 2] * D[j]"),
    ),
}


def git_show(root: Path, path: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), "show", f"{PIN}:{path}"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
    ).stdout


def ladder() -> tuple[list[int], list[int], list[tuple[int, ...]]]:
    pm2, pm1, qm2, qm1 = 0, 1, 1, 0
    ps, qs = [], []
    for digit in CF:
        p, q = digit * pm1 + pm2, digit * qm1 + qm2
        ps.append(p)
        qs.append(q)
        pm2, pm1, qm2, qm1 = pm1, p, qm1, q
    words = [(1,), (2,)]
    for j in range(2, len(CF)):
        words.append(words[j - 1] * CF[j] + words[j - 2])
    return ps, qs, words


def rho(word: tuple[int, ...]) -> int:
    value, power2 = 0, 1
    for letter in word:
        value = 3 * value + power2
        power2 <<= letter
    return value


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--control", choices=("wrong-sign",))
    args = parser.parse_args()
    failures = 0

    root = Path(
        subprocess.run(
            ["git", "-C", str(args.repo), "rev-parse", "--show-toplevel"],
            check=True,
            text=True,
            stdout=subprocess.PIPE,
        ).stdout.strip()
    )

    ps, qs, words = ladder()
    numerators = [rho(word) for word in words]
    conductors = [(1 << ps[j]) - 3**qs[j] for j in range(len(CF))]
    checked = 0
    for j in range(2, len(CF)):
        series = sum(
            3 ** ((CF[j] - 1 - t) * qs[j - 1]) * 2 ** (t * ps[j - 1])
            for t in range(CF[j])
        )
        lhs = numerators[j] * conductors[j - 2] - numerators[j - 2] * conductors[j]
        rhs = (
            (-1) ** (j - 1)
            * 3 ** qs[j - 2]
            * series
            * 2 ** (ps[j - 1] + ps[j - 2] - 2)
        )
        if args.control == "wrong-sign":
            rhs = -rhs
        ok = lhs == rhs
        failures += not ok
        checked += 1
        print(f"CHECK W2S_j{j}={ok}")

    carriers = []
    for name, (path, needles) in IMPLEMENTATIONS.items():
        source = git_show(root, path)
        present = all(needle in source for needle in needles)
        failures += not present
        if present:
            carriers.append(name)
        print(f"CHECK frozen_implementation_{name}={present} path={path}")

    at_least_three = len(carriers) >= 3
    failures += not at_least_three
    print(f"FROZEN_IMPLEMENTATION_COUNT_AT_LEAST={len(carriers)}")
    print("FROZEN_IMPLEMENTATION_CARRIERS=" + ",".join(carriers))
    print(
        "FINDING no-third-implementation premise is false at the pin="
        f"{at_least_three}"
    )
    print(f"IDENTITY_LEVELS_CHECKED={checked}")

    verdict = failures == 0
    print(f"FAILURES={failures}")
    print(f"VERDICT={'PASS' if verdict else 'FAIL'}")
    return 0 if verdict else 1


if __name__ == "__main__":
    raise SystemExit(main())
