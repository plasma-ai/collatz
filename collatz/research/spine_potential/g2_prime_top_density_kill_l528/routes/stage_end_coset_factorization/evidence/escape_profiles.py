#!/usr/bin/env python3
"""Exact bounded Q2 profiles for the stage-end coset factorization."""
from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import math
import sys
from fractions import Fraction as F
from pathlib import Path


def load_p1():
    path = Path(__file__).resolve().parent / "mechanical_word.py"
    spec = importlib.util.spec_from_file_location("p1_probe", path)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader
    sys.modules[spec.name] = mod
    spec.loader.exec_module(mod)
    return mod


def T(x: int) -> int:
    return (3 * x + 1) // 2 if x & 1 else x // 2


def floor_frac(q: F) -> int:
    return q.numerator // q.denominator


def ceil_frac(q: F) -> int:
    return -((-q.numerator) // q.denominator)


def log2_int(n: int) -> float:
    b = n.bit_length()
    if b <= 53:
        return math.log2(n)
    return (b - 53) + math.log2(n >> (b - 53))


class Ledger:
    def __init__(self):
        self.word: list[int] = []
        self.A = F(1)
        self.G = F(0)
        self.c = 0
        self.O = 0

    def push(self, bit: int):
        j = len(self.word)
        if bit:
            self.G += F(1, 3) / self.A
            self.c = 3 * self.c + (1 << j)
            self.O += 1
            self.A *= F(3, 2)
        else:
            self.A /= 2
        self.word.append(bit)

    def stage(self) -> dict:
        N = len(self.word)
        mod2 = 1 << N
        inv = pow(3, -self.O, mod2)
        rho = (-self.c * inv) % mod2
        n_min = rho if rho else mod2
        xi_num = pow(3, self.O) * n_min + self.c
        assert xi_num % mod2 == 0
        xi = xi_num // mod2
        Gamma = F(self.c, mod2)
        ratio = (F(xi) - Gamma) / self.A
        assert ratio == n_min
        # Exact least-coset-above-floor re-check.
        mod3 = pow(3, self.O)
        zeta = xi % mod3
        zeta = zeta if zeta else mod3
        floorv = Gamma + self.A
        cand = zeta
        if F(cand) < floorv:
            cand += ceil_frac((floorv - cand) / mod3) * mod3
        assert cand == xi
        return {
            "N": N,
            "O": self.O,
            "A": fraction_token(self.A),
            "Gamma": fraction_token(Gamma),
            "Gamma_log2_display": log2_int(Gamma.numerator)
            - log2_int(Gamma.denominator) if Gamma else float("-inf"),
            "n_min": exact_token(n_min),
            "n_min_bits": n_min.bit_length(),
            "n_min_log2_display": log2_int(n_min),
            "xi_bits": xi.bit_length(),
            "ratio_identity": "(xi-Gamma)/A == n_min",
        }


def exact_token(n: int) -> str:
    if n.bit_length() <= 6500:
        return str(n)
    raw = n.to_bytes((n.bit_length() + 7) // 8, "big")
    return (
        f"sha256:{hashlib.sha256(raw).hexdigest()};bits={n.bit_length()}"
    )


def fraction_token(q: F) -> str:
    return f"{exact_token(q.numerator)}/{exact_token(q.denominator)}"


def build_saturated(nsteps: int, C: int, dip_start: int) -> tuple[list[int], dict]:
    L = Ledger()
    next_dip = F(dip_start)
    dips = tame = 0
    while len(L.word) < nsteps:
        if L.G >= next_dip:
            dips += 1
            while F(6) / L.A <= L.G + C and len(L.word) < nsteps:
                L.push(0)
            next_dip *= 4
        elif L.A < 2:
            if F(3) / L.A - L.G <= C:
                for b in (1, 1, 0):
                    if len(L.word) < nsteps:
                        L.push(b)
            elif F(1) / L.A - L.G <= C:
                for b in (1, 0):
                    if len(L.word) < nsteps:
                        L.push(b)
            else:
                L.push(0)
        else:
            L.push(0)
        if 2 < L.A <= 4:
            tame += 1
    # Exact structural diagnostics.
    run = maxrun = tworuns = 0
    for b in L.word:
        run = run + 1 if b else 0
        maxrun = max(maxrun, run)
        if not b and run == 0:
            pass
    i = 0
    while i < len(L.word):
        if L.word[i]:
            j = i
            while j < len(L.word) and L.word[j]:
                j += 1
            tworuns += int(j - i == 2)
            i = j
        else:
            i += 1
    assert maxrun <= 2 and tworuns > 0 and tame > 0
    return L.word, {
        "C": C, "dip_start": dip_start, "dips": dips, "tame_visits": tame,
        "max_one_run": maxrun, "depth2_runs": tworuns,
    }


def profile_word(word: list[int], checkpoints: list[int], label: str) -> dict:
    L = Ledger()
    rows = []
    checkset = set(checkpoints)
    for b in word[: max(checkpoints)]:
        L.push(b)
        if len(L.word) in checkset:
            rows.append(L.stage())
    logs = [r["n_min_log2_display"] for r in rows]
    gammas = [r["Gamma_log2_display"] for r in rows]
    return {
        "label": label,
        "checkpoints": rows,
        "last_minus_first_log2_n_min": logs[-1] - logs[0],
        "last_minus_first_log2_Gamma": gammas[-1] - gammas[0],
        "escape_at_registered_checkpoints": all(
            b > a for a, b in zip(logs, logs[1:])
        ),
        "carry_growth_at_registered_checkpoints": gammas[-1] > gammas[0],
    }


def orbit_unique(seed: int, cap: int) -> list[int]:
    xs = [seed]
    seen = {seed}
    for _ in range(cap):
        y = T(xs[-1])
        if y in seen:
            return xs
        seen.add(y)
        xs.append(y)
    raise RuntimeError(f"seed {seed} did not repeat within cap {cap}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--saturated-steps", type=int, default=1600)
    ap.add_argument("--mechanical-max", type=int, default=10000)
    ap.add_argument("--orbit-cap", type=int, default=200000)
    ap.add_argument("--json-out", default=None)
    a = ap.parse_args()
    if not (1600 <= a.saturated_steps <= 10000):
        ap.error("saturated-steps must be in [1600,10000]")
    if not (10000 <= a.mechanical_max <= 200000):
        ap.error("mechanical-max must be in [10000,200000]")
    if not (1000 <= a.orbit_cap <= 200000):
        ap.error("orbit-cap must be in [1000,200000]")

    sat_checks = [200, 400, 800, 1600, a.saturated_steps]
    sat_checks = sorted(set(x for x in sat_checks if x <= a.saturated_steps))
    designed = []
    for C, start in ((31, 16), (63, 64), (127, 256)):
        word, diag = build_saturated(a.saturated_steps, C, start)
        p = profile_word(word, sat_checks, f"saturated-C{C}-dip{start}")
        p["diagnostics"] = diag
        designed.append(p)

    p1 = load_p1()
    cert = p1.CertifiedAlpha()
    mech, shift = p1.mechanical_word(a.mechanical_max, cert)
    mech_checks = [
        x for x in (100, 1000, 10000, 100000, a.mechanical_max)
        if x <= a.mechanical_max
    ]
    mechanical = profile_word(
        mech, sorted(set(mech_checks)), "critical-mechanical"
    )
    mechanical["certified_shift"] = shift
    mechanical["beatty_fallbacks"] = cert.fallbacks
    mechanical["word_H2_depth_bound"] = 2
    mechanical["word_CT_multiplier_band"] = "(1/3,3)"

    controls = []
    for seed in (27, 703, 26623, 77031):
        xs = orbit_unique(seed, a.orbit_cap)
        word = [x & 1 for x in xs[:-1]]
        checkpoints = sorted(set(
            [x for x in (10, 25, 50, 100, 200, 400, len(word)) if 0 < x <= len(word)]
        ))
        prof = profile_word(word, checkpoints, f"genuine-seed-{seed}")
        prof["seed"] = seed
        prof["unique_prefix_steps"] = len(word)
        prof["fixed_realizer_bound_check"] = all(
            int(r["n_min"]) <= seed
            for r in prof["checkpoints"]
            if not r["n_min"].startswith("sha256:")
        )
        controls.append(prof)

    data = {
        "config": vars(a),
        "identity": "(xi-Gamma)/A == n_min rechecked exactly at every row",
        "designed_saturated": designed,
        "critical_mechanical": mechanical,
        "genuine_controls": controls,
    }
    if a.json_out:
        Path(a.json_out).write_text(json.dumps(data, indent=2, sort_keys=True) + "\n")
    for p in designed + [mechanical]:
        print("DESIGNED", json.dumps({
            "label": p["label"],
            "last_minus_first_log2_n_min": p["last_minus_first_log2_n_min"],
            "last_minus_first_log2_Gamma": p["last_minus_first_log2_Gamma"],
            "escape": p["escape_at_registered_checkpoints"],
            "carry_growth": p["carry_growth_at_registered_checkpoints"],
            "rows": [
                {"N": r["N"], "n_min_bits": r["n_min_bits"],
                 "n_min_log2": r["n_min_log2_display"],
                 "Gamma_log2": r["Gamma_log2_display"]}
                for r in p["checkpoints"]
            ],
        }, sort_keys=True))
    for p in controls:
        print("CONTROL", json.dumps({
            "label": p["label"], "steps": p["unique_prefix_steps"],
            "fixed_realizer_bound": p["fixed_realizer_bound_check"],
            "max_n_min_bits": max(r["n_min_bits"] for r in p["checkpoints"]),
        }, sort_keys=True))
    ok = (
        all(p["escape_at_registered_checkpoints"] and
            p["carry_growth_at_registered_checkpoints"] for p in designed)
        and mechanical["escape_at_registered_checkpoints"]
        and mechanical["carry_growth_at_registered_checkpoints"]
        and all(p["fixed_realizer_bound_check"] for p in controls)
    )
    print("Q2 FINITE-BOUND VERDICT:", "SURVIVED" if ok else "FALSIFIED/UNRESOLVED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
