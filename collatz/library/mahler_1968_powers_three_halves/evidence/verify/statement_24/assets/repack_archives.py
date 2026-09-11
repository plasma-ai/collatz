"""Verify/repack retained source-review bytes without Git, rendering, or helpers.

This standard-library custody recipe interprets identity JSON and byte slices
only. Original source, PDF, PNG, and helper bodies are opaque and never run.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import tarfile


def digest(body: bytes) -> str:
    return hashlib.sha256(body).hexdigest()


def compressed(body: bytes) -> bytes:
    out = io.BytesIO()
    with gzip.GzipFile(fileobj=out, mode="wb", filename="", mtime=0, compresslevel=9) as stream:
        stream.write(body)
    return out.getvalue()


def packed(members: list[dict], bodies: dict[str, bytes]) -> bytes:
    out = io.BytesIO()
    with tarfile.open(fileobj=out, mode="w", format=tarfile.PAX_FORMAT) as archive:
        for row in sorted(members, key=lambda item: item["path"]):
            info = tarfile.TarInfo(row["path"])
            info.size = len(bodies[row["path"]])
            info.mode = int(row["mode"], 8)
            info.uid = info.gid = 0
            info.uname = info.gname = ""
            info.mtime = 0
            info.pax_headers = {}
            archive.addfile(info, io.BytesIO(bodies[row["path"]]))
    return compressed(out.getvalue())


def read_archive(assets: Path, label: str) -> tuple[dict, dict[str, bytes]]:
    member_map = json.loads((assets / (label + ".members.json")).read_bytes())
    declared = {row["path"]: row for row in member_map["members"]}
    assert len(declared) == member_map["member_count"]
    bodies = {}
    with tarfile.open(assets / member_map["archive"], mode="r:gz") as archive:
        actual = archive.getmembers()
        assert [entry.name for entry in actual] == sorted(declared)
        for entry in actual:
            pure = PurePosixPath(entry.name)
            assert not pure.is_absolute() and ".." not in pure.parts
            assert entry.isfile() and not entry.issym() and not entry.islnk()
            assert entry.uid == entry.gid == 0 and entry.uname == entry.gname == ""
            assert entry.mtime == 0
            row = declared[entry.name]
            body = archive.extractfile(entry).read()
            assert entry.mode == int(row["mode"], 8)
            assert entry.size == row["bytes"] == len(body)
            assert digest(body) == row["sha256"]
            bodies[entry.name] = body
    assert sum(map(len, bodies.values())) == member_map["member_bytes"]
    return member_map, bodies


def verify(assets: Path, repack_to: Path | None = None) -> dict:
    retention = json.loads((assets / "RETENTION.json").read_bytes())
    maps, bodies = {}, {}
    for label in ["original_return", "supplemental_inputs"]:
        maps[label], bodies[label] = read_archive(assets, label)
        archive_record = next(row for row in retention["archives"] if row["label"] == label)
        archive_body = (assets / archive_record["path"]).read_bytes()
        assert len(archive_body) == archive_record["bytes"]
        assert digest(archive_body) == archive_record["sha256"]
        map_body = (assets / archive_record["member_map"]).read_bytes()
        assert digest(map_body) == archive_record["member_map_sha256"]

    original = bodies["original_return"]
    ready = json.loads(original["handoff.ready.json"])
    assert len(ready["files"]) == 26 and len(original) == 27
    assert set(original) == {row["path"] for row in ready["files"]} | {"handoff.ready.json"}
    for row in ready["files"]:
        assert len(original[row["path"]]) == row["bytes"]
        assert digest(original[row["path"]]) == row["sha256"]
    assert digest(original["handoff.ready.json"]) == retention["original_ready"]["sha256"]
    manifest = json.loads(original["keeper_inputs/INPUT_MANIFEST.json"])
    operating = json.loads(original["keeper_inputs/OPERATING_INPUTS.json"])
    assert digest(original["keeper_inputs/INPUT_MANIFEST.json"]) == ready["input_manifest_sha256"]
    assert digest(original["keeper_inputs/OPERATING_INPUTS.json"]) == ready["operating_manifest_sha256"]
    assert manifest["subject_revision"] == ready["subject_revision"] == retention["reviewed_subject"]["revision"]
    assert manifest["subject_tree"] == ready["subject_tree"] == retention["reviewed_subject"]["tree"]

    def resolve(locator: dict) -> bytes:
        return bodies[locator["archive"]][locator["member"]]

    by_path = {row["path"]: row for row in retention["git_inputs"]}
    assert set(by_path) == {row["path"] for row in manifest["files"]}
    for row in manifest["files"]:
        body = resolve(by_path[row["path"]]["retained_whole"])
        assert len(body) == row["bytes"] and digest(body) == row["sha256"]
        blob_hash = hashlib.sha1(b"blob " + str(len(body)).encode() + b"\0" + body).hexdigest()
        assert blob_hash == row["git_blob_sha1"]
        lines = body.splitlines(keepends=True)
        for part in row.get("allowed_excerpts", []) + row.get("note_and_context_subranges", []):
            selected = b"".join(lines[part["first_line"] - 1:part["last_line"]])
            start = sum(map(len, lines[:part["first_line"] - 1]))
            assert [start, start + len(selected)] == [part["byte_start"], part["byte_end_exclusive"]]
            assert len(selected) == part["bytes"] and digest(selected) == part["sha256"]
            locator = next(item for item in retention["exact_slices"] if item["source_path"] == row["path"] and item["first_line"] == part["first_line"] and item["last_line"] == part["last_line"])
            assert selected == resolve(locator["retained_slice"])
    op_map = {row["path"]: row for row in retention["operating_inputs"]}
    assert len(op_map) == len(operating["files"]) == 10
    for row in operating["files"]:
        body = resolve(op_map[row["path"]]["retained_body"])
        assert len(body) == row["bytes"] and digest(body) == row["sha256"]

    for row in retention["report_and_map_copies"]:
        body = (assets / row["gzip_path"]).read_bytes()
        assert len(body) == row["gzip_bytes"] and digest(body) == row["gzip_sha256"]
        assert gzip.decompress(body) == original[row["original_member"]]

    result = {"original_files": len(original), "supplemental_files": len(bodies["supplemental_inputs"]), "git_input_identities": len(by_path), "exact_slices": len(retention["exact_slices"]), "operating_bodies": len(op_map), "scope": "byte identity and packaging only; no source/primary/helper semantics or execution"}
    if repack_to is not None:
        assert not repack_to.exists(), "Repack destination must not exist."
        repack_to.mkdir(parents=True)
        repacked = {}
        for label in maps:
            data = packed(maps[label]["members"], bodies[label])
            name = label + ".tar.gz"
            (repack_to / name).write_bytes(data)
            original_data = (assets / name).read_bytes()
            repacked[name] = {"bytes": len(data), "sha256": digest(data), "exact_compressed_bytes": data == original_data, "exact_tar_bytes": gzip.decompress(data) == gzip.decompress(original_data)}
            assert repacked[name]["exact_tar_bytes"]
        for row in retention["report_and_map_copies"]:
            data = compressed(original[row["original_member"]])
            (repack_to / row["gzip_path"]).write_bytes(data)
            repacked[row["gzip_path"]] = {"bytes": len(data), "sha256": digest(data), "exact_compressed_bytes": data == (assets / row["gzip_path"]).read_bytes()}
        result["repacked"] = repacked
        result["gzip_note"] = "Same Python/zlib implementation reproduces compressed bytes; tar member bytes/metadata and decoded report bytes are the cross-version custody invariant."
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assets", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--repack-to", type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(args.assets, args.repack_to), indent=2))
