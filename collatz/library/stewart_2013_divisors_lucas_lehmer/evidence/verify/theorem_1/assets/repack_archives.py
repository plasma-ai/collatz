#!/usr/bin/env python3
"""Verify or recover retained bytes without interpreting or executing their contents.

Run from any directory with Python 3.11+ and its standard library. The default
operation reads the adjacent RETENTION.json and verifies all archive, input,
slice, operating-control and report-copy identities. Optional outputs require
a new directory. This is a custody routine, not a mathematical verifier.
"""
from __future__ import annotations

import argparse
import gzip
import hashlib
import io
import json
import os
from pathlib import Path, PurePosixPath
import re
import stat
import sys
import tarfile


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_name(value: object) -> str:
    require(isinstance(value, str), 'member path must be a string')
    name = str(value)
    p = PurePosixPath(name)
    require(bool(name) and not p.is_absolute() and '\\' not in name,
            f'unsafe relative member path: {name!r}')
    require(all(x not in ('', '.', '..') for x in name.split('/')),
            f'unsafe relative member path: {name!r}')
    require(str(p) == name, f'noncanonical member path: {name!r}')
    return name


def ordinary_ancestors(path: Path) -> None:
    for ancestor in reversed(path.absolute().parents):
        require(stat.S_ISDIR(ancestor.lstat().st_mode),
                f'nonordinary directory ancestor: {ancestor}')


def regular_bytes(path: Path) -> bytes:
    ordinary_ancestors(path)
    require(stat.S_ISREG(path.lstat().st_mode), f'not a regular file: {path}')
    return path.read_bytes()


def verify_identity(data: bytes, row: dict, label: str) -> None:
    require(type(row['bytes']) is int and row['bytes'] >= 0,
            f'invalid size: {label}')
    require(isinstance(row['sha256'], str) and
            re.fullmatch(r'[0-9a-f]{64}', row['sha256']) is not None,
            f'invalid SHA-256: {label}')
    require(len(data) == row['bytes'] and sha256(data) == row['sha256'],
            f'byte identity mismatch: {label}')


def read_bundle(assets: Path, spec: dict) -> dict[str, bytes]:
    name = safe_name(spec['file'])
    require('/' not in name, 'archive must be adjacent to metadata')
    packed = regular_bytes(assets / name)
    verify_identity(packed, spec, name)
    raw = gzip.decompress(packed)
    require(len(raw) == spec['uncompressed_tar_bytes'] and
            sha256(raw) == spec['uncompressed_tar_sha256'],
            f'tar identity mismatch: {name}')
    rows = spec['members']
    names = [safe_name(row['path']) for row in rows]
    require(names == sorted(set(names)), f'unsorted or duplicate manifest names: {name}')
    require(len(rows) == spec['member_count'] and
            sum(row['bytes'] for row in rows) == spec['member_bytes'],
            f'member census mismatch: {name}')
    out = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode='r:') as archive:
        members = archive.getmembers()
        require([member.name for member in members] == names,
                f'extra, missing, reordered or duplicate archive member: {name}')
        for member, row in zip(members, rows):
            require(member.isfile() and not member.pax_headers,
                    f'nonregular or extended member: {member.name}')
            require(member.mode == int(row['mode'], 8) and
                    member.uid == member.gid == member.mtime == 0 and
                    member.uname == member.gname == '',
                    f'header/mode mismatch: {member.name}')
            stream = archive.extractfile(member)
            require(stream is not None, f'missing stream: {member.name}')
            data = stream.read()
            verify_identity(data, row, member.name)
            out[member.name] = data
    directories = spec['directories']
    dnames = [row['path'] for row in directories]
    require(len(dnames) == len(set(dnames)) and '.' in dnames,
            f'duplicate or missing root directory record: {name}')
    for row in directories:
        if row['path'] != '.':
            safe_name(row['path'])
        require(row['mode'] in ('0755', '0555'), 'unexpected directory mode')
    expected_dirs = {'.'}
    for name in names:
        expected_dirs.update(str(p) for p in PurePosixPath(name).parents)
    require(set(dnames) == expected_dirs, 'directory census does not cover exact members')
    return out


