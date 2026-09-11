"""Check retained Maynard source-review custody; never execute archived code.

The default is read-only. --extract writes original and supplemental members
to a new destination. This verifies bytes and ranges, not mathematics, reviewer
independence, rendering fidelity, original runtime closure, or a tier.
"""

from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import tarfile


class CustodyError(Exception):
    """A declared identity or bounded member rule did not hold."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CustodyError(message)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def relative_name(name: str) -> str:
    path = PurePosixPath(name)
    require(
        bool(name)
        and not path.is_absolute()
        and ".." not in path.parts
        and str(path) == name,
        "Unsafe or noncanonical relative member name",
    )
    return name


def identity(data: bytes, row: dict, label: str) -> None:
    require(len(data) == row["bytes"], f"Size mismatch: {label}")
    require(digest(data) == row["sha256"], f"Hash mismatch: {label}")


def checked_artifact(home: Path, retention: dict, name: str) -> bytes:
    relative_name(name)
    path = home / name
    require(not path.is_symlink() and path.is_file(), f"Not regular: {name}")
    data = path.read_bytes()
    identity(data, retention["artifacts"][name], name)
    return data


def archive_members(data: bytes, member_map: dict) -> dict[str, bytes]:
    rows = member_map["members"]
    expected = {relative_name(row["member"]): row for row in rows}
    require(len(expected) == len(rows), "Duplicate declared archive member")
    result = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:xz") as archive:
        members = archive.getmembers()
        require(
            len(members) == len(expected) == member_map["member_count"],
            "Archive member count differs",
        )
        for member in members:
            name = relative_name(member.name)
            require(name in expected and name not in result, "Unexpected member")
            row = expected[name]
            require(member.isfile(), f"Non-regular member: {name}")
            require(not member.issym() and not member.islnk(), "Link member")
            require(member.sparse is None, "Sparse member")
            require(member.mode == int(row["archive_mode"], 8), "Mode differs")
            require(
                member.uid == member.gid == member.mtime == 0
                and member.uname == member.gname == "",
                "Archive metadata differs from normalized packing contract",
            )
            require(set(member.pax_headers) <= {"path"}, "Unexpected PAX field")
            require(member.size == row["bytes"], "Declared member size differs")
            stream = archive.extractfile(member)
            require(stream is not None, "Missing regular member stream")
            with stream:
                contents = stream.read(row["bytes"] + 1)
            identity(contents, row, name)
            result[name] = contents
    return result


def verify(home: Path) -> dict[str, dict[str, bytes]]:
    retention_path = home / "RETENTION.json"
    require(
        not retention_path.is_symlink() and retention_path.is_file(),
        "RETENTION.json must be regular",
    )
    retention = json.loads(retention_path.read_bytes())
    original_map = json.loads(
        checked_artifact(home, retention, "ORIGINAL_RETURN_MEMBERS.json")
    )
    supplement_map = json.loads(
        checked_artifact(home, retention, "SUPPLEMENTAL_GIT_MEMBERS.json")
    )
    resolution = json.loads(
        checked_artifact(home, retention, "INPUT_RESOLUTION.json")
    )
    original = archive_members(
        checked_artifact(home, retention, "original_return.tar.xz"), original_map
    )
    supplement = archive_members(
        checked_artifact(home, retention, "supplemental_git.tar.xz"), supplement_map
    )
    groups = {"original_return": original, "supplemental_git": supplement}
    ready_data = original["handoff.ready.json"]
    identity(ready_data, retention["original_ready"], "Original ready")
    ready = json.loads(ready_data)
    require(ready["ready"] is True, "Original ready flag differs")
    require(
        ready["frozen_subject_revision"] == retention["reviewed_subject"],
        "Original ready subject differs",
    )
    require(
        ready["frozen_subject_tree"] == retention["reviewed_tree"],
        "Original ready tree differs",
    )
    rows = ready["files"]
    names = [relative_name(row["path"]) for row in rows]
    require(len(names) == len(set(names)) == ready["file_count"] == 37, "Ready count")
    require(set(original) == set(names) | {"handoff.ready.json"}, "Original census")
    require(sum(row["bytes"] for row in rows) == ready["total_listed_bytes"], "Total")
    for row in rows:
        identity(original[row["path"]], row, row["path"])

    inputs = json.loads(original["INPUT_MANIFEST.json"])
    operating = json.loads(original["OPERATING_INPUTS.json"])
    require(inputs["subject_revision"] == retention["reviewed_subject"], "Input pin")
    require(inputs["subject_tree"] == retention["reviewed_tree"], "Input tree")
    require(digest(original["INPUT_MANIFEST.json"]) == ready["input_manifest_sha256"],
            "Ready input binding")
    routes = {row["source_path"]: row for row in resolution["git_inputs"]}
    require(len(routes) == len(resolution["git_inputs"]) == 11, "Git route count")
    require(set(routes) == {row["path"] for row in inputs["files"]}, "Git route set")
    for row in inputs["files"]:
        route = routes[row["path"]]
        full = groups[route["archive_group"]][route["member"]]
        identity(full, row, row["path"])
        require(route["source_mode"] == row["mode"], "Git mode route differs")
        blob = hashlib.sha1(
            b"blob " + str(len(full)).encode("ascii") + b"\0" + full,
            usedforsecurity=False,
        ).hexdigest()
        require(blob == row["git_blob_sha1"], "Git blob identity differs")
        lines = full.splitlines(keepends=True)
        for excerpt in route["retained_extractions"]:
            retained = original[excerpt["keeper_path"]]
            if excerpt["label"] == "full":
                selected = full
            else:
                start, end = excerpt["start_byte"], excerpt["end_byte"]
                require(0 <= start < end <= len(full), "Excerpt byte bounds")
                selected = full[start:end]
                first, last = excerpt["first_line"], excerpt["last_line"]
                require(1 <= first <= last <= len(lines), "Excerpt line bounds")
                lo = sum(len(line) for line in lines[: first - 1])
                hi = sum(len(line) for line in lines[:last])
                if excerpt["label"] == "citation-line-342":
                    require(lo <= start < end <= hi, "Citation line containment")
                else:
                    require([lo, hi] == [start, end], "LF-inclusive line interval")
            identity(selected, excerpt, excerpt["label"])
            require(retained == selected, "Retained extraction differs")
        for excerpt in row.get("allowed_excerpts", []) + row.get(
            "note_and_context_subranges", []
        ):
            start, end = excerpt["full_file_byte_interval_zero_based_half_open"]
            selected = full[start:end]
            identity(selected, excerpt, "Input-declared excerpt")
            require(
                selected == b"".join(
                    lines[excerpt["first_line"] - 1 : excerpt["last_line"]]
                ),
                "Input excerpt line bytes differ",
            )
        if "assessed_citation_byte_slice" in row:
            citation = row["assessed_citation_byte_slice"]
            start, end = citation["full_file_byte_interval_zero_based_half_open"]
            identity(full[start:end], citation, "Citation")
            require(
                full[start:end] == citation["literal_utf8"].encode(),
                "Citation literal differs",
            )
        if row["path"] == "collatz/library/_index.md":
            require(lines[969] == b"***\n", "Holding-policy separator differs")
    require(len(operating["files"]) == 10, "Operating body count")
    for row in operating["files"]:
        member = "operating_inputs/native/" + relative_name(row["path"])
        identity(original[member], row, member)
    for name in ["REPORT.md", "SOURCE_MAP.md"]:
        compressed = checked_artifact(home, retention, name + ".gz")
        require(gzip.decompress(compressed) == original[name], "Report duplicate")
    return groups


def extract_new(destination: Path, groups: dict[str, dict[str, bytes]]) -> None:
    require(
        not destination.exists() and not destination.is_symlink(),
        "Extraction destination must not exist",
    )
    destination.mkdir()
    for group, members in groups.items():
        for name, data in sorted(members.items()):
            target = destination / group / relative_name(name)
            target.parent.mkdir(parents=True, exist_ok=True)
            with target.open("xb") as stream:
                require(stream.write(data) == len(data), "Short extraction write")
            target.chmod(0o444)
    # Copies are deliberately non-executable. Original observed/archive modes
    # remain in the member maps; no archived script is imported or invoked.


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--extract", type=Path, help="After checking, write to a new directory"
    )
    args = parser.parse_args()
    try:
        groups = verify(Path(__file__).resolve().parent)
        if args.extract is not None:
            extract_new(args.extract, groups)
    except (CustodyError, OSError, ValueError, KeyError, TypeError, tarfile.TarError) as exc:
        print(f"Custody check failed: {exc}")
        return 1
    print("Custody verified: 38 original files, 2 supplemental Git files.")
    print("No proof, mathematical application, tier, or runtime closure is verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
