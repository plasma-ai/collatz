"""Driver: the sustainability lead's exact checks.

Runs the R-A pd-sparsity check (the record-ledger identity, the
depth-supply cap, and the assembled sparsity law on every maximal Q>V
stretch, V in {1, 2, 4, 8}, all odd seeds <= 20,000, coefficient
mutation control), the independent SUST recomputation (the exact
Delta identity on seeds 1..199 and the exhaustive pd/clock-horizon
table for B = 1..16), and the FS-escape instrument battery: the
rational-germ probe (transfer laws, repaired value ceiling, collapse
laws, kill tests; JSON written to a temporary directory), the
transfer-law audit, the independent re-derivation on disjoint bands,
and the independent verification battery (eleven registered
mutations, own bands). All exact-arithmetic; expected runtime is
under a minute. Exits non-zero if any check fails.
"""
import os, runpy, sys, tempfile

os.chdir(os.path.dirname(os.path.abspath(__file__)))
outdir = tempfile.mkdtemp(prefix="fs_escape_evidence.")
for script, extra in (
    ("pd_sparsity_check.py", []),
    ("indep_sust.py", []),
    ("rational_germ_probe.py",
     ["--seed-max", "100000", "--flat-max", "1000",
      "--output", os.path.join(outdir, "rational_germ_results.json")]),
    ("transfer_law_audit.py",
     ["--output", os.path.join(outdir, "transfer_law_audit_results.json")]),
    ("independent_check.py", []),
    ("resolve_independent_verification.py", []),
):
    sys.argv = [script] + extra
    try:
        module = runpy.run_path(script, run_name="__main__")
    except SystemExit as exc:
        if exc.code not in (0, None):
            sys.exit(exc.code)
    else:
        if module.get("FAILS"):
            sys.exit(1)
print("SUSTAINABILITY-FINITIZATION EVIDENCE: ALL CHECKS PASS")
