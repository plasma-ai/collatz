"""Author controls for the actual production checker and exact primitives.

Production fixtures are complete delivered JSON manifests. The mandated
controls (iv) and (vii) are explicitly named primitive exceptions. Additional
isolated tests distinguish individual mathematical predicates that earlier
validity checks can imply; they are not production-manifest rejection claims.
"""

from __future__ import annotations

import copy
import itertools
import json
import subprocess
import sys
import unittest
from dataclasses import replace
from fractions import Fraction
from pathlib import Path
from unittest.mock import patch

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import check
from util import build_fixtures


class CheckerControls(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.constants = check.derive_constants()
        cls.assets = HERE / "assets"
        cls.partial = json.loads((cls.assets / "valid_partial_2e50.json").read_bytes())
        cls.complete = json.loads(
            (cls.assets / "valid_complete_2e50.json").read_bytes()
        )
        cls.annotated = json.loads(
            (cls.assets / "valid_annotated_2e50.json").read_bytes()
        )

    def rejection(self, action, number, needle="", code=1):
        with self.assertRaises(check.Rejection) as caught:
            action()
        error = caught.exception
        self.assertEqual(error.check, number, error.line)
        self.assertEqual(error.code, code, error.line)
        self.assertIn(needle, error.reason, error.line)
        self.assertEqual(len(error.line.splitlines()), 1)
        return error

    def reject_manifest(self, manifest, number, needle="", code=1):
        return self.rejection(
            lambda: check.check_bytes(build_fixtures.encode(manifest)),
            number,
            needle,
            code,
        )

    def cli(self, name, *, optimized=False):
        command = [sys.executable, "-B"]
        if optimized:
            command.append("-O")
        command += [str(HERE / "check.py"), str(self.assets / name)]
        run = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=90,
            cwd=check.ROOT,
            check=False,
        )
        self.assertEqual(run.stderr, "", run.stderr)
        self.assertEqual(len(run.stdout.splitlines()), 1, run.stdout)
        return run.returncode, run.stdout.strip()

    def test_valid_production_fixtures_cli(self):
        expected = {
            "valid_partial_2e50.json": "ACCEPT PARTIAL residual=332",
            "valid_partial_2e54.json": "ACCEPT PARTIAL residual=581384",
            "valid_complete_2e50.json": "ACCEPT COMPLETE",
            "valid_annotated_2e50.json": "ACCEPT PARTIAL residual=1",
        }
        for name, line in expected.items():
            with self.subTest(manifest=name):
                self.assertEqual(self.cli(name), (0, line))

    def test_required_production_faults_first_rejection(self):
        # Full manifests, real constants and slices, no patched checker paths.
        expected = {
            "fault_overlap.json": (6, "support overlaps"),
            "fault_occupancy.json": (5, "recomputed=1"),
            "fault_forcing.json": (3, "m>=c_n+1"),
            "fault_budget_cap.json": (4, "n<=3000 (cap)"),
            "fault_pinch_cutoff.json": (8, "cutoff stated="),
        }
        for name, (number, needle) in expected.items():
            with self.subTest(manifest=name):
                code, line = self.cli(name)
                self.assertEqual(code, 1)
                self.assertTrue(line.startswith(f"REJECT {number} "), line)
                self.assertIn(needle, line)

    def test_additional_production_faults_first_rejection(self):
        expected = {
            "fault_constants.json": (2, "constants.T220"),
            "fault_partition.json": (7, "partition"),
            "fault_compensating_occupancies.json": (5, "occupancy"),
            "fault_compensating_totals.json": (7, "totals.budget"),
            "fault_budget_inequality.json": (4, "W_n inequality"),
            "fault_dip_inequality.json": (4, "DIP requires"),
            "fault_empty_residual.json": (4, "zero-occupancy"),
        }
        for name, (number, needle) in expected.items():
            with self.subTest(manifest=name):
                code, line = self.cli(name)
                self.assertEqual(code, 1)
                self.assertTrue(line.startswith(f"REJECT {number} "), line)
                self.assertIn(needle, line)

    def test_primitive_exception_iv_dip_endpoint_direction(self):
        # Primitive exception: no assertion about either production slice.
        support = check.Support("primitive.iv", "dip", 1, 3, 0, 9, 2)
        prefix = check.recompute_prefix(1, 1)
        self.assertEqual(prefix.word, (2,))
        self.assertEqual((support.first, support.last), (1, 9))
        B = 2**prefix.c - 3**prefix.n
        self.assertEqual(support.first * B, prefix.R)
        self.assertGreater(support.last * B, prefix.R)
        self.rejection(
            lambda: check.validate_dip(support, prefix, K=4000, cap=3000), 4, "x_min=1"
        )

    def test_primitive_exception_vii_budget_both_depth_bounds(self):
        # Primitive exception: pass a tiny explicit cell, never a CLI bypass.
        K = 4000
        n = K - 171
        error = self.rejection(
            lambda: check.validate_depth(
                "budget", n, K=K, cap=3000, label="primitive.vii"
            ),
            4,
            "n<=3000 (cap)",
        )
        self.assertIn("n<=K-172=3828", error.reason)
        self.assertIn("depth n=3829", error.reason)

    def test_isolated_actual_cell_budget_depth_bounds_without_a_word_allocation(self):
        K = self.constants.K
        error = self.rejection(
            lambda: check.validate_depth(
                "budget", K - 171, K=K, cap=3000, label="isolated.actual_cell_depth"
            ),
            4,
            "n<=3000 (cap)",
        )
        self.assertIn(f"n<=K-172={K - 172}", error.reason)

    def test_no_assertion_bypass_under_optimization(self):
        self.assertEqual(
            self.cli("valid_complete_2e50.json", optimized=True), (0, "ACCEPT COMPLETE")
        )
        code, line = self.cli("fault_budget_cap.json", optimized=True)
        self.assertEqual(code, 1)
        self.assertIn("REJECT 4 ", line)
        self.assertIn("n<=3000 (cap)", line)
        code, line = self.cli("fault_occupancy.json", optimized=True)
        self.assertEqual(code, 1)
        self.assertIn("REJECT 5 ", line)

    def test_fixture_regeneration_is_byte_exact(self):
        generated = build_fixtures.construct()
        self.assertEqual(len(generated), 16)
        for name, data in generated.items():
            with self.subTest(manifest=name):
                self.assertEqual(data, (self.assets / name).read_bytes())

    def test_exact_json_encoding_and_keys(self):
        raw = build_fixtures.encode(self.partial)
        for data in (
            b"\xff",
            b"{}",
            b"[]",
            raw + b"{}",
            b'{"format":"x","format":"y"}',
            b'{"slice":{"h":50,"h":54}}',
            b'{"number":NaN}',
            b'{"number":1.0}',
            b'{"number":1e0}',
        ):
            with self.subTest(raw=data[:80]):
                self.rejection(lambda data=data: check.check_bytes(data), 1, code=2)
        error = self.rejection(
            lambda: check.check_bytes(b'{"slice":{"h":50,"h":54}}'),
            1,
            "duplicate key",
            2,
        )
        self.assertIn('manifest["slice"]', error.obj)
        mutations = [
            lambda m: m["slice"].__setitem__("h", True),
            lambda m: m["constants"].__setitem__("F", "00"),
            lambda m: m["totals"].__setitem__("residual", 332),
            lambda m: m["totals"].__setitem__("residual", "٠"),
            lambda m: m["totals"].__setitem__("residual", "+332"),
            lambda m: m["residual"][0].__setitem__("m", False),
            lambda m: m["residual"][0].__setitem__("a", "2"),
            lambda m: m["residual"][0].__setitem__("a", "0"),
            lambda m: m["residual"][0].__setitem__("m", 0),
            lambda m: m["residual"][0].__setitem__("word", [True]),
            lambda m: m["residual"][0].__setitem__("word", [0]),
            lambda m: m["residual"][0].__setitem__("extra", None),
            lambda m: m["residual"][0].pop("alpha"),
            lambda m: m["conclusion"].__setitem__("unconditional_exclusion", 0),
            lambda m: m["constants"].__setitem__("derivation_sha256", "A" * 64),
        ]
        for mutation in mutations:
            m = copy.deepcopy(self.partial)
            mutation(m)
            self.reject_manifest(m, 1, code=2)

    def test_sorting_is_numeric_and_full_tuple_duplicates_are_rejected(self):
        m = copy.deepcopy(self.partial)
        m["residual"].reverse()
        self.reject_manifest(m, 1, "numerically sorted", 2)
        m = copy.deepcopy(self.partial)
        m["residual"].insert(0, copy.deepcopy(m["residual"][0]))
        self.reject_manifest(m, 1, "repeated full orbit tuple", 2)
        m = copy.deepcopy(self.partial)
        m["pinch"].reverse()
        self.reject_manifest(m, 1, "sorted by z", 2)
        # Adjacent clips of one residue may be valid; repeated (a,m) alone
        # must not trigger format rejection.
        m = copy.deepcopy(self.partial)
        leaf = next(o for o in m["residual"] if int(o["occupancy"]) >= 2)
        a, period = int(leaf["a"]), 1 << leaf["m"]
        first = a + ((int(leaf["lower_exclusive"]) - a) // period + 1) * period
        upper_piece = copy.deepcopy(leaf)
        leaf["upper_inclusive"] = str(first)
        upper_piece["lower_exclusive"] = str(first)
        m["residual"].append(upper_piece)
        build_fixtures.finish(m)
        self.assertEqual(
            check.check_bytes(build_fixtures.encode(m)).line,
            "ACCEPT PARTIAL residual=332",
        )

    def test_stage_order_format_then_constants_then_forcing_then_certificate(self):
        m = json.loads((self.assets / "fault_budget_cap.json").read_bytes())
        m["constants"]["T220"] = "1"
        self.reject_manifest(m, 2)
        m["slice"]["h"] = True
        self.reject_manifest(m, 1, code=2)
        m = json.loads((self.assets / "fault_budget_cap.json").read_bytes())
        obj = m["budget"][-1]
        obj["m"] = sum(obj["word"])
        self.reject_manifest(m, 3)
        # Another object's bad certificate must wait until all forcing passes.
        m = json.loads((self.assets / "fault_dip_inequality.json").read_bytes())
        m["budget"][-1]["word"][0] += 1
        self.reject_manifest(m, 3, "word[0]")

    def test_constants_and_domain_are_unrelaxed(self):
        for key in ("K", "A", "F", "T220", "L400"):
            m = copy.deepcopy(self.partial)
            m["constants"][key] = str(int(m["constants"][key]) + 1)
            self.reject_manifest(m, 2, "re-executed")
        for h in (0, 49, 51, 58, 60, 10**30):
            m = copy.deepcopy(self.partial)
            m["slice"]["h"] = h
            self.reject_manifest(m, 2, "only 50 and 54")
        for key in ("lower_exclusive", "upper_inclusive", "odd_integers"):
            m = copy.deepcopy(self.partial)
            m["slice"][key] = str(int(m["slice"][key]) + 1)
            self.reject_manifest(m, 2)
        m = copy.deepcopy(self.partial)
        m["residual"][0]["lower_exclusive"] = str(self.constants.F - 1)
        self.reject_manifest(m, 2, "clipped interval")

    def test_forcing_word_and_empty_prefix(self):
        m = copy.deepcopy(self.complete)
        m["budget"][0]["word"][0] += 1
        self.reject_manifest(m, 3, "word[0]")
        report = check.check_bytes(build_fixtures.encode(self.partial))
        self.assertEqual(report.totals["residual"], 332)
        self.assertTrue(all(not obj["word"] for obj in self.partial["residual"]))

    def test_affine_offset_and_budget_debt_match_independent_defining_sums(self):
        for a in range(1, 128, 2):
            for depth in range(13):
                p = check.recompute_prefix(a, depth)
                word = build_fixtures.walk(a, depth)
                cumulatives = [0]
                for letter in word:
                    cumulatives.append(cumulatives[-1] + letter)
                R = sum(
                    3 ** (depth - j) * 2 ** cumulatives[j - 1]
                    for j in range(1, depth + 1)
                )
                W = sum(
                    3 ** (depth - j) * (2 ** cumulatives[j] - 2**j)
                    for j in range(1, depth + 1)
                )
                self.assertEqual(
                    (p.word, p.c, p.R, p.W, p.power3),
                    (tuple(word), sum(word), R, W, 3**depth),
                )
                y = a
                for letter in word:
                    y = (3 * y + 1) // 2**letter
                self.assertEqual(2**p.c * y, 3**depth * a + R)

    def test_isolated_dip_uses_R_not_W(self):
        p = check.recompute_prefix(3, 12)
        support = check.Support("isolated.offset", "dip", 3, p.c + 1, 2, 3, 1)
        B = 2**p.c - p.power3
        self.assertGreater(3 * B, p.R)
        self.assertLessEqual(3 * B, p.W)
        check.validate_dip(support, p, K=4000, cap=3000)

    def test_isolated_budget_endpoint_direction(self):
        p = check.recompute_prefix(1, 1)
        support = check.Support("isolated.budget_endpoint", "budget", 1, 3, 0, 9, 2)
        T220 = 1 << 220
        first_left, first_right = check.budget_sides(1, p, T220)
        last_left, last_right = check.budget_sides(9, p, T220)
        self.assertGreater(first_left, first_right)
        self.assertLessEqual(last_left, last_right)
        self.rejection(
            lambda: check.validate_budget(support, p, K=4000, T220=T220, cap=3000),
            4,
            "x_max=9",
        )

    def test_isolated_depth_minima_caps_cycle_bounds_and_tail_guard(self):
        cases = [
            ("dip", 0, 4000, 3000, "n>=1"),
            ("budget", 0, 4000, 3000, "n>=1"),
            ("residual", 3001, 4000, 3000, "cap"),
            ("dip", 5, 5, 3000, "n<K=5"),
            ("budget", 29, 200, 3000, "n<=K-172=28"),
        ]
        for kind, n, K, cap, needle in cases:
            self.rejection(
                lambda kind=kind, n=n, K=K, cap=cap: check.validate_depth(
                    kind, n, K=K, cap=cap, label="isolated.depth"
                ),
                4,
                needle,
            )
        check.validate_depth("residual", 0, K=4000, cap=3000, label="isolated.depth")
        check.validate_depth("budget", 28, K=200, cap=3000, label="isolated.depth")
        check.validate_tail_guard(
            guard_bits=100, tail_blocks=171, label="isolated.tail"
        )
        self.rejection(
            lambda: check.validate_tail_guard(
                guard_bits=2, tail_blocks=1, label="isolated.tail"
            ),
            4,
            "tail guard",
        )

    def test_zero_occupancy_orbit_objects_are_rejected(self):
        for kind in check.ORBIT_KINDS:
            m = copy.deepcopy(self.partial)
            obj = {
                "a": "1",
                "m": 100,
                "word": [] if kind == "residual" else [2],
                "lower_exclusive": str(self.constants.F),
                "upper_inclusive": str(self.constants.F + 2**50),
                "occupancy": "0",
            }
            if kind == "residual":
                obj["alpha"] = None
            m[kind].append(obj)
            build_fixtures.finish(m)
            self.reject_manifest(m, 4, "zero-occupancy")

    def test_partition_totals_and_conclusion_are_individually_checked(self):
        for key in ("dip", "budget", "pinch", "residual", "alpha_annotated"):
            m = copy.deepcopy(self.annotated)
            m["totals"][key] = str(int(m["totals"][key]) + 1)
            error = self.reject_manifest(m, 7)
            self.assertEqual(error.obj, f"totals.{key}")
        m = copy.deepcopy(self.annotated)
        m["conclusion"]["residual_occupancy"] = "0"
        self.reject_manifest(m, 7)
        m = copy.deepcopy(self.annotated)
        m["conclusion"]["unconditional_exclusion"] = True
        self.reject_manifest(m, 7, "exactly when")
        report = check.check_bytes(build_fixtures.encode(self.annotated))
        self.assertEqual(
            (report.totals["residual"], report.totals["alpha_annotated"]), (1, 1)
        )
        self.assertEqual(report.line, "ACCEPT PARTIAL residual=1")

    def test_compensating_error_pairs_preserve_sums_but_do_not_pass(self):
        m = json.loads(
            (self.assets / "fault_compensating_occupancies.json").read_bytes()
        )
        self.assertEqual(sum(int(o["occupancy"]) for o in m["budget"]), 332)
        self.reject_manifest(m, 5, "occupancy")
        m = json.loads((self.assets / "fault_compensating_totals.json").read_bytes())
        self.assertEqual(sum(int(m["totals"][kind]) for kind in check.KINDS), 2**49)
        self.reject_manifest(m, 7)

    def test_alpha_list_and_nu_failures_in_production(self):
        mutations = [
            lambda a: a.__setitem__("nu", 0),
            lambda a: a.__setitem__("nu", 10000),
            lambda a: a.__setitem__("bands", []),
            lambda a: a["bands"].append(copy.deepcopy(a["bands"][-1])),
            lambda a: a["bands"][0].__setitem__("occupancy", "0"),
            lambda a: a["bands"].append({"r": 201, "occupancy": "0"}),
        ]
        for mutation in mutations:
            m = copy.deepcopy(self.annotated)
            mutation(m["residual"][0]["alpha"])
            self.reject_manifest(
                m, 4, "ALPHA" if m["residual"][0]["alpha"]["nu"] == 0 else ""
            )

    def test_isolated_alpha_conditions(self):
        p = check.recompute_prefix(19, 2)  # (1,3), alpha_1(1)=2.
        support = check.Support("isolated.alpha", "residual", 19, 5, 0, 100, 3)
        edges = (100,) + (0,) * 200
        annotation = {"nu": 1, "bands": [{"r": 1, "occupancy": "3"}]}
        check.validate_alpha(support, p, annotation, K=4000, edges=edges)
        self.rejection(
            lambda: check.validate_alpha(
                support, p, annotation, K=4000, edges=(82,) + (0,) * 200
            ),
            4,
            "uncovered",
        )
        # The first member passes, the second does not: first-member-only
        # congruence checking would miss this all-member failure.
        bad = check.Support("isolated.alpha_all_members", "residual", 1, 1, 2, 5, 2)
        two = {"nu": 1, "bands": [{"r": 1, "occupancy": "2"}]}
        self.assertEqual(bad.first % 4, 3)
        self.rejection(
            lambda: check.validate_alpha(bad, p, two, K=4000, edges=edges),
            4,
            "at least one member",
        )
        singleton = replace(bad, hi=3, stated=1)
        one = {"nu": 1, "bands": [{"r": 1, "occupancy": "1"}]}
        check.validate_alpha(singleton, p, one, K=4000, edges=edges)
        failed = check.recompute_prefix(11, 2)  # (1,2), alpha_1(1)=2/3.
        bad_statistic = check.Support(
            "isolated.alpha_statistic", "residual", 11, 4, 10, 11, 1
        )
        self.rejection(
            lambda: check.validate_alpha(
                bad_statistic, failed, one, K=4000, edges=edges
            ),
            4,
            "strictly greater",
        )
        self.rejection(
            lambda: check.validate_alpha(support, p, annotation, K=162, edges=edges),
            4,
            "guard fails",
        )
        self.rejection(
            lambda: check.validate_alpha(
                support, check.recompute_prefix(1, 1), annotation, K=4000, edges=edges
            ),
            4,
            "E_1(r)",
        )

    def test_isolated_alpha_multiple_bands_and_last_band_guard(self):
        p = check.recompute_prefix(31, 30)
        crossed = check.crossings(p)
        nu = next(
            i
            for i in range(1, len(crossed) + 1)
            if check.alpha_comparison(crossed[:i], 1)[0]
            > check.alpha_comparison(crossed[:i], 1)[1]
        )
        period = 1 << (p.c + 1)
        support = check.Support(
            "isolated.multiband", "residual", 31, p.c + 1, 0, 31 + 2 * period, 3
        )
        edges = (support.hi, 31) + (0,) * 199
        annotation = {
            "nu": nu,
            "bands": [{"r": 1, "occupancy": "2"}, {"r": 2, "occupancy": "1"}],
        }
        check.validate_alpha(support, p, annotation, K=4000, edges=edges)
        j = crossed[nu - 1][0]
        error = self.rejection(
            lambda: check.validate_alpha(
                support, p, annotation, K=6 * j + 151, edges=edges
            ),
            4,
            "guard fails",
        )
        self.assertIn("band[2]", error.obj)

    def test_alpha_integer_comparison_matches_independent_fraction_sum(self):
        for a in range(1, 64, 2):
            p = check.recompute_prefix(a, 12)
            crossed = check.crossings(p)
            for nu in range(1, len(crossed) + 1):
                selected = crossed[:nu]
                for r in range(selected[0][0]):
                    value, D = Fraction(0), 0
                    for j, delta in selected:
                        value += 2**D * (2**delta - 1) * Fraction(2, 3) ** (j - r)
                        D += delta
                    numerator, denominator = check.alpha_comparison(selected, r)
                    self.assertEqual(Fraction(numerator, denominator), value)
                    self.assertEqual(numerator > denominator, value > 1)

    def test_pinch_inventory_and_cutoff(self):
        # The highest required z has no class member in this slice, so its
        # omission/duplication reaches check 8 with all earlier checks intact.
        self.assertEqual(self.partial["pinch"][-1]["occupancy"], "0")
        m = copy.deepcopy(self.partial)
        m["pinch"].pop()
        self.reject_manifest(m, 8, "every z")
        m = copy.deepcopy(self.partial)
        m["pinch"].append(copy.deepcopy(m["pinch"][-1]))
        self.reject_manifest(m, 8, "every z")
        m = copy.deepcopy(self.partial)
        m["pinch"].append({"z": 10**100, "cutoff": "0", "occupancy": "0"})
        self.reject_manifest(m, 8, "every z")
        # Wrong theta on an empty class still fails 8, despite identical
        # support occupancy and otherwise correct partition totals.
        m = copy.deepcopy(self.partial)
        m["pinch"][-1]["cutoff"] = str(int(m["pinch"][-1]["cutoff"]) + 1)
        self.reject_manifest(m, 8, "cutoff")

    def test_isolated_pinch_first_and_preceding_endpoint(self):
        L400 = 3 * (1 << 400)
        self.assertEqual(check.pinch_cutoff(1, L400), 5)
        check.validate_pinch_endpoints(
            1, 5, lower=0, upper=13, L400=L400, label="isolated.pinch"
        )
        self.rejection(
            lambda: check.validate_pinch_endpoints(
                1, 1, lower=0, upper=13, L400=L400, label="isolated.pinch"
            ),
            8,
            "first kept member",
        )
        self.rejection(
            lambda: check.validate_pinch_endpoints(
                1, 9, lower=0, upper=13, L400=L400, label="isolated.pinch"
            ),
            8,
            "preceding member",
        )

    def test_occupancy_formula_exhaustive_small_intervals(self):
        for m in range(1, 6):
            for a in range(1, 1 << m, 2):
                for lo in range(-4, 20):
                    for hi in range(-4, 20):
                        expected = sum(x % (1 << m) == a for x in range(lo + 1, hi + 1))
                        self.assertEqual(check.occupancy(a, m, lo, hi), expected)
        self.assertEqual(check.occupancy(1, 10**100, 0, 9), 1)
        self.assertEqual(check.occupancy(11, 10**100, 0, 9), 0)

    def test_mixed_modulus_intersection_rule_exhaustive(self):
        bounds = (0, 1, 4, 9, 17)
        examples = []
        for m in range(1, 5):
            for a in range(1, 1 << m, 2):
                for lo, hi in itertools.product(bounds, repeat=2):
                    support = check.Support("small", "residual", a, m, lo, hi, 0)
                    members = frozenset(
                        x for x in range(1, 18) if lo < x <= hi and x % (1 << m) == a
                    )
                    examples.append((support, members))
        for left, left_members in examples:
            for right, right_members in examples:
                self.assertEqual(
                    check.intersection_size(left, right),
                    len(left_members & right_members),
                )

    def test_disjointness_index_exhaustive_pairs_and_located_members(self):
        examples = []
        for m in range(1, 5):
            for a in range(1, 1 << m, 2):
                for lo, hi in ((0, 1), (0, 9), (0, 17), (1, 9), (4, 17), (9, 17)):
                    support = check.Support("a", "residual", a, m, lo, hi, 0)
                    members = frozenset(x for x in range(1, 18) if support.contains(x))
                    if members:
                        examples.append((support, members))
        for left, left_members in examples:
            for right, right_members in examples:
                left, right = replace(left, label="left"), replace(right, label="right")
                index = check.SupportIndex([left, right], 17)
                if left_members & right_members:
                    self.rejection(index.check_disjointness, 6, "overlaps")
                else:
                    index.check_disjointness()
                for x in range(1, 18):
                    expected = (["left"] if x in left_members else []) + (
                        ["right"] if x in right_members else []
                    )
                    self.assertEqual(sorted(s.label for s in index.locate(x)), expected)

    def test_compatible_classes_can_be_disjoint_by_intervals_or_empty_intersection(
        self,
    ):
        left = check.Support("coarse", "residual", 1, 2, 0, 9, 3)
        right = check.Support("finer_disjoint", "residual", 1, 3, 9, 33, 3)
        self.assertTrue(check.congruent(left.a, right.a, 2))
        self.assertEqual(check.intersection_size(left, right), 0)
        check.SupportIndex([left, right], 33).check_disjointness()
        # Compatible classes and intersecting numerical intervals but no
        # class member in the intersection.
        left = replace(left, lo=1, hi=7, stated=1)
        right = replace(right, lo=5, hi=9, stated=1)
        self.assertGreater(min(left.hi, right.hi), max(left.lo, right.lo))
        self.assertEqual(check.intersection_size(left, right), 0)
        check.SupportIndex([left, right], 9).check_disjointness()
        huge = check.Support("huge_modulus", "residual", 9, 10**100, 8, 9, 1)
        self.assertEqual(
            [s.label for s in check.SupportIndex([huge], 9).locate(9)], ["huge_modulus"]
        )

    def test_retained_reporting_per_source_and_support_kind(self):
        report = check.check_bytes(build_fixtures.encode(self.annotated))
        self.assertEqual(
            report.retained["by_support_kind"], {"dip": 1, "budget": 330, "residual": 1}
        )
        self.assertEqual(
            report.retained["by_witness_kind"]["BUDGET"],
            {"dip": 1, "budget": 330, "residual": 1},
        )
        self.assertEqual(sum(report.retained["by_witness_kind"]["DIP"].values()), 0)

    def test_isolated_witness_leg_missing_duplicate_pinched_and_bad_total(self):
        # Check 9 is an independent public-input cross-check. With correct
        # public witnesses, checks 1..8 already mathematically imply this
        # membership property. These isolated inputs distinguish its guards
        # without pretending a valid production partition first fails at 9.
        constants = self.constants
        records = list(check.retained_records(50, constants))
        supports = check.supports_from_manifest(self.complete, constants)
        upper = constants.F + 2**50
        x, kind, label = records[0]
        owner = next(s for s in supports if s.kind == "budget" and s.contains(x))
        missing = [s for s in supports if s is not owner]
        self.rejection(
            lambda: check.validate_retained(
                check.SupportIndex(missing, upper),
                records,
                h=50,
                pinch_total=check.PINCH_COUNTS[50],
            ),
            9,
            "lies in 0",
        )
        duplicate = supports + [replace(owner, label="isolated.duplicate")]
        self.rejection(
            lambda: check.validate_retained(
                check.SupportIndex(duplicate, upper),
                records,
                h=50,
                pinch_total=check.PINCH_COUNTS[50],
            ),
            9,
            "lies in 2",
        )
        pinched = supports + [replace(owner, label="isolated.pinch", kind="pinch")]
        self.rejection(
            lambda: check.validate_retained(
                check.SupportIndex(pinched, upper),
                records,
                h=50,
                pinch_total=check.PINCH_COUNTS[50],
            ),
            9,
            "lies in PINCH",
        )
        self.rejection(
            lambda: check.validate_retained(
                check.SupportIndex(supports, upper),
                records,
                h=50,
                pinch_total=check.PINCH_COUNTS[50] + 1,
            ),
            9,
            "pinch complement",
        )
        self.rejection(
            lambda: check.validate_retained(
                check.SupportIndex(supports, upper),
                records[:-1],
                h=50,
                pinch_total=check.PINCH_COUNTS[50],
            ),
            9,
            "located=331",
        )
        self.assertEqual((x, kind, label), records[0])

    def test_public_witness_byte_pin_has_a_failing_input_without_editing_inputs(self):
        # A read fault is supplied in memory. No public file is modified and
        # no production command-line option selects alternative witnesses.
        original = Path.read_bytes
        target = check.SCANNER / "assets/case_2e50.tsv.gz"

        def corrupt(path):
            data = original(path)
            return data + b"\x00" if path == target else data

        with patch.object(Path, "read_bytes", corrupt):
            self.rejection(
                lambda: list(check.retained_records(50, self.constants)),
                9,
                "SHA256 differs",
            )

    def test_cli_has_no_relaxation_flags(self):
        for args in (
            [],
            ["--h", "1"],
            ["--constants", "tiny"],
            ["--skip-forcing", "x"],
        ):
            run = subprocess.run(
                [sys.executable, "-B", str(HERE / "check.py"), *args],
                capture_output=True,
                text=True,
                timeout=30,
                cwd=check.ROOT,
                check=False,
            )
            self.assertEqual(run.returncode, 2)
            self.assertEqual(len(run.stdout.splitlines()), 1)
            self.assertTrue(run.stdout.startswith("REJECT 1 "), run.stdout)
            self.assertEqual(run.stderr, "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
