#!/usr/bin/env python3
"""Page-coupled audit of L587's repaired and residual dossier surfaces."""

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path


def compact(text: str) -> str:
    return " ".join(text.split())


def load(subject: Path, relative: str) -> str:
    path = subject / relative
    if not path.is_file():
        raise AssertionError(f"missing frozen surface: {relative}")
    return path.read_text()


def check_keeper(subject: Path) -> tuple[bool, list[str]]:
    card = compact(load(subject, "_index.md"))
    keeper = compact(load(subject, "evidence/verify/_index.md"))
    script = load(subject, "evidence/verify/uniform_and_surface.py")
    card_current = (
        "the verifier's 922-row exact scan is now corroboration, not the warrant"
        in card
    )
    keeper_stale = "the wrap seams' current warrant" in keeper
    historical_labels = all(
        label in script
        for label in (
            "frozen card's V>=-1 sentence has an exact counterexample",
            "frozen proof's wrap nu=0 sentence has an exact counterexample",
            "large-magnitude decimal inequality is false inside claim scope",
        )
    )
    page_coupled = "read_text(" in script or "open(" in script
    found = card_current and keeper_stale and historical_labels and not page_coupled
    details = [
        f"CARD_CORROBORATION_NOT_WARRANT={card_current}",
        f"KEEPER_CURRENT_WARRANT={keeper_stale}",
        f"KEEPER_HISTORICAL_LABELS={historical_labels}",
        f"KEEPER_READS_CURRENT_PAGE={page_coupled}",
    ]
    return found, details


def loop_inventory(tree: ast.AST) -> tuple[list[int], set[int]]:
    ranges: list[int] = []
    level_literals: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "range":
                for arg in node.args:
                    if isinstance(arg, ast.Constant) and isinstance(arg.value, int):
                        ranges.append(arg.value)
            elif node.func.id == "Level" and node.args:
                arg = node.args[0]
                if isinstance(arg, ast.Constant) and isinstance(arg.value, int):
                    level_literals.add(arg.value)
    return ranges, level_literals


def check_j22(subject: Path) -> tuple[bool, list[str]]:
    card = compact(load(subject, "_index.md"))
    source = load(subject, "evidence/cover/main.py")
    tree = ast.parse(source)
    claimed = "was verified exactly through `j = 22`" in card
    cf_depths: list[int] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Name)
            and node.func.id == "cf_and_convergents"
            and node.args
            and isinstance(node.args[0], ast.Constant)
            and isinstance(node.args[0].value, int)
        ):
            cf_depths.append(node.args[0].value)
    ranges, level_literals = loop_inventory(tree)
    module = ast.parse(source)
    certificate_levels: set[int] = set()
    for node in module.body:
        if isinstance(node, ast.Assign):
            if any(isinstance(t, ast.Name) and t.id == "LEVELS" for t in node.targets):
                if isinstance(node.value, (ast.Tuple, ast.List)):
                    certificate_levels = {
                        x.value
                        for x in node.value.elts
                        if isinstance(x, ast.Constant) and isinstance(x.value, int)
                    }
    # The relevant explicit import loop is range(3, 11); no dynamic level
    # source exists in this self-contained driver.
    import_through_ten = 3 in ranges and 11 in ranges
    no_twenty_two = 22 not in ranges and 22 not in level_literals
    found = (
        claimed
        and cf_depths == [14]
        and import_through_ten
        and certificate_levels == {5, 7, 8}
        and no_twenty_two
    )
    details = [
        f"CARD_CLAIMS_J22={claimed}",
        f"CF_DEPTHS={cf_depths}",
        f"IMPORT_LOOP_RANGE_3_11={import_through_ten}",
        f"CERTIFICATE_LEVELS={sorted(certificate_levels)}",
        f"NO_ENGINE_LEVEL_22={no_twenty_two}",
    ]
    return found, details


def check_docstring(subject: Path) -> tuple[bool, list[str]]:
    source = load(subject, "evidence/cover/main.py")
    tree = ast.parse(source)
    doc = ast.get_docstring(tree, clean=False) or ""
    admits_decimal = (
        "fixed-precision Decimal.ln() approximants" in doc
        and "not certified" in doc
    )
    uses_decimal_ln = bool(re.search(r"Decimal\([^\n]+\)\.ln\(\)", source))
    honest = admits_decimal and uses_decimal_ln
    return honest, [
        f"DOCSTRING_ADMITS_UNCERTIFIED_DECIMAL={admits_decimal}",
        f"CODE_USES_DECIMAL_LN={uses_decimal_ln}",
    ]


def check_generator(subject: Path) -> tuple[bool, list[str]]:
    source = load(subject, "evidence/mag2_census/main.py")
    preserves = (
        'if child.name == "_index.md":' in source
        and "continue" in source
        and "shutil.rmtree(out)" not in source
    )
    return preserves, [
        f"SOURCE_PRESERVES_INDEX={preserves}",
        f"SOURCE_HAS_WHOLE_OUTPUT_RMTREE={'shutil.rmtree(out)' in source}",
    ]


CHECKS = {
    "keeper": (check_keeper, "RESIDUAL_KEEPER_CONTRADICTION"),
    "j22": (check_j22, "RESIDUAL_J22_REPRODUCIBILITY"),
    "docstring": (check_docstring, "REPAIRED_DOCSTRING"),
    "generator": (check_generator, "REPAIRED_INDEX_PRESERVATION"),
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--subject", required=True, type=Path)
    parser.add_argument("--check", required=True, choices=sorted(CHECKS))
    args = parser.parse_args()
    fn, label = CHECKS[args.check]
    try:
        ok, details = fn(args.subject.resolve())
    except (AssertionError, OSError, SyntaxError) as exc:
        print(f"FAIL {label}: {exc}")
        print("VERDICT=FAIL")
        return 1
    for detail in details:
        print(detail)
    print(f"{'PASS' if ok else 'FAIL'} {label}")
    print("VERDICT=" + ("PASS" if ok else "FAIL"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