def verify_maps(record: dict, bundles: dict[str, dict[str, bytes]]) -> None:
    original = bundles['original']
    require(len(original) == 32 and len(bundles['supplemental']) == 2,
            'expected exactly 32 original and 2 supplemental files')
    ready = json.loads(original[record['original_ready_member']])
    require(sha256(original[record['original_ready_member']]) ==
            record['original_ready_sha256'], 'ready marker identity')
    listed = ready['frozen_files']
    names = [row['path'] for row in listed]
    require(len(names) == len(set(names)) == ready['artifact_count'] == 31,
            'ready member census')
    require(set(names) == set(original) - {record['original_ready_member']},
            'ready membership differs from original archive')
    for row in listed:
        verify_identity(original[safe_name(row['path'])], row, row['path'])
    require(sum(row['bytes'] for row in listed) == ready['total_artifact_bytes'],
            'ready aggregate size')
    require(ready['subject_revision'] == record['reviewed_subject']['commit'] and
            ready['subject_tree'] == record['reviewed_subject']['tree'],
            'ready subject identity')

    input_bytes = original[record['original_input_manifest_member']]
    operating_bytes = original[record['original_operating_manifest_member']]
    require(sha256(input_bytes) == ready['input_manifest_sha256'] and
            sha256(operating_bytes) == ready['operating_manifest_observed_sha256'],
            'ready-to-input/observed-OPER binding mismatch')
    input_manifest = json.loads(input_bytes)
    operating = json.loads(operating_bytes)
    require(input_manifest['subject_revision'] == record['reviewed_subject']['commit']
            and input_manifest['subject_tree'] == record['reviewed_subject']['tree']
            and operating['subject_pin'] == record['reviewed_subject']['commit'],
            'input/OPER subject mismatch')
    whole = {}
    rows = record['git_inputs']
    require(len(rows) == len({row['path'] for row in rows}) == 11,
            'Git input census')
    supplied = {row['path']: row for row in input_manifest['files']}
    require(set(supplied) == {row['path'] for row in rows}, 'Git manifest path set')
    for row in rows:
        require(row['archive_group'] in bundles, 'unknown archive group')
        data = bundles[row['archive_group']][safe_name(row['member'])]
        verify_identity(data, row, row['path'])
        require(all(row[key] == supplied[row['path']][key] for key in
                    ('revision', 'mode', 'git_blob_sha1', 'bytes', 'sha256')),
                f'original Git manifest differs: {row["path"]}')
        require(row['revision'] == record['reviewed_subject']['commit'] and
                row['mode'] == '100644', 'unexpected Git revision or mode')
        blob = b'blob ' + str(len(data)).encode() + b'\0' + data
        require(hashlib.sha1(blob).hexdigest() == row['git_blob_sha1'],
                f'Git blob mismatch: {row["path"]}')
        whole[row['path']] = data
    wanted_slices = []
    for entry in input_manifest['files']:
        for row in entry.get('allowed_excerpts', []) + entry.get('note_and_context_subranges', []):
            wanted_slices.append((entry['path'], row['first_line'], row['last_line'],
                                  row['bytes'], row['sha256'],
                                  tuple(row['full_file_byte_interval_zero_based_half_open'])))
    actual_slices = [(row['source_path'], row['first_line'], row['last_line'],
                      row['bytes'], row['sha256'], tuple(row['byte_interval']))
                     for row in record['slices']]
    require(len(actual_slices) == len(set(actual_slices)) == len(wanted_slices) == 4
            and set(actual_slices) == set(wanted_slices),
            'four separately labeled slices must match the original input manifest')
    for row in record['slices']:
        data = whole[row['source_path']]
        lines = data.splitlines(keepends=True)
        first, last = row['first_line'], row['last_line']
        require(type(first) is int and type(last) is int and
                1 <= first <= last <= len(lines), 'invalid line interval')
        part = b''.join(lines[first - 1:last])
        begin = sum(len(line) for line in lines[:first - 1])
        require([begin, begin + len(part)] == row['byte_interval'],
                'slice offsets mismatch')
        verify_identity(part, row, row['original_member'])
        require(part == original[safe_name(row['original_member'])],
                'slice differs from original keeper')
        if row['source_path'] == 'collatz/library/_index.md':
            require(first == 971 and last == 1014 and lines[969] == b'***\n',
                    'holding policy boundary mismatch')
    rows = record['operating_inputs']
    expected = {row['path']: row for row in operating['files']}
    require(len(rows) == len(expected) == 10 and
            {row['path'] for row in rows} == set(expected), 'OPER census')
    for row in rows:
        require(row['archive_group'] == 'original', 'OPER must already be original')
        data = original[safe_name(row['member'])]
        verify_identity(data, row, row['path'])
        verify_identity(data, expected[row['path']], row['path'])


