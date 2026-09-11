#!/usr/bin/env python3
"""Verify or reproduce retained Inequalities review bytes. Never execute archived code."""
import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import stat
import sys
import tarfile

SUBJECT = "c96542d63dfb3cbf34639cbdc60a78319f115da7"
TREE = "f30a8ca9a37153047e19173ff55b88fa53f1c39e"
INPUT_SHA = "4c1559c4de47bd1c59a9818789b367199caa15632f195b93eb0637fdebcf0f21"
OPER_SHA = "9e9b26f4b3c8064f7575d1c161c956fe47e04984df6ec34533856db2c9fd97d3"
READY_SHA = "8e92b9be8fb0e81f2fa8d1bd60032209a07cb55bea3765b3df2e3f2c5ee93a32"
COUNTS = {"original_return": 38, "supplemental_inputs": 12}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checked_bytes(data, record, label):
    require(len(data) == record["bytes"], label + ": byte length mismatch")
    require(digest(data) == record["sha256"], label + ": SHA-256 mismatch")
    return data


def safe_name(name):
    require(isinstance(name, str) and bool(name), "empty/non-string member name")
    p = PurePosixPath(name)
    require(bool(p.parts) and not p.is_absolute() and name == p.as_posix(), "noncanonical member name")
    require(all(part not in ("", ".", "..") for part in p.parts), "unsafe member name")
    require("\\" not in name and ":" not in name, "nonportable member name")
    return p


def asset_bytes(home, name):
    p = safe_name(name)
    require(len(p.parts) == 1, "asset must be adjacent to the helper")
    path = home / name
    require(stat.S_ISREG(path.lstat().st_mode), "asset is not a regular file")
    return path.read_bytes()


def unique_rows(rows, key):
    result = {}
    for row in rows:
        value = row[key]
        require(value not in result, "duplicate " + key)
        result[value] = row
    return result


def read_group(home, name, spec):
    packed = checked_bytes(asset_bytes(home, spec["archive"]["path"]), spec["archive"], name)
    map_raw = checked_bytes(asset_bytes(home, spec["member_map"]["path"]), spec["member_map"], name + " member map")
    index = json.loads(map_raw)
    require(index["format_version"] == 1, "unsupported member-map format")
    require(index["archive"] == spec["archive"]["path"], "member-map archive mismatch")
    expected = unique_rows(index["members"], "path")
    require(len(expected) == COUNTS[name] == index["member_count"], "member count mismatch")
    require(list(expected) == sorted(expected), "member-map names are not sorted")
    require(packed[:4] == b"\x1f\x8b\x08\x00" and packed[4:8] == b"\0" * 4, "gzip metadata mismatch")
    tar_bytes = gzip.decompress(packed)
    require(len(tar_bytes) == spec["tar_bytes"] and digest(tar_bytes) == spec["tar_sha256"], "decoded tar identity mismatch")
    data = {}
    with tarfile.open(fileobj=io.BytesIO(tar_bytes), mode="r:") as archive:
        members = archive.getmembers()
        require([m.name for m in members] == list(expected), "tar member order/census mismatch")
        for member in members:
            safe_name(member.name)
            row = expected[member.name]
            require(member.type == tarfile.REGTYPE and member.isfile(), "nonregular archive member")
            require(row["type"] == "regular" and member.mode == int(row["mode"], 8), "member mode/type mismatch")
            require(member.mode == 0o444, "frozen custody file mode mismatch")
            require((member.uid, member.gid, member.mtime) == (0, 0, 0), "tar numeric metadata mismatch")
            require((member.uname, member.gname) == ("", "") and not member.pax_headers, "tar owner/header mismatch")
            stream = archive.extractfile(member)
            require(stream is not None, "member has no byte stream")
            data[member.name] = checked_bytes(stream.read(), row, member.name)
    require(sum(map(len, data.values())) == index["member_bytes"], "decoded member total mismatch")
    directories = unique_rows(index["directories"], "path")
    expected_dirs = {"."}
    for path in data:
        expected_dirs.update(str(p) for p in safe_name(path).parents)
    require(set(directories) == expected_dirs, "directory metadata census mismatch")
    for path, row in directories.items():
        if path != ".":
            safe_name(path)
        mode = int(row["mode"], 8)
        expected_mode = 0o755 if name == "original_return" else 0o555
        require(mode == expected_mode, "custody directory mode mismatch")
    return {"data": data, "index": index, "tar_bytes": tar_bytes, "packed": packed}


def routed_bytes(groups, row):
    require(row["group"] in groups, "unknown custody group")
    safe_name(row["member"])
    return groups[row["group"]]["data"][row["member"]]


