"""Thin exit-0 driver: the fixed-t prefix floor, enumerated and certified,
plus the bounded legs of the obstruction-(a) closure and the counting face.

Leg 1 enumerates min I_0(j, j-t) exactly for t = 2..6 through j = 20
(cylinder residues, exact integers; the internal residue formula
cross-validated against a direct carry recurrence through j = 12), then
checks every enumerated minimum against the candidate proof's rational
certificate floor(log2(n+1)) * (8^(t+1) - 5^(t+1)) >= 3 * 5^t * (j - t).
Leg 2 (relaxation_probe.py, V <= 16) verifies the flat size-relaxed
witness rows exactly in Fraction arithmetic and that the d-1 boundary
mutation destroys the strict Q > V choice on every row.  Leg 3
(candidate_b_probe.py, K <= 2000) verifies the defined-c e.p. prefix
floor with zero violations AND that the order-only c column (the
falsified survey column) violates somewhere.  Leg 4 (census_audit.py at
N = 16, census_source.py at N = 18) verifies the residue bijection, the
three-semantics agreement, the direct-vs-tree enumerator agreement, the
gauge-no-carry mutation firing at every V, and the ledger coefficient-2
mutation firing at V >= 2.
"""

import json
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent


def run(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(HERE / script), *args],
        capture_output=True, text=True, check=True)


def main() -> int:
    proc = run("residue_floor.py", "--max-j", "20",
               "--t-min", "2", "--t-max", "6", "--time-cap", "60",
               "--validate-through-j", "12")
    out = json.loads(proc.stdout)
    assert not out["timed_out"]
    rows = out["rows"]
    assert len(rows) > 0
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
        json.dump(out, fh)
        path = fh.name
    proc2 = run("check_proved_floor.py", "--input", path)
    verdict = json.loads(proc2.stdout)
    assert verdict["failures"] == []
    print(f"fixed-t floor green: {len(rows)} enumerated minima, "
          f"{verdict['rows_checked']} certificate checks, 0 failures, "
          f"min integer slack {verdict['minimum_integer_bit_floor_slack']}")

    with tempfile.TemporaryDirectory() as td:
        relax_out = pathlib.Path(td) / "relax.json"
        proc = run("relaxation_probe.py", "--V-max", "16",
                   "--periods", "60", "--output", str(relax_out))
        relax = json.loads(relax_out.read_text())
        assert relax["failures"] == []
        for row in relax["rows"]:
            assert row["Q_gt_V"] and row["mantissa_min_ge_1"]
            assert row["period_slope_gt_1"]
            assert row["first_period_with_full_gauge_gt_V"] is not None
            assert not row["d_minus_one_mutation"]["Q_gt_V"], (
                "d-1 boundary mutation must destroy Q > V on every row")
        print(f"relaxation wall green: {len(relax['rows'])} flat-witness "
              "rows exact, d-1 mutation fired on every row")

        cb_out = pathlib.Path(td) / "cb.json"
        proc = run("candidate_b_probe.py", "--d-min", "2", "--d-max", "8",
                   "--K-cap", "10000", "--output", str(cb_out))
        cb = json.loads(cb_out.read_text())
        assert all(not r["candidate_bound_violations"] for r in cb["rows"])
        assert any(not r["survey_column_equals_defined_c"]
                   for r in cb["rows"]), "the falsified order-only column"
        d2 = next(r for r in cb["rows"] if r["d"] == 2)
        assert d2["order_only_bound_violations"], (
            "the order-only c column must violate at d = 2 (nu = -5)")
        assert all(not r["c_minus_one_mutation_first_violations"]
                   for r in cb["rows"]), (
            "c - 1 also passes on these rows: the defined c is sufficient, "
            "not tight -- a firing here means the flat-word table changed")
        print(f"candidate-B green: defined-c lemma 0 violations on "
              f"{len(cb['rows'])} flat words (K through "
              f"{max(r['K_tested_through'] for r in cb['rows'])}), "
              "order-only column refuted at d = 2")

        audit_out = pathlib.Path(td) / "audit.json"
        run("census_audit.py", "--N", "16", "--F", "12",
            "--V", "1", "2", "4", "8", "--output", str(audit_out))
        audit = json.loads(audit_out.read_text())
        bij = audit["correct_residue_bijection"]
        assert bij["unique"] == bij["expected"] == 32768
        assert bij["roundtrip_failures"] == []
        for v, row in audit["rows"].items():
            assert row["A_equals_B_equals_literal"] is True
            assert row["gauge_count_changed"] is True, (
                f"gauge-no-carry mutation must fire at V={v}")
        print("census audit green: N=16 bijection exact, three semantics "
              "agree, gauge-no-carry mutation fired at every V")

    both = run("census_source.py", "both", "--N", "18", "--F", "12",
               "--V", "1,2,4,8", "--procs", "4")
    lines = [json.loads(x) for x in both.stdout.splitlines() if x.strip()]
    direct = next(x for x in lines if x["mode"] == "direct")
    tree = next(x for x in lines if x["mode"] == "tree")
    for key in ("count", "min", "checksum"):
        assert direct[key] == tree[key], f"enumerator disagreement on {key}"
    mut = run("census_source.py", "tree", "--N", "18", "--F", "12",
              "--V", "1,2,4,8", "--procs", "4", "--mutate-ledger")
    mrow = json.loads(mut.stdout.splitlines()[-1])
    changed = [v for v in ("2", "4", "8")
               if mrow["count"][v] != direct["count"][v]]
    assert changed == ["2", "4", "8"], (
        "ledger coefficient-2 mutation must change counts at V >= 2")
    print("census enumerators green: direct = tree at N=18 on count/min/"
          "checksum, ledger mutation fired at V = 2, 4, 8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