def packed_bytes(spec: dict, members: dict[str, bytes]) -> bytes:
    raw = io.BytesIO()
    with tarfile.open(fileobj=raw, mode='w', format=tarfile.USTAR_FORMAT) as archive:
        for row in spec['members']:
            data = members[row['path']]
            member = tarfile.TarInfo(row['path'])
            member.size = len(data)
            member.mode = int(row['mode'], 8)
            member.uid = member.gid = member.mtime = 0
            member.uname = member.gname = ''
            archive.addfile(member, io.BytesIO(data))
    require(sha256(raw.getvalue()) == spec['uncompressed_tar_sha256'],
            'repacked tar differs')
    result = io.BytesIO()
    with gzip.GzipFile(filename='', fileobj=result, mode='wb', compresslevel=9, mtime=0) as stream:
        stream.write(raw.getvalue())
    data = result.getvalue()
    verify_identity(data, spec, spec['file'])
    return data


def new_directory(path: Path) -> None:
    ordinary_ancestors(path)
    require(not os.path.lexists(path), f'output already exists: {path}')
    path.mkdir(mode=0o755)


def recover(root: Path, record: dict, bundles: dict[str, dict[str, bytes]]) -> None:
    new_directory(root)
    for group, members in bundles.items():
        target = root / group
        target.mkdir(mode=0o755)
        spec = record['archives'][group]
        for row in sorted(spec['directories'], key=lambda row: (row['path'].count('/'), row['path'])):
            if row['path'] != '.':
                (target / row['path']).mkdir(mode=0o755, parents=True, exist_ok=True)
        for row in spec['members']:
            path = target / row['path']
            with path.open('xb') as stream:
                stream.write(members[row['path']])
            path.chmod(int(row['mode'], 8))
        for row in sorted(spec['directories'], key=lambda row: row['path'].count('/'), reverse=True):
            (target if row['path'] == '.' else target / row['path']).chmod(int(row['mode'], 8))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--extract-new', type=Path)
    group.add_argument('--repack-new', type=Path)
    args = parser.parse_args()
    assets = Path(__file__).absolute().parent
    record = json.loads(regular_bytes(assets / 'RETENTION.json'))
    require(record['format_version'] == 1, 'unknown retention schema')
    require(set(record['archives']) == {'original', 'supplemental'}, 'archive group set')
    bundles = {name: read_bundle(assets, spec) for name, spec in record['archives'].items()}
    verify_maps(record, bundles)
    for row in record['report_copies']:
        name = safe_name(row['file'])
        require('/' not in name, 'report copy must be adjacent')
        data = regular_bytes(assets / name)
        verify_identity(data, row, name)
        unpacked = gzip.decompress(data)
        require(len(unpacked) == row['uncompressed_bytes'] and
                sha256(unpacked) == row['uncompressed_sha256'] and
                unpacked == bundles['original'][row['original_member']],
                f'report copy differs: {name}')
    if args.repack_new is not None:
        proposed = {spec['file']: packed_bytes(spec, bundles[name])
                    for name, spec in record['archives'].items()}
        new_directory(args.repack_new)
        for name, data in proposed.items():
            with (args.repack_new / name).open('xb') as stream:
                stream.write(data)
    if args.extract_new is not None:
        recover(args.extract_new, record, bundles)
    print('Custody matches: 32 original files, 2 supplements, 11 Git inputs, 10 operating inputs, 4 slices.')
    print('No primary interpretation, source helper execution, mathematical or operational certification.')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, tarfile.TarError) as error:
        print(f'Custody check failed: {error}', file=sys.stderr)
        raise SystemExit(1)