def verify(home):
    meta = json.loads(asset_bytes(home, "RETENTION.json"))
    require(meta["format_version"] == 1, "unsupported retention format")
    require(meta["source_subject"] == {"revision": SUBJECT, "tree": TREE}, "subject identity mismatch")
    require(set(meta["archives"]) == set(COUNTS), "custody group mismatch")
    groups = {name: read_group(home, name, meta["archives"][name]) for name in COUNTS}
    originals = groups["original_return"]["data"]
    ready_raw = originals["handoff.ready.json"]
    require(digest(ready_raw) == READY_SHA, "original ready marker mismatch")
    ready = json.loads(ready_raw)
    ready_files = unique_rows(ready["files"], "path")
    require(set(ready_files) == set(originals) - {"handoff.ready.json"}, "original ready roster mismatch")
    require(ready["file_count"] == len(ready_files) == 37, "original ready count mismatch")
    for name, row in ready_files.items():
        safe_name(name)
        checked_bytes(originals[name], row, "ready " + name)
    # This original marker has no total_file_bytes field; its complete hashed
    # roster and the archive member total are checked without inventing one.
    require((ready["subject_revision"], ready["subject_tree"]) == (SUBJECT, TREE), "ready subject mismatch")
    require(ready["input_manifest_sha256"] == INPUT_SHA and ready["operating_manifest_sha256"] == OPER_SHA, "ready manifest binding mismatch")
    input_raw = originals["INPUT_MANIFEST.json"]
    oper_raw = originals["OPERATING_INPUTS.json"]
    require(digest(input_raw) == INPUT_SHA and digest(oper_raw) == OPER_SHA, "original manifest identity mismatch")
    inputs = json.loads(input_raw)
    operating = json.loads(oper_raw)
    require((inputs["subject_revision"], inputs["subject_tree"]) == (SUBJECT, TREE), "input subject mismatch")
    require(operating["subject_pin"] == SUBJECT, "operating subject mismatch")
    declared = unique_rows(inputs["files"], "path")
    routes = unique_rows(meta["git_inputs"], "path")
    require(set(routes) == set(declared) and len(routes) == 11, "whole-Git input census mismatch")
    whole = {}
    required_slices = {}
    for path, spec in declared.items():
        route = routes[path]
        require(spec["revision"] == route["revision"] == SUBJECT, "Git input revision mismatch")
        require(spec["mode"] == route["git_mode"], "Git mode mismatch")
        data = checked_bytes(routed_bytes(groups, route), spec, "Git input " + path)
        checked_bytes(data, route, "mapped Git input " + path)
        blob = hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()
        require(blob == spec["git_blob_sha1"] == route["git_blob_sha1"], "Git blob mismatch")
        whole[path] = data
        for item in spec.get("allowed_excerpts", []) + spec.get("named_subranges", []):
            key = (path, item["label"])
            require(key not in required_slices, "duplicate commissioned slice")
            required_slices[key] = item
    actual_slices = {}
    for row in meta["slices"]:
        key = (row["git_path"], row["label"])
        require(key not in actual_slices and key in required_slices, "unexpected/duplicate slice")
        original = required_slices[key]
        for field in ("bytes", "sha256", "byte_start", "byte_end_exclusive",
                      "first_line", "last_line", "full_line_slice",
                      "ends_with_LF", "line_range_is_covering_only",
                      "byte_offsets_authoritative"):
            require(row[field] == original[field], "slice manifest metadata mismatch")
        data = whole[row["git_path"]]
        lines = data.splitlines(keepends=True)
        first, last = row["first_line"], row["last_line"]
        require(1 <= first <= last <= len(lines), "slice line range mismatch")
        start, end = row["byte_start"], row["byte_end_exclusive"]
        require(0 <= start < end <= len(data), "slice byte interval mismatch")
        require(row["byte_offsets_authoritative"] is True, "slice offset authority mismatch")
        covering_start = sum(map(len, lines[:first-1]))
        covering_end = sum(map(len, lines[:last]))
        first_end = covering_start + len(lines[first-1])
        last_start = covering_end - len(lines[last-1])
        require(covering_start <= start < first_end and last_start < end <= covering_end,
                "slice covering line range mismatch")
        selected = data[start:end]
        full_line = (start, end) == (covering_start, covering_end)
        require(row["full_line_slice"] == full_line, "full-line flag mismatch")
        require(row["line_range_is_covering_only"] == (not full_line), "covering-only flag mismatch")
        require(row["ends_with_LF"] == selected.endswith(b"\n"), "slice LF flag mismatch")
        if full_line:
            require(selected == b"".join(lines[first-1:last]), "full-line bytes mismatch")
        require(selected == routed_bytes(groups, row), "slice retained bytes mismatch")
        checked_bytes(selected, row, "exact slice")
        actual_slices[key] = row
    require(set(actual_slices) == set(required_slices) and len(actual_slices) == 13, "slice census mismatch")
    expected_oper = unique_rows(operating["files"], "path")
    oper_routes = unique_rows(meta["operating_inputs"], "path")
    require(set(oper_routes) == set(expected_oper) and len(oper_routes) == 10, "operating-input census mismatch")
    for name, row in oper_routes.items():
        require(row["group"] == "supplemental_inputs", "operating body is not labeled supplemental")
        data = checked_bytes(routed_bytes(groups, row), row, "mapped operating " + name)
        checked_bytes(data, expected_oper[name], "original operating identity " + name)
    reports = {}
    require({r["original_member"] for r in meta["report_copies"]} == {"REPORT.md", "SOURCE_MAP.md"} and len(meta["report_copies"]) == 2, "report/map copy census mismatch")
    for row in meta["report_copies"]:
        packed = checked_bytes(asset_bytes(home, row["path"]), row, "report/map gzip")
        decoded = gzip.decompress(packed)
        require(decoded == originals[row["original_member"]], "report/map decoded identity mismatch")
        require(len(decoded) == row["decoded_bytes"] and digest(decoded) == row["decoded_sha256"], "report/map metadata mismatch")
        reports[row["path"]] = decoded
    return meta, groups, reports


