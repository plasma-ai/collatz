#!/usr/bin/env python3
"""Independent current-pin audit of the YAH stage-(b) artifact repairs.

This does not execute or import any author or keeper code.  It reads the
frozen bytes with ``git show``, parses Python syntax with ``ast``, scans
Markdown code spans from right to left, and recomputes canonical JSON hashes.
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess
import sys


PIN = "d89c1ec9aba791c8e7fdc355204e46a030fc7fde"
BASE = (
    "math/g2_divergence/L568_coset_minimum_reduction/routes/"
    "yah_termination_certificates/evidence/stage_b"
)
EVIDENCE = BASE.rsplit("/", 1)[0]


def git_bytes(repo: Path, relative: str) -> bytes:
    return subprocess.check_output(
        ["git", "-C", str(repo), "show", f"{PIN}:{relative}"]
    )


def exists(repo: Path, relative: str) -> bool:
    return (
        subprocess.run(
            ["git", "-C", str(repo), "cat-file", "-e", f"{PIN}:{relative}"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=False,
        ).returncode
        == 0
    )


def canonical_rule_hash(rules: list[object]) -> str:
    raw = json.dumps(rules, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(raw).hexdigest()


def code_spans(markdown: str) -> list[str]:
    """Return single-backtick spans by a delimiter walk, not a regex."""
    pieces = markdown.split("`")
    return [pieces[index] for index in range(1, len(pieces), 2)]


def wrapper_shape(source: str) -> dict[str, object]:
    tree = ast.parse(source)
    parent_assignment = False
    command_names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "src"
            for target in node.targets
        ):
            parent_assignment = (
                isinstance(node.value, ast.Attribute)
                and isinstance(node.value.value, ast.Name)
                and node.value.value.id == "here"
                and node.value.attr == "parent"
            )
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            if node.value in {"encoding_driver.py", "independent_audit.py"}:
                command_names.add(node.value)
    return {
        "source_is_stage_b_parent": parent_assignment,
        "command_names": sorted(command_names),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--tamper",
        action="store_true",
        help="flip a checked compact-rule token; the embedded hash must reject it",
    )
    args = parser.parse_args()

    repo = Path(
        subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], text=True
        ).strip()
    )

    wrapper = git_bytes(repo, f"{BASE}/run_fresh_stage_a.py").decode()
    shape = wrapper_shape(wrapper)
    wrapper_ok = (
        shape["source_is_stage_b_parent"]
        and shape["command_names"]
        == ["encoding_driver.py", "independent_audit.py"]
        and exists(repo, f"{EVIDENCE}/encoding_driver.py")
        and exists(repo, f"{EVIDENCE}/independent_audit.py")
    )

    provenance_lines = git_bytes(repo, f"{BASE}/source_sha256.txt").decode().splitlines()
    digest, source_name = provenance_lines[0].split(maxsplit=1)
    digest_is_hex256 = len(digest) == 64 and all(ch in "0123456789abcdef" for ch in digest)
    source_at_record_path = exists(repo, f"{BASE}/{source_name}")
    source_at_repo_path = exists(repo, source_name)
    annotation_admits_unverifiable = any(
        "cannot be recomputed" in line for line in provenance_lines[1:]
    )
    provenance_resolves = source_at_record_path or source_at_repo_path

    audit_text = git_bytes(repo, f"{BASE}/ENCODING_LEMMA_AUDIT.md").decode()
    spans = code_spans(audit_text)
    legacy_absent = all(
        name not in spans for name in ("generated_rules.json", "typed_rules.json")
    )
    replacement_citations = {
        name: name in spans
        for name in (
            "literal_srs_smoke.py",
            "full_typed_srs_smoke.py",
            "compact_typed_rules.json",
        )
    }
    cited_files_resolve = all(exists(repo, f"{BASE}/{name}") for name in replacement_citations)

    compact = json.loads(git_bytes(repo, f"{BASE}/compact_typed_rules.json"))
    counter = json.loads(git_bytes(repo, f"{BASE}/binary_counter_rules.json"))
    if args.tamper:
        # Perturb a quantity checked by the normal hash predicate, without
        # changing the claimed embedded digest.
        compact["rules"][0]["rhs"][0] += "_TAMPER"
    compact_hash_ok = compact["sha256"] == canonical_rule_hash(compact["rules"])
    counter_hash_ok = counter["sha256"] == canonical_rule_hash(counter["rules"])
    inventory_ok = (
        compact["count"] == len(compact["rules"]) == 223
        and counter["count"] == len(counter["rules"]) == 91
        and all(compact["rules"].count(rule) == 1 for rule in counter["rules"])
    )

    keeper = git_bytes(repo, f"{BASE}/verify_lots/independent_lot1.py").decode()
    keeper_tree = ast.parse(keeper)
    keeper_pins = [
        node.value.value
        for node in ast.walk(keeper_tree)
        if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "PIN" for t in node.targets)
        and isinstance(node.value, ast.Constant)
        and isinstance(node.value.value, str)
    ]
    keeper_pin = keeper_pins[0] if len(keeper_pins) == 1 else None

    result = {
        "pin": PIN,
        "exact_arithmetic": "byte strings, integer counts, and SHA-256 only; no floats",
        "wrapper_path": {**shape, "resolves_at_pin": bool(wrapper_ok)},
        "provenance": {
            "digest": digest,
            "digest_is_hex_sha256": digest_is_hex256,
            "recorded_source": source_name,
            "source_at_record_path": source_at_record_path,
            "source_at_repo_path": source_at_repo_path,
            "annotation_admits_unverifiable": annotation_admits_unverifiable,
            "provenance_resolves_from_frozen_bytes": provenance_resolves,
        },
        "citation_repair": {
            "legacy_uncommitted_names_absent": legacy_absent,
            "replacement_citations": replacement_citations,
            "all_replacement_files_resolve": cited_files_resolve,
            "compact_count": len(compact["rules"]),
            "compact_hash_matches": compact_hash_ok,
            "counter_count": len(counter["rules"]),
            "counter_hash_matches": counter_hash_ok,
            "counter_rules_each_once_in_compact": inventory_ok,
        },
        "keeper_scope": {
            "keeper_embedded_pin": keeper_pin,
            "keeper_checks_current_repair_pin": keeper_pin == PIN,
        },
    }
    print(json.dumps(result, indent=2, sort_keys=True))

    if args.tamper:
        if compact_hash_ok:
            print("RED-TOOTH-FAIL: tampered rule escaped compact hash", file=sys.stderr)
            return 2
        print("RED: compact rule 0 token tamper rejected by embedded SHA-256", file=sys.stderr)
        return 1

    hard_checks = [
        wrapper_ok,
        digest_is_hex256,
        annotation_admits_unverifiable,
        legacy_absent,
        all(replacement_citations.values()),
        cited_files_resolve,
        compact_hash_ok,
        counter_hash_ok,
        inventory_ok,
        keeper_pin is not None,
    ]
    if not all(hard_checks):
        print("RED: a fidelity predicate unexpectedly failed", file=sys.stderr)
        return 2
    if not provenance_resolves:
        print(
            "FINDING: the annotation is honest, but the recorded PDF and its digest "
            "do not resolve from frozen bytes",
            file=sys.stderr,
        )
    if keeper_pin != PIN:
        print(
            f"SCOPE: adopted keeper reads pre-repair pin {keeper_pin}, not current pin {PIN}",
            file=sys.stderr,
        )
    print("GREEN: current-pin repair audit completed and discriminating findings reproduced")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
