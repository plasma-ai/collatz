"""Exact finite evidence for native new-low and run interfaces.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/asymptotic/new_lows/evidence/main.py

Default and --quick have identical coverage, normally under one minute.
All branch and pass/fail decisions use arbitrary-precision integers or
Fraction. Inputs are formula witnesses and the two existing asset files named
in the adjacent evidence page. Nothing reads scratch, a cached success, Git
history or the network. Uniform and infinite conclusions remain proofs or
explicit open premises; the fixed-run constants are not certified by sampling.
"""

from fractions import Fraction as F
import importlib.util
from pathlib import Path
import sys

from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "util"))

import block_height
import carry_runs
import interfaces
import native


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def decompositions():
    rows = native.fixtures()
    require(len(rows) == 34, "The complete decomposition fixture set changed")
    require(sum(kind == "optimum" for kind, _, _ in rows) == 11,
            "Missing prescribed finite optimum")
    require([row["sigma"] for kind, _, row in rows if kind == "long"]
            == [16250, 15728], "The two actual long originals were not fully followed")
    require(all(factor["run_trial"] for _, _, row in rows for factor in row["factors"]),
            "A retained terminal primitive fails the stated finite PR trial")
    failures = native.explicit_failures()
    require([item["m"] for item in failures["repeated"]]
            == [8603711, 14781044930857023], "The repeated-excursion originals changed")
    require(any(item["h"] == 5000 and item["L"] == 7925 for item in failures["long"]),
            "The long small-carry witness is missing")
    native.controls()
    return True


def guarded_ladders():
    rows = native.short_ladders()
    require(rows["words"] == 510, "Incomplete GE word coverage")
    require([value for _, value in rows["least_originals"][:3]] == [39, 4699, 244391],
            "GE source residues disagree")
    x, _, _, _ = native.trace(39, 7, stop=False)
    require(x[-1] == 76 and (x[-1] + 5) % 36 != 0,
            "The unnormalized finite terminal control was lost")
    return True


def many_run_carries():
    for r in (3, 4, 5, 11, 17, 23, 29, 35, 41, 47, 100, 153, 818, 1483):
        row = carry_runs.many_run(r)
        require(row["R"] == r and row["new_lows"] == 1,
                "Many runs were replaced by many separate excursions")
        word = "1" + "110" * r + "0" * row["e"]
        y = native.source_for(word)
        xs, _, _, _ = native.trace(y, len(word), stop=False)
        w, z = xs[1], xs[-1]
        require((w + 5) % (8**r) == 0, "The complete repetition admission is missing")
        a = (w + 5) // (8**r)
        require(a > 0 and 3 * y + 11 == 2 * 8**r * a
                and (1 << row["e"]) * z + 5 == 9**r * a,
                "The source or terminal admission was dropped")
        require(2 * y > 8**r and z > y and (1 << (3 * r)) < 2 * (z + 1),
                "The periodic endpoint run payment failed")
    relaxed = carry_runs.relaxed()
    require(relaxed["first_non_native_input"] == 11
            and relaxed["rational_endpoint"] == "1477181540361673750391/1152921504606846976"
            and relaxed["native_source"] == 1814467423431511612415
            and relaxed["native_endpoint"] == 2270261820683109581738,
            "The relaxed countermodel or fully admitted comparison changed")
    return True


def native_controls():
    x, c, bits, _ = native.trace(27, 59, stop=False)
    row = native.factor(x, c, bits, 26, 54)
    require((row["y"], row["z"], row["R"], row["L"]) == (167, 244, 7, 28),
            "The additive credit counterexample is not at the displayed original")
    require("".join(map(str, bits[26:54])) == "1110110111111001111000101010"
            and sum(bits[26:54]) == 18 and 2**18 > 245 * 2**7,
            "The unit-credit failure did not replay")
    x, c, bits, _ = native.trace(5, 3, a=3, b=-1, stop=False)
    row = native.factor(x, c, bits, 0, 3, a=3, b=-1)
    require(x == [5, 7, 10, 5] and F(row["exc"][0]["g"]) == F(-2, 3),
            "Native reflection lost its opposite carry sign")
    r = 38
    x, c, bits, sigma = native.trace(5, 1 + 7 * r, a=5, b=1, stop=False)
    row = native.factor(x, c, bits, 0, len(bits), a=5, b=1)
    require("".join(map(str, bits)) == "1" + "1110000" * r
            and sigma is None and row["z"] == 13 and row["R"] == r
            and c[-1] == F(5, 2) * F(125, 128)**r > 1 and 2**r > 14**8,
            "The native-five primitive numerical countercontrol failed")
    for r in (1, 3, 5, 17, 41):
        e = (125**r).bit_length() - 6 * r
        word = "1" + "111000" * r + "0" * e
        m = native.source_for(word, a=5)
        x, c, bits, sigma = native.trace(m, len(word), a=5, stop=False)
        row = native.factor(x, c, bits, 0, len(word), a=5)
        ce = F(125**r, 2**(6 * r + e))
        g = F(56, 61) + 1 / ce - F(117, 61) * F(64, 125)**r
        require(row["n"] == 1 and row["R"] == r and sigma is None
                and F(row["exc"][0]["g"]) == g and 0 < g < 3,
                "The five-map shift or multiplier was lost")
    return True