def compressed_bytes(data):
    output = io.BytesIO()
    with gzip.GzipFile(fileobj=output, mode="wb", filename="", mtime=0, compresslevel=9) as stream:
        stream.write(data)
    return output.getvalue()


def repack(destination, meta, groups, reports):
    destination.mkdir()
    destination.chmod(0o755)
    observations = {}
    for name, group in groups.items():
        output = io.BytesIO()
        with tarfile.open(fileobj=output, mode="w", format=tarfile.GNU_FORMAT) as archive:
            for row in group["index"]["members"]:
                data = group["data"][row["path"]]
                member = tarfile.TarInfo(row["path"])
                member.size = len(data)
                member.mode = int(row["mode"], 8)
                member.uid = member.gid = member.mtime = 0
                member.uname = member.gname = ""
                archive.addfile(member, io.BytesIO(data))
        raw = output.getvalue()
        require(raw == group["tar_bytes"], "repacked tar bytes differ")
        data = compressed_bytes(raw)
        filename = meta["archives"][name]["archive"]["path"]
        with (destination / filename).open("xb") as stream:
            stream.write(data)
        (destination / filename).chmod(0o644)
        observations[filename] = {"bytes": len(data), "sha256": digest(data), "decoded_tar_exact": True, "compressed_bytes_exact": data == group["packed"]}
    for row in meta["report_copies"]:
        filename = row["path"]
        data = compressed_bytes(reports[filename])
        require(gzip.decompress(data) == reports[filename], "repacked report bytes differ")
        with (destination / filename).open("xb") as stream:
            stream.write(data)
        (destination / filename).chmod(0o644)
        observations[filename] = {"bytes": len(data), "sha256": digest(data), "decoded_report_exact": True, "compressed_bytes_exact": len(data) == row["bytes"] and digest(data) == row["sha256"]}
    return observations


def extract(destination, groups):
    destination.mkdir()
    destination.chmod(0o755)
    counts = {}
    for name, group in groups.items():
        root = destination / name
        root.mkdir()
        directories = group["index"]["directories"]
        for row in sorted(directories, key=lambda r: (len(PurePosixPath(r["path"]).parts), r["path"])):
            if row["path"] != ".":
                (root / safe_name(row["path"])).mkdir()
        for row in group["index"]["members"]:
            path = root / safe_name(row["path"])
            with path.open("xb") as stream:
                stream.write(group["data"][row["path"]])
            path.chmod(int(row["mode"], 8))
        for row in sorted(directories, key=lambda r: len(PurePosixPath(r["path"]).parts), reverse=True):
            path = root if row["path"] == "." else root / safe_name(row["path"])
            path.chmod(int(row["mode"], 8))
        counts[name] = len(group["data"])
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--repack-to", type=Path, help="write four reproduced compressed products to a new directory")
    options.add_argument("--extract-to", type=Path, help="write original and supplemental trees with retained modes to a new directory")
    args = parser.parse_args()
    home = Path(__file__).resolve().parent
    meta, groups, reports = verify(home)
    result = {"original_files": 38, "supplemental_files": 12, "git_input_identities": 11, "exact_slices": 13, "operating_bodies": 10, "scope": "custody bytes and modes only; no primary reading or archived-code execution"}
    if args.repack_to is not None:
        result["repacked"] = repack(args.repack_to, meta, groups, reports)
        result["compression_note"] = "Tar/member/report bytes are exact; compressed bytes may depend on Python/zlib version."
    if args.extract_to is not None:
        result["extracted"] = extract(args.extract_to, groups)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError) as error:
        print("custody check failed: " + str(error), file=sys.stderr)
        raise SystemExit(1) from error
