#!/usr/bin/env python3
"""C7: frozen-artifact evidence-wiring and coverage audit.

The leg extracts committed bytes from the pinned commit with ``git archive``
into a temporary directory, then parses the two author drivers with Python's
AST.  It passes only when it reproduces the report's refutation exhibit:
``question3_sharp.py`` calls a seven-rung object “the whole pinned transport
spine” although ``main.py`` defines five further nondegenerate pinned rungs,
and the advertised ``python3 evidence/main.py`` entry point never invokes the
sharp driver.  ``--negative-control`` falsely requires full coverage and must
fail.
"""

from __future__ import annotations

import argparse
import ast
import io
import subprocess
import tarfile
import tempfile
from pathlib import Path


PIN = "a765a146c9ce460af63d4f3568339b40999d2188"
REL = (
    "math/spine_potential/L315_reaching_one_iff_kills/leads/"
    "keyhole_ladder_rigidity"
)


def literal_assignment(tree: ast.AST, name: str, env: dict[str, int] | None = None):
    env = env or {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = (
                node.targets
                if isinstance(node, ast.Assign)
                else [node.target]
            )
            if any(
                isinstance(target, ast.Name) and target.id == name
                for target in targets
            ):
                value = node.value
                if name == "both" and isinstance(value, ast.List):
                    pairs = []
                    for elt in value.elts:
                        if not (
                            isinstance(elt, ast.Call)
                            and isinstance(elt.func, ast.Name)
                            and elt.func.id == "rung"
                        ):
                            raise AssertionError("unexpected both-rung syntax")
                        values = []
                        for arg in elt.args[:2]:
                            if isinstance(arg, ast.Name) and arg.id in env:
                                values.append(env[arg.id])
                            else:
                                values.append(ast.literal_eval(arg))
                        pairs.append(tuple(values))
                    return pairs
                return ast.literal_eval(value)
    raise AssertionError(f"assignment {name!r} not found")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--negative-control", action="store_true")
    args = parser.parse_args()

    root = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True,
        text=True,
        stdout=subprocess.PIPE,
        # Hang guard on the git helper, not on the mathematics.
        timeout=10,
    ).stdout.strip()
    archive = subprocess.run(
        ["git", "archive", PIN, REL],
        cwd=root,
        check=True,
        stdout=subprocess.PIPE,
        # Hang guard on the git helper, not on the mathematics.
        timeout=30,
    ).stdout
    with tempfile.TemporaryDirectory(prefix="rigidity_pin_") as tmp:
        with tarfile.open(fileobj=io.BytesIO(archive), mode="r:") as tar:
            members = tar.getmembers()
            assert all(
                not Path(member.name).is_absolute()
                and ".." not in Path(member.name).parts
                for member in members
            )
            tar.extractall(tmp, members=members, filter="data")
        base = Path(tmp) / REL
        main_source = (base / "evidence/main.py").read_text()
        sharp_source = (base / "evidence/question3_sharp.py").read_text()
        card = (base / "_index.md").read_text()
        evidence_card = (base / "evidence/_index.md").read_text()

    main_tree = ast.parse(main_source)
    sharp_tree = ast.parse(sharp_source)
    spine = [tuple(x) for x in literal_assignment(main_tree, "SPINE")]
    top2 = literal_assignment(sharp_tree, "top2")
    sharp_both = literal_assignment(sharp_tree, "both", {"top2": top2})
    nondegenerate_spine = {pair for pair in spine if pair != (3, 2)}
    missing = nondegenerate_spine - set(sharp_both)
    expected_missing = {
        (27, 17),
        (46, 29),
        (65, 41),
        (84, 53),
        (149, 94),
    }
    if args.negative_control:
        assert not missing
    else:
        assert missing == expected_missing

    called = {
        node.func.id
        for node in ast.walk(main_tree)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name)
    }
    assert "question3_sharp" not in called
    assert "python3 evidence/main.py" in card
    exact_rerun_tail = evidence_card.split("Exact rerun:", 1)[1]
    exact_rerun_block = exact_rerun_tail.split("```sh", 1)[1].split(
        "```", 1
    )[0]
    assert "python3 evidence/main.py" in exact_rerun_block
    assert "question3_sharp.py" not in exact_rerun_block

    print(
        "REFUTATION C7 EVIDENCE COVERAGE: sharp L** omits",
        sorted(missing),
    )
    print(
        "REFUTATION C7 WIRING: advertised evidence/main.py does not invoke "
        "question3_sharp.py"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
