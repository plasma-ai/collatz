"""Read-only archive replay and input-custody verification using the standard library.

Run from any directory. No original helper is imported or executed. No source
document is parsed or displayed; Markdown/PDF/PNG bodies are treated as bytes.
This checks custody and deterministic packaging, not mathematical fidelity.
"""
from pathlib import Path, PurePosixPath
import gzip
import hashlib
import io
import json
import tarfile

HERE = Path(__file__).resolve().parent

def digest(data):
    return hashlib.sha256(data).hexdigest()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def check_identity(data, identity, label):
    require(len(data) == identity["bytes"], label + ": byte count")
    require(digest(data) == identity["sha256"], label + ": SHA-256")

def pack(members, content):
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode="w", format=tarfile.USTAR_FORMAT) as archive:
        for member in members:
            data = content[member["path"]]
            info = tarfile.TarInfo(member["path"])
            info.size = len(data)
            info.mode = int(member["mode"], 8)
            info.uid = info.gid = info.mtime = 0
            info.uname = info.gname = ""
            info.type = tarfile.REGTYPE
            archive.addfile(info, io.BytesIO(data))
    compressed = io.BytesIO()
    with gzip.GzipFile(fileobj=compressed, filename="", mode="wb",
                       compresslevel=9, mtime=0) as stream:
        stream.write(raw.getvalue())
    return raw.getvalue(), compressed.getvalue()

def main():
    metadata = json.loads((HERE / "RETENTION.json").read_bytes())
    contents = {}
    summaries = []
    for record in metadata["archives"]:
        packed_bytes = (HERE / record["path"]).read_bytes()
        check_identity(packed_bytes, record, record["path"])
        map_bytes = (HERE / record["member_map"]).read_bytes()
        check_identity(map_bytes, record["member_map_identity"], record["member_map"])
        mapping = json.loads(map_bytes)
        members = mapping["members"]
        names = [item["path"] for item in members]
        require(names == sorted(set(names)), "sorted unique member names")
        require(len(names) == record["member_count"], "member count")
        require(sum(item["bytes"] for item in members) == record["member_bytes"],
                "uncompressed member byte total")
        for name in names:
            path = PurePosixPath(name)
            require(not path.is_absolute() and ".." not in path.parts,
                    "relative inert archive path")
        raw = gzip.decompress(packed_bytes)
        require(len(raw) == record["tar_bytes"], "tar byte count")
        require(digest(raw) == record["tar_sha256"], "tar SHA-256")
        decoded = {}
        with tarfile.open(fileobj=io.BytesIO(raw), mode="r:") as archive:
            actual = archive.getmembers()
            require([item.name for item in actual] == names, "exact tar inventory")
            for info, member in zip(actual, members):
                require(info.isfile(), "regular member required")
                require(info.mode == int(member["mode"], 8), "member mode")
                require((info.uid, info.gid, info.mtime, info.uname, info.gname)
                        == (0, 0, 0, "", ""), "fixed tar metadata")
                data = archive.extractfile(info).read()
                check_identity(data, member, member["path"])
                decoded[member["path"]] = data
        rebuilt_tar, rebuilt_gzip = pack(members, decoded)
        require(rebuilt_tar == raw, "exact USTAR replay")
        require(rebuilt_gzip == packed_bytes,
                "exact gzip replay (see recorded Python/zlib environment)")
        contents[record["path"]] = decoded
        summaries.append({"archive": record["path"], "members": len(members),
                          "sha256": digest(packed_bytes), "exact_replay": True})

    def member_bytes(locator):
        return contents[locator["archive"]][locator["member"]]

    for key in ("original_ready", "original_input_manifest",
                "accepted_operating_manifest"):
        check_identity(member_bytes(metadata[key]), metadata[key], key)
    ready = json.loads(member_bytes(metadata["original_ready"]))
    original = contents[metadata["original_ready"]["archive"]]
    require(set(original) == {item["relative_path"] for item in ready["files"]}
            | {metadata["original_ready"]["member"]}, "original ready census")
    for item in ready["files"]:
        check_identity(original[item["relative_path"]], item, item["relative_path"])
    whole = {}
    for item in metadata["git_inputs"]:
        data = member_bytes(item["whole_copy"])
        check_identity(data, item, item["source_path"])
        oid = hashlib.sha1(b"blob " + str(len(data)).encode()
                           + b"\0" + data).hexdigest()
        require(oid == item["git_blob_sha1"], "Git blob identity")
        whole[item["source_path"]] = data
    for item in metadata["exact_slices"]:
        data = b"".join(whole[item["source_path"]].splitlines(keepends=True)
                        [item["first_line"] - 1:item["last_line"]])
        check_identity(data, item, "exact bounded excerpt")
        require(data == member_bytes(item), "retained excerpt exact bytes")
    operating = json.loads(member_bytes(metadata["accepted_operating_manifest"]))
    require(len(operating["files"]) == len(metadata["operating_inputs"]),
            "accepted operating inventory")
    for item in metadata["operating_inputs"]:
        source = next(row for row in operating["files"]
                      if row["path"] == item["operating_path"])
        data = member_bytes(item)
        check_identity(data, source, item["operating_path"])
        check_identity(data, item, item["operating_path"])
    for item in metadata["report_and_map_copies"]:
        data = (HERE / item["path"]).read_bytes()
        check_identity(data, item, item["path"])
        decoded = gzip.decompress(data)
        require(decoded == original[item["decoded_original_member"]],
                "original report/map decoded equality")
    print(json.dumps({"archive_replay": summaries,
                      "git_inputs": len(metadata["git_inputs"]),
                      "exact_slices": len(metadata["exact_slices"]),
                      "operating_inputs": len(metadata["operating_inputs"]),
                      "scope": "custody only; no mathematical or runtime verdict"},
                     indent=2))

if __name__ == "__main__":
    main()