def sparse_and_block_checks(fixtures):
    sources = {1: 128}
    for item in fixtures:
        report = item["result"]
        m = report["max_K_logz"]["m"]
        sources[m] = max(sources.get(m, 0), min(4000, report["n"] + 32))
        xs, _, bits, sigma = native.trace(m, item["cap"])
        length = len(bits) if sigma is None else sigma - 1
        word, endpoint = bits[:length], xs[length]
        odd, used, total, j = sum(word), 0, 0, 0
        while j < length:
            start, k, e = j, 0, 0
            while j < length and word[j]:
                k += 1
                j += 1
            while j < length and not word[j]:
                e += 1
                j += 1
            require(k >= 1, "A primitive source lost its initial odd run")
            used += k
            total += (1 << (start + k)) * 3**(odd - used) * ((1 << e) - 1)
        require((1 << length) * (endpoint + 1) == 3**odd * (m + 1) + total,
                "The sparse identity lost an original, core or terminal term")
    block_sizes = (1, 2, 3, 4, 8, 16, 32)
    constants = {r: 0 for r in block_sizes}
    count = 0
    for m, nr in sources.items():
        runs = block_height.full_runs(m, nr)
        sums = [0]
        for row in runs:
            sums.append(sums[-1] + row[1])
        for r in block_sizes:
            for i in range(len(runs) - r + 1):
                odd = sums[i + r] - sums[i]
                n = runs[i][0]
                peak = max(row[3] for row in runs[i:i + r])
                require((peak + 1) * (1 << odd) <= (n + 1) * 3**odd,
                        "The block budget failed to pay an interior peak")
                constants[r] = max(constants[r], odd - 2 * ((n + 1).bit_length() - 1))
                count += 1
    require(count == 157217 and len(sources) == 22, "Full block fixture coverage changed")
    require(all(constants[r] >= max(0, r - 2) for r in block_sizes),
            "The native cycle failed to retain the fixed-r quantifier guard")
    return True


def endpoint_trials():
    rows = interfaces.fixtures()
    require(len(rows) == 35, "A required original or family member is missing")
    require(all(item["result"]["counter_K_R_logz"] is None for item in rows),
            "The finite endpoint odd-budget trial has a native counterexample")
    census = interfaces.census(1 << 18)
    require(census["sources"] == 131072 and census["n"] == 650495
            and not census["capped"] and census["counter_K_R_logz"] is None,
            "The bounded all-source endpoint trial failed or was truncated")
    require(census["counter_K_logz_R"] is not None,
            "The additive credit trial must detect its known failure")
    return sparse_and_block_checks(rows)


def inherited_controls():
    old_util = HERE.parents[1] / "evidence/util"
    sys.path.insert(0, str(old_util))
    spec = importlib.util.spec_from_file_location("native_interface_old_suite", old_util / "suite.py")
    require(spec is not None and spec.loader is not None, "Missing retained finite-phase suite")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    require(module.phase_controls(), "Selected original mu0 corrections failed")
    xs, _, _, _ = native.trace(27, 27)
    cores = [(x + 1) >> block_height.valuation2(x + 1) for x in xs]
    require(cores[1] == cores[26] == 21 and cores[2] == cores[27] == 63,
            "Repeated odd cores no longer belong to the same original")
    return True


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    for name, operation in (
        ("complete new-low decompositions and finite counterfamilies", decompositions),
        ("all 510 guarded GE words and terminal normalization", guarded_ladders),
        ("many-run carry formulas and full source payments", many_run_carries),
        ("unchanged-original credit failure and native controls", native_controls),
        ("endpoint trials, sparse identities and actual block peaks", endpoint_trials),
        ("selected mu0 corrections and repeated original odd cores", inherited_controls),
    ):
        try:
            checker.check(name, operation())
        except Exception as exc:
            checker.check(name, False, f"{type(exc).__name__}: {exc}")
    return checker.finish()


if __name__ == "__main__":
    raise SystemExit(main())
