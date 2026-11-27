"""Test Lean workflow scripts with real scratch projects and an external Lake stub."""

from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
from typing import Optional

import pytest

__all__ = [
    'test_in_place_gate_requires_compiled_dependencies',
    'test_gate_rejects_invalid_arguments_before_lake',
    'test_clean_gate_validates_the_selected_archive',
    'test_clean_gate_rejects_a_fetch_without_compiled_dependencies',
    'test_gate_rejects_failed_digest_with_empty_stamp',
    'test_gate_rejects_a_build_that_uses_sorry',
    'test_gate_refuses_any_lakefile_but_the_admitted_text',
    'test_gate_stops_at_a_refusing_source_pass',
    'test_gate_admits_the_lakefile_with_another_commit_and_comments',
    'test_gate_refuses_a_second_lakefile_and_tracked_build_files',
    'test_gate_admits_only_its_names_at_the_top_of_lean',
    'test_gate_refuses_a_symbolic_link_in_the_project',
    'test_gate_refuses_a_tracked_name_that_a_disk_could_fold',
    'test_clean_gate_refuses_a_copy_that_is_not_the_committed_text',
    'test_clean_gate_refuses_a_tracked_entry_that_is_no_regular_file',
    'test_clean_gate_refuses_a_copy_that_holds_more_than_the_revision',
    'test_gate_refuses_a_file_that_git_wrote_with_other_bytes',
    'test_gate_names_the_tree_it_judged_or_counts_what_is_not_tracked',
    'test_gate_refuses_an_index_with_unmerged_entries',
    'test_gate_admits_the_pin_files_before_any_lake_call',
    'test_gate_refuses_a_tracked_link_that_the_disk_holds_as_a_file',
    'test_partial_replay_takes_the_modules_whose_source_differs',
    'test_partial_replay_falls_back_to_the_full_replay',
    'test_gate_holds_a_callers_toolchain_variable_to_the_admitted_name',
    'test_gate_refuses_a_repository_of_its_own_under_lean',
    'test_gate_refuses_a_tree_that_lacks_a_file_the_index_lists',
    'test_gate_requires_each_audit_pass_to_end_with_its_verdict',
    'test_gate_rejects_a_failed_kernel_replay',
    'test_selftest_preserves_existing_probe_paths',
    'test_cold_selftest_creates_no_probe_or_stamp',
    'test_selftest_rejects_missing_expect',
    'test_selftest_admit_fixture_needs_pass_and_report',
    'test_selftest_runs_check_fixtures_under_check',
    'test_selftest_admit_fixture_must_pass_the_kernel_replay',
    'test_selftest_replay_fixture_needs_audit_pass_and_kernel_refusal',
    'test_selftest_source_fixture_is_refused_and_never_built',
    'test_selftest_plants_a_stray_module_for_a_source_fixture',
    'test_selftest_never_replaces_a_built_file_with_a_stray_module',
    'test_selftest_refuses_a_linked_source_in_the_scratch_project',
    'test_selftest_plants_a_shadow_of_the_probe_and_removes_it',
    'test_selftest_plants_a_stray_module_and_removes_it',
    'test_selftest_failures_print_output_and_keep_the_stamp',
    'test_selftest_requires_every_expected_fragment',
    'test_selftest_places_compiler_records_by_structure',
    'test_selftest_rejects_a_print_fixture_without_records',
    'test_digest_is_independent_of_locale',
    'test_digest_tracks_only_refusal_inputs',
    'test_lake_calls_receive_the_thread_cap',
    'test_invalid_thread_caps_fail_before_lake',
]

#: the axiom name a native_decide proof of `Collatz.L9995.claim` mints
_MINTED = 'Collatz.L9995.claim._native.native_decide.ax_1'

#: the launcher's refusal of a lakefile other than the one text it admits
_CONFIGURED = 'lakefile.toml is not the configuration the gate admits'

#: the repository's Lean project, whose pin files the launcher admits
_PROJECT = pathlib.Path(__file__).resolve().parents[1] / 'lean'

#: the repository's lakefile, the one text the launcher admits
_LAKEFILE = (_PROJECT / 'lakefile.toml').read_text(encoding='utf-8')

#: the repository's toolchain file, the one the launcher admits byte for byte
_TOOLCHAIN = (_PROJECT / 'lean-toolchain').read_text(encoding='utf-8')

#: the repository's manifest, the one whose digest the launcher admits
_MANIFEST = (_PROJECT / 'lake-manifest.json').read_text(encoding='utf-8')

#: the launcher's refusal of a tracked name with a byte outside the plain set
_NAMED = 'has a byte outside A-Z a-z 0-9 . _ / - in its name.'

#: the launcher's refusal of a file Git converted and calls unmodified
_UNMODIFIED = 'is not the text git tracks, though git reports it unmodified.'

#: the launcher's refusal of a file that is neither its blob nor an edit
_CONVERTED = (
    'is neither the text git tracks nor what git would store for it;'
    ' an attribute or a setting converts it.'
)

#: the launcher's refusal of a toolchain file other than the admitted bytes
_TOOLCHAIN_REFUSED = (
    f'lean/lean-toolchain is not the toolchain the gate admits ({_TOOLCHAIN.strip()}).'
)

#: the launcher's refusal of a manifest other than the admitted one
_MANIFEST_REFUSED = (
    'lean/lake-manifest.json is not the manifest the gate admits;'
    ' a pin moves only with a change to the launcher.'
)

#: the launcher's kernel replay of every built corpus and audit module
_REPLAY = 'env /toolchain/bin/leanchecker Collatz Audit'

#: the self-test's kernel replay of its probe module
_PROBE_REPLAY = 'env /toolchain/bin/leanchecker Collatz.AuditSelfTestProbe'

#: the build of the audit alone, before any corpus file is compiled
_AUDIT_BUILD = 'build audit'

#: the audit's source pass over the corpus
_SOURCES = 'exe audit --sources'

#: the source pass on the self-test's scratch project, as `_commands` names it
_SCRATCH = 'scratch source pass'

#: the launcher's Lake calls on a passing tree
_GATE = [_AUDIT_BUILD, _SOURCES, 'build', 'exe audit --check', _REPLAY]

#: the self-test's closing Lake calls: the links and pins controls, then the clean corpus
_CONTROL = [_SCRATCH, _SCRATCH, _SOURCES, 'build', 'exe audit --check']

#: a probe module's built file, relative to the Lean project
_BUILT_PROBE = '.lake/build/lib/lean/Collatz/AuditSelfTestProbe.olean'


# ------ fixtures


@pytest.fixture
def shell_environment(tmp_path: pathlib.Path) -> dict[str, str]:
    """Confine fake Lake calls, Git configuration, and shell temp files to pytest."""
    toolchain = tmp_path / 'bin' / 'lean'
    _write(toolchain, '#!/bin/sh\necho /toolchain\n')
    toolchain.chmod(0o755)
    binary = tmp_path / 'bin' / 'lake'
    _write(
        binary,
        '#!/bin/sh\n'
        'set -eu\n'
        'printf "%s|%s|%s|%s\\n" "$*" "$PWD" '
        '"$(cat Collatz/Basic.lean)" "${LEAN_NUM_THREADS:-unset}" '
        '>> "$LEAN_TEST_CALLS"\n'
        'case "$*" in\n'
        '  "exe cache get")\n'
        '    if [ "$LEAN_TEST_FETCH" = warm ]; then\n'
        '      mkdir -p .lake/packages/mathlib/.lake/build/lib/lean\n'
        '      printf "compiled fixture\\n" > '
        '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean\n'
        '    fi ;;\n'
        '  "build audit") ;;\n'
        '  "exe audit --sources")\n'
        '    if [ "$LEAN_TEST_SOURCES" = corpus ]; then\n'
        '      echo "FAIL corpus source refusal"; exit 1\n'
        '    fi\n'
        '    if [ "$LEAN_TEST_VERDICT" = short-sources ]; then\n'
        '      echo "read 2 of 3 sources in 1 import environments, 9 commands: '
        'SOURCES PASS"\n'
        '    elif [ "$LEAN_TEST_VERDICT" != no-sources ]; then\n'
        '      echo "read 3 of 3 sources in 1 import environments, 9 commands: '
        'SOURCES PASS"\n'
        '    fi ;;\n'
        '  "env bash -c "*)\n'
        '    if [ -f "$6/Collatz/AuditSelfTestProbe.lean" ]; then\n'
        '      if [ "$LEAN_TEST_SOURCES" = mismatch ]; then\n'
        '        echo "FAIL another source refusal"; exit 1\n'
        '      elif [ "$LEAN_TEST_SOURCES" != pass ]; then\n'
        '        echo "FAIL fixture source refusal"; exit 1\n'
        '      fi\n'
        '    elif [ -L "$6/Collatz/Linked.lean" ]; then\n'
        '      if [ "$LEAN_TEST_LINKS" != pass ]; then\n'
        '        echo "FAIL Collatz/Linked.lean: a symbolic link; the gate reads '
        'sources as files and refuses links"; exit 1\n'
        '      fi\n'
        '    elif [ "$LEAN_TEST_PINS" != pass ]; then\n'
        '      echo "FAIL lean-toolchain pins leanprover/lean4:v0.0.0"\n'
        '      echo "FAIL package mathlib: the manifest pins '
        '0000000000000000000000000000000000000000"\n'
        '      exit 1\n'
        '    fi ;;\n'
        '  build)\n'
        '    if [ -f Collatz/AuditSelfTestProbe.lean ]; then\n'
        '      mkdir -p .lake/build/lib/lean/Collatz\n'
        '      printf "built probe\\n" > '
        '.lake/build/lib/lean/Collatz/AuditSelfTestProbe.olean\n'
        '    fi\n'
        '    if [ "$LEAN_TEST_BUILD" = edit ]; then\n'
        '      printf "%s\\n" "-- edited during the run" >> Audit/alpha.lean\n'
        '    elif [ "$LEAN_TEST_BUILD" = sorry ]; then\n'
        "      echo 'warning: Collatz/Basic.lean:1:8: declaration uses `sorry`'\n"
        '    elif [ "$LEAN_TEST_BUILD" = probe-error ] &&\n'
        '        [ -f Collatz/AuditSelfTestProbe.lean ]; then\n'
        '      echo "fixture build error"; exit 1\n'
        '    fi ;;\n'
        '  "exe audit"|"exe audit --check"|"exe audit --print")\n'
        '    if [ -f .lake/packages/mathlib/.lake/build/lib/lean/'
        'Collatz/AuditSelfTestProbe.olean ]; then\n'
        '      echo "FAIL shadow seen"; exit 1\n'
        '    fi\n'
        '    if [ -f Collatz/AuditSelfTestProbe.lean ]; then\n'
        '      if grep -q "^-- MODE: admit$" Collatz/AuditSelfTestProbe.lean; then\n'
        '        if [ "$LEAN_TEST_ADMIT" != silent ]; then\n'
        '          echo "NOTE fixture admitted"\n'
        '        fi\n'
        '        if [ "$LEAN_TEST_ADMIT" = refuse ]; then exit 1; fi\n'
        '      elif grep -q "^-- MODE: print$" Collatz/AuditSelfTestProbe.lean; then\n'
        '        echo "NOTE fixture admitted"\n'
        '        if [ -f "$LEAN_TEST_MANIFEST" ]; then cat "$LEAN_TEST_MANIFEST"; fi\n'
        '        echo "AUDIT PASS"\n'
        '      elif grep -q "^-- MODE: check$" Collatz/AuditSelfTestProbe.lean; then\n'
        '        if [ "$*" = "exe audit --check" ]; then\n'
        '          echo "FAIL fixture stale"; exit 1\n'
        '        fi\n'
        '      elif grep -q "^-- MODE: replay$" Collatz/AuditSelfTestProbe.lean; then\n'
        '        if [ "$LEAN_TEST_REPLAY" = audit ]; then\n'
        '          echo "FAIL fixture audit refusal"; exit 1\n'
        '        fi\n'
        '      elif [ "$LEAN_TEST_REFUSAL" = pass ]; then\n'
        '        echo "fixture audit passed"\n'
        '      elif [ "$LEAN_TEST_REFUSAL" = mismatch ]; then\n'
        '        echo "FAIL another refusal"; exit 1\n'
        '      else\n'
        '        echo "FAIL fixture refusal"; exit 1\n'
        '      fi\n'
        '    elif [ "$LEAN_TEST_CONTROL" = fail ] && [ "$*" = "exe audit --check" ]; then\n'
        '      echo "FAIL control audit error"; exit 1\n'
        '    fi\n'
        '    if [ "$*" = "exe audit --check" ] && '
        '[ "$LEAN_TEST_VERDICT" != no-audit ]; then\n'
        '      echo "audited 4 constants in 1 modules, 0 claims, 0 compiler axioms: '
        'AUDIT PASS"\n'
        '    fi ;;\n'
        '  "env /toolchain/bin/leanchecker Collatz.AuditSelfTestProbe")\n'
        '    if grep -q "^-- MODE: admit$" Collatz/AuditSelfTestProbe.lean; then\n'
        '      if [ "$LEAN_TEST_REPLAY" = admit ]; then\n'
        '        echo "admitted replay error"; exit 1\n'
        '      fi\n'
        '    elif [ "$LEAN_TEST_REPLAY" = mismatch ]; then\n'
        '      echo "another replay error"; exit 1\n'
        '    elif [ "$LEAN_TEST_REPLAY" != pass ]; then\n'
        '      echo "fixture replay refusal"; exit 1\n'
        '    fi ;;\n'
        '  "env lean -R "*)\n'
        '    while [ "$#" -gt 1 ]; do\n'
        '      if [ "$1" = "-o" ]; then\n'
        '        mkdir -p "$(dirname "$2")"; printf "built stray\\n" > "$2"\n'
        '      fi\n'
        '      shift\n'
        '    done ;;\n'
        '  "env /toolchain/bin/leanchecker Collatz Audit")\n'
        '    if [ "$LEAN_TEST_REPLAY" = corpus ]; then\n'
        '      echo "corpus replay error"; exit 1\n'
        '    fi ;;\n'
        '  "env /toolchain/bin/leanchecker "*) ;;\n'
        '  *) echo "unexpected lake command: $*" >&2; exit 2 ;;\n'
        'esac\n',
    )
    binary.chmod(0o755)
    temporary = tmp_path / 'runtime'
    temporary.mkdir()
    return {
        'PATH': f'{binary.parent}{os.pathsep}{os.defpath}',
        'LC_ALL': 'C',
        'TMPDIR': str(temporary),
        'GIT_CONFIG_GLOBAL': os.devnull,
        'GIT_CONFIG_SYSTEM': os.devnull,
        'GIT_TERMINAL_PROMPT': '0',
        'LEAN_TEST_CALLS': str(tmp_path / 'lake-calls.log'),
        'LEAN_TEST_FETCH': 'warm',
        'LEAN_TEST_BUILD': 'clean',
        'LEAN_TEST_ADMIT': 'report',
        'LEAN_TEST_REFUSAL': 'report',
        'LEAN_TEST_CONTROL': 'pass',
        'LEAN_TEST_REPLAY': 'refuse',
        'LEAN_TEST_SOURCES': 'fixture',
        'LEAN_TEST_PINS': 'refuse',
        'LEAN_TEST_LINKS': 'refuse',
        'LEAN_TEST_VERDICT': 'printed',
        'LEAN_TEST_MANIFEST': str(tmp_path / 'printed-manifest.json'),
    }


@pytest.fixture
def lean_project(
    tmp_path: pathlib.Path,
    shell_environment: dict[str, str],
) -> pathlib.Path:
    """Copy the working scripts and create a stamp only for this synthetic project."""
    lean = tmp_path / 'repository' / 'lean'
    source = pathlib.Path(__file__).resolve().parents[1] / 'lean' / 'scripts'
    shutil.copytree(
        source,
        lean / 'scripts',
        ignore=shutil.ignore_patterns('selftest.stamp', 'selftest'),
    )
    for relative, content in {
        '.gitignore': '.lake/\n',
        'lean-toolchain': _TOOLCHAIN,
        'lakefile.toml': _LAKEFILE,
        'lake-manifest.json': _MANIFEST,
        'Audit/Zeta.lean': '-- upper-case audit source\n',
        'Audit/alpha.lean': '-- lower-case audit source\n',
        'Collatz/Basic.lean': '-- first revision\n',
        'scripts/selftest/refusal.lean': '-- EXPECT: fixture refusal\n',
    }.items():
        _write(lean / relative, content)
    _stamp(lean, shell_environment)
    return lean


# ------ gate lifecycle


@pytest.mark.parametrize(
    argnames='cache',
    argvalues=['missing', 'lib/Mathlib.olean', 'lib/lean/Mathlib.olean'],
)
def test_in_place_gate_requires_compiled_dependencies(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    cache: str,
) -> None:
    """Build, audit and replay warm projects, but refuse a source-only Mathlib checkout."""
    _write(lean_project / '.lake/packages/mathlib/Mathlib.lean', '-- source only\n')
    if cache != 'missing':
        _write(lean_project / '.lake/packages/mathlib/.lake/build' / cache, 'object\n')
    result = _run(lean_project, shell_environment)
    calls = _calls(shell_environment)
    if cache == 'missing':
        assert result.returncode != 0
        assert 'binary cache is missing' in result.stdout + result.stderr
        assert calls == []
    else:
        assert result.returncode == 0, result.stdout + result.stderr
        assert calls == [
            f'{command}|{lean_project.resolve()}|-- first revision|4'
            for command in _GATE
        ]


@pytest.mark.parametrize(
    argnames='arguments',
    argvalues=[
        ['--unknown'],
        ['HEAD'],
        ['--clean', '--help'],
        ['--clean', 'HEAD', 'extra'],
        ['--clean', 'missing-revision'],
        ['--clean', 'HEAD^{tree}'],
        ['--partial'],
        ['--partial', '1' * 40],
        ['--partial', 'HEAD', 'HEAD'],
    ],
    ids=[
        'unknown-option',
        'bare-revision',
        'option-revision',
        'extra',
        'missing',
        'tree',
        'partial-alone',
        'partial-one-tree',
        'partial-not-tree-ids',
    ],
)
def test_gate_rejects_invalid_arguments_before_lake(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    arguments: list[str],
) -> None:
    """Invalid syntax and non-commit revisions must fail before any Lake command."""
    _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
    _git(lean_project.parent, shell_environment, 'add', 'lean')
    _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('revision', ['default', 'HEAD^'])
def test_clean_gate_validates_the_selected_archive(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    revision: str,
) -> None:
    """Run the selected commit's launcher, harness, digest, and stamp on its sources."""
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'First fixture revision')
    _write(lean_project / 'Collatz/Basic.lean', '-- second revision\n')
    _write(lean_project / 'Audit/alpha.lean', '-- changed audit source\n')
    _stamp(lean_project, shell_environment)
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Second fixture revision')

    # A working-tree launcher, harness, or digest would fail, and its stamp
    # cannot validate either archive.
    _write(lean_project / 'Collatz/Basic.lean', '-- uncommitted source\n')
    _write(lean_project / 'scripts/selftest.stamp', 'uncommitted stamp\n')
    for script in ('gate.sh', 'audit_selftest.sh', 'selftest_digest.sh'):
        path = lean_project / 'scripts' / script
        _write(path, path.read_text(encoding='utf-8') + '\nexit 97\n')
    arguments = ['--clean'] if revision == 'default' else ['--clean', revision]
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode == 0, result.stdout + result.stderr
    calls = [line.split('|') for line in _calls(shell_environment)]
    expected = '-- second revision' if revision == 'default' else '-- first revision'
    assert _commands(shell_environment) == [
        'exe cache get',
        *_GATE,
        _AUDIT_BUILD,
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert {source for _, _, source, _ in calls} == {expected}
    assert {cap for _, _, _, cap in calls} == {'4'}
    directories = {pathlib.Path(cwd).resolve() for _, cwd, _, _ in calls}
    assert len(directories) == 1
    archive = directories.pop()
    assert archive != lean_project.resolve()
    assert not archive.exists()
    assert (lean_project / 'Collatz/Basic.lean').read_text(encoding='utf-8') == (
        '-- uncommitted source\n'
    )
    assert (lean_project / 'scripts/selftest.stamp').read_text(encoding='utf-8') == (
        'uncommitted stamp\n'
    )


def test_clean_gate_rejects_a_fetch_without_compiled_dependencies(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """A successful cache command alone must not authorize a Mathlib source build."""
    _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
    _git(lean_project.parent, shell_environment, 'add', 'lean')
    _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_TEST_FETCH'] = 'empty'
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0
    assert 'binary cache is missing' in result.stdout + result.stderr
    calls = [line.split('|') for line in _calls(shell_environment)]
    assert [(command, cap) for command, _, _, cap in calls] == [('exe cache get', '4')]
    assert not pathlib.Path(calls[0][1]).exists()


def test_gate_rejects_failed_digest_with_empty_stamp(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """A silent digest failure must not match an empty stamp and pass validation."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    _write(stamp, '')
    _write(lean_project / 'scripts/selftest_digest.sh', '#!/bin/sh\nexit 1\n')
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert stamp.read_bytes() == b''


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
def test_gate_rejects_a_build_that_uses_sorry(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    mode: str,
) -> None:
    """Fail on a sorry warning, the only trace an example's sorry leaves, before auditing."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    if mode == 'clean':
        _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
        _git(lean_project.parent, shell_environment, 'add', 'lean')
        _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_TEST_BUILD'] = 'sorry'
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'declaration uses `sorry`' in result.stderr
    assert 'Lean gate passed' not in result.stdout
    commands = _commands(shell_environment)
    assert commands[-1] == 'build'
    assert 'exe audit --check' not in commands


@pytest.mark.parametrize(
    argnames='lakefile',
    argvalues=[
        _LAKEFILE.replace(
            'autoImplicit = false', 'autoImplicit = false\nwarn.sorry = false'
        ),
        _LAKEFILE + '\n[leanOptions.warn]\nsorry = false\n',
        _LAKEFILE.replace(
            'autoImplicit = false', 'autoImplicit = false\ndebug."skipKernelTC" = true'
        ),
        _LAKEFILE.replace(
            'name = "Collatz"\n', 'name = "Collatz"\nbuildDir = "out"\n', 1
        ),
        _LAKEFILE + '\n[[lean_lib]]\nname = "Stray"\n',
        _LAKEFILE.replace(
            'supportInterpreter = true', 'supportInterpreter = true  # why'
        ),
    ],
    ids=[
        'option',
        'nested-table',
        'quoted-key',
        'build-folder',
        'library',
        'inline-comment',
    ],
)
def test_gate_refuses_any_lakefile_but_the_admitted_text(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    lakefile: str,
) -> None:
    """Refuse a lakefile that sets an option, a build folder or a library, before Lake runs."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(lean_project / 'lakefile.toml', lakefile)
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert _CONFIGURED in result.stderr
    assert _commands(shell_environment) == []


def test_gate_stops_at_a_refusing_source_pass(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Build the audit alone, and compile no corpus file once its source pass refuses."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_SOURCES'] = 'corpus'
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'FAIL corpus source refusal' in result.stdout
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == [_AUDIT_BUILD, _SOURCES]


def test_gate_admits_the_lakefile_with_another_commit_and_comments(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Admit the lakefile's one text whatever commit it pins and however it is commented."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    moved = re.sub('rev = "[0-9a-f]{40}"', f'rev = "{"0" * 40}"', _LAKEFILE)
    assert moved != _LAKEFILE
    _write(lean_project / 'lakefile.toml', '# another comment\n\n' + moved)
    _stamp(lean_project, shell_environment)
    result = _run(lean_project, shell_environment)
    assert result.returncode == 0, result.stdout + result.stderr
    commands = _commands(shell_environment)
    assert commands == _GATE


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    'planted',
    [
        'lakefile.lean',
        '.lake/build/lib/lean/Stray.olean',
        '.LAKE/packages/mathlib/.lake/build/lib/lean/Stray.olean',
    ],
    ids=['lakefile', 'tracked', 'tracked-other-case'],
)
def test_gate_refuses_a_second_lakefile_and_tracked_build_files(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    planted: str,
    mode: str,
) -> None:
    """Refuse a lakefile the stamp does not bind, and a built file that is tracked.

    Lake prefers ``lakefile.lean`` when both lakefiles exist. A tracked file
    under ``.lake`` would stand in for a built module that neither the audit
    nor the kernel replay checks, in a checkout and in a clean archive alike;
    on a disk that ignores case, a tracked ``.LAKE`` is written into ``.lake``.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _write(lean_project / planted, 'planted\n')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'add', '-f', f'lean/{planted}')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    if planted == 'lakefile.lean':
        assert 'lakefile.lean is refused' in result.stderr
    else:
        assert 'under lean/.lake' in result.stderr
        assert 'built files are never committed' in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    'planted',
    [
        'notes.txt',
        '.la\N{KELVIN SIGN}e/packages/mathlib/.lake/build/lib/lean/Collatz/Basic.olean',
    ],
    ids=['other-name', 'kelvin-sign'],
)
def test_gate_admits_only_its_names_at_the_top_of_lean(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    planted: str,
    mode: str,
) -> None:
    """Refuse a tracked name at the top of ``lean/`` that is not one of the nine.

    The names are compared byte for byte, so a folder that a disk folds into
    ``.lake``, here one spelled with the Kelvin sign, is refused whatever it
    would resolve to. Its path goes to the index on standard input, where Git
    leaves its bytes alone.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    blob = subprocess.run(
        ['git', 'hash-object', '-w', '--stdin'],
        cwd=root,
        env=shell_environment,
        input='planted\n',
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    subprocess.run(
        ['git', 'update-index', '--index-info'],
        cwd=root,
        env=shell_environment,
        input=f'100644 {blob}\tlean/{planted}\n',
        capture_output=True,
        text=True,
        check=True,
    )
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    name = planted.split('/')[0]
    assert f'lean/{name} is not one of the names the gate admits' in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    'link', ['Collatz/Linked.lean', 'Collatz/Sub', 'scripts/linked.sh', 'Manifest.json']
)
def test_gate_refuses_a_symbolic_link_in_the_project(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    link: str,
    mode: str,
) -> None:
    """Refuse a link to a file or a folder anywhere in ``lean/`` outside its build folder."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    outside = lean_project.parent / 'outside'
    _write(outside / 'Inner.lean', '-- behind a link\n')
    target = outside if link == 'Collatz/Sub' else outside / 'Inner.lean'
    (lean_project / link).symlink_to(target)
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert f'lean/ holds a symbolic link ({link})' in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    argnames=('planted', 'message'),
    argvalues=[
        (
            'Collatz/L 1.lean',
            'lean/Collatz/L 1.lean has a byte outside A-Z a-z 0-9 . _ / - in its name.',
        ),
        ('Collatz/L\n1.lean', _NAMED),
        ('Collatz/L\N{KELVIN SIGN}.lean', _NAMED),
        (
            'Collatz/basic.lean',
            'lean/Collatz/Basic.lean and lean/Collatz/basic.lean differ only in case.',
        ),
    ],
    ids=['space', 'line-break', 'kelvin-sign', 'case-pair'],
)
def test_gate_refuses_a_tracked_name_that_a_disk_could_fold(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    planted: str,
    message: str,
    mode: str,
) -> None:
    """Refuse a tracked path with a byte outside the plain set, or two that differ only in case.

    A disk that ignores case keeps one file where two such names are tracked,
    so the text at a module's path need not be the text compiled. The path
    goes to the index on standard input, and the disk need hold neither.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    blob = _blob(root, shell_environment, '-- planted\n')
    _index_info(root, shell_environment, f'100644 {blob}\tlean/{planted}')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert message in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('attributes', 'rule'),
    argvalues=[
        ('lean/Collatz/.gitattributes', 'Basic.lean export-subst\n'),
        ('.gitattributes', 'lean/Collatz/Basic.lean export-subst\n'),
        ('lean/Collatz/.gitattributes', 'Basic.lean export-ignore\n'),
    ],
    ids=['export-subst', 'export-subst-from-the-root', 'export-ignore'],
)
def test_clean_gate_refuses_a_copy_that_is_not_the_committed_text(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    attributes: str,
    rule: str,
) -> None:
    """Refuse a clean copy in which an attribute rewrote a file or left one out.

    ``git archive`` obeys ``export-subst`` and ``export-ignore``, so the copy it
    writes is compared with the revision's own blobs before the cache is fetched.
    """
    root = lean_project.parent
    _write(lean_project / 'Collatz/Basic.lean', '-- $Format:%H$\n')
    _write(root / attributes, rule)
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', '--all')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'lean/Collatz/Basic.lean in the clean copy is not the committed text.'
        in result.stderr
    )
    assert 'Lean clean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('planted', 'content', 'message'),
    argvalues=[
        (
            'Collatz/Extra.lean',
            '-- not in the revision\n',
            'the clean copy of lean/ holds {unpacked} files where the revision tracks'
            ' {tracked}.',
        ),
        (
            '.git',
            'gitdir: /nonexistent\n',
            'lean/ holds a .git entry (.git); nothing under lean/ is a repository of'
            ' its own.',
        ),
    ],
    ids=['one-file-more', 'a-repository-entry'],
)
def test_clean_gate_refuses_a_copy_that_holds_more_than_the_revision(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    tmp_path: pathlib.Path,
    planted: str,
    content: str,
    message: str,
) -> None:
    """Refuse a clean copy that holds a file the revision does not track.

    No revision can carry either case: Git's archive holds only what the
    revision tracks, and Git tracks no ``.git`` entry. So a stand-in for tar
    unpacks the archive and then writes the file, as a tar that added
    something of its own would.
    """
    stand_in = tmp_path / 'bin' / 'tar'
    _write(
        stand_in,
        '#!/bin/sh\n'
        f'{shutil.which("tar")} "$@" || exit 1\n'
        '# the folder the archive is unpacked into is the last argument\n'
        'for last; do :; done\n'
        'printf "%s" "$LEAN_TEST_PLANT_CONTENT" > "$last/$LEAN_TEST_PLANT"\n',
    )
    stand_in.chmod(0o755)
    shell_environment['LEAN_TEST_PLANT'] = planted
    shell_environment['LEAN_TEST_PLANT_CONTENT'] = content
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    tracked = len(_git_output(root, shell_environment, 'ls-files', 'lean').splitlines())
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0, result.stdout + result.stderr
    assert message.format(unpacked=tracked + 1, tracked=tracked) in result.stderr
    assert 'Lean clean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


def test_clean_gate_refuses_a_tracked_entry_that_is_no_regular_file(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse a revision that tracks a repository link under ``lean/``."""
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _index_info(root, shell_environment, f'160000 {"1" * 40}\tlean/Collatz/linked')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'lean/Collatz/linked is tracked as something other than a regular file.'
        in result.stderr
    )
    assert _commands(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('rule', 'stored', 'message'),
    argvalues=[
        ('Basic.lean ident\n', '-- $Id$\n', _UNMODIFIED),
        ('Basic.lean ident\n', '-- $Id: x $\n', _CONVERTED),
        ('Basic.lean text eol=crlf\n', '-- one line\n', _UNMODIFIED),
    ],
    ids=['keyword', 'expanded-keyword', 'line-ends'],
)
def test_gate_refuses_a_file_that_git_wrote_with_other_bytes(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    rule: str,
    stored: str,
    message: str,
) -> None:
    """Refuse a checked-out file whose bytes are neither its blob nor an edit.

    An attribute has Git write the file with other bytes than its blob holds.
    With a plain keyword or a conversion of line ends Git calls the file
    unmodified; with the keyword already expanded in the blob Git calls it
    modified, though nobody edited it, and it is not what Git would store.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    source = lean_project / 'Collatz/Basic.lean'
    _write(lean_project / 'Collatz/.gitattributes', rule)
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    blob = _blob(root, shell_environment, stored)
    _index_info(root, shell_environment, f'100644 {blob}\tlean/Collatz/Basic.lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    source.unlink()
    _git(root, shell_environment, 'checkout', '--', 'lean/Collatz/Basic.lean')
    assert source.read_bytes() != stored.encode()
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert f'lean/Collatz/Basic.lean {message}' in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('change', 'counts'),
    argvalues=[
        ('none', None),
        ('staged', None),
        ('edit', '1 tracked files edited, 0 untracked'),
        ('removal', '1 tracked files edited, 0 untracked'),
        ('untracked', '0 tracked files edited, 1 untracked'),
        ('ignored', '0 tracked files edited, 1 untracked'),
    ],
)
def test_gate_names_the_tree_it_judged_or_counts_what_is_not_tracked(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    change: str,
    counts: Optional[str],
) -> None:
    """End with the id of ``lean/`` in the index, or with the two counts.

    With nothing edited and nothing untracked the gate ran on the tracked
    text, and its last line names that tree: the commit's own for a clean
    checkout, another for staged work no commit has. An honest edit not yet
    staged passes and is counted; so is a removed file, an untracked one, and
    one Git ignores, since Lake compiles a source whether or not Git does.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    if change in ('staged', 'edit'):
        _write(lean_project / 'Collatz/Basic.lean', '-- first revision, edited\n')
    if change == 'staged':
        _git(root, shell_environment, 'add', 'lean')
    if change == 'removal':
        (lean_project / '.gitignore').unlink()
    if change in ('untracked', 'ignored'):
        _write(lean_project / 'Collatz/Scratch.lean', '-- scratch\n')
    if change == 'ignored':
        _write(root / '.git/info/exclude', 'Scratch.lean\n')
    result = _run(lean_project, shell_environment)
    assert result.returncode == 0, result.stdout + result.stderr
    verdict = result.stdout.splitlines()[-1]
    if counts is None:
        tree = _git_output(root, shell_environment, 'write-tree', '--prefix=lean/')
        committed = _git_output(root, shell_environment, 'rev-parse', 'HEAD:lean')
        assert verdict == f'Lean gate passed on tree {tree}.'
        assert re.fullmatch('[0-9a-f]{40}', tree)
        assert (tree == committed) == (change == 'none')
    else:
        assert verdict == f'Lean gate passed, not on the tracked text: {counts}.'
    assert len(_commands(shell_environment)) == len(_GATE)


def test_gate_refuses_an_index_with_unmerged_entries(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse, before any build, an index in the middle of a merge under ``lean/``."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    path = 'lean/Collatz/Basic.lean'
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    blob = _blob(root, shell_environment, '-- one side\n')
    _index_info(
        root,
        shell_environment,
        f'0 {"0" * 40}\t{path}',
        *(f'100644 {blob} {stage}\t{path}' for stage in (1, 2, 3)),
    )
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'the index has unmerged entries under lean/; the gate names the tree it'
        ' judges and cannot.' in result.stderr
    )
    assert _commands(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    argnames=('name', 'content', 'message'),
    argvalues=[
        (
            'lean-toolchain',
            _TOOLCHAIN + 'leanprover/lean4:v4.0.0\n',
            _TOOLCHAIN_REFUSED,
        ),
        (
            'lean-toolchain',
            _TOOLCHAIN.replace('leanprover/', 'elsewhere/'),
            _TOOLCHAIN_REFUSED,
        ),
        ('lean-toolchain', _TOOLCHAIN.rstrip('\n'), _TOOLCHAIN_REFUSED),
        ('lean-toolchain', _TOOLCHAIN.replace('\n', ' \n'), _TOOLCHAIN_REFUSED),
        (
            'lake-manifest.json',
            _MANIFEST.replace('"type": "git"', '"type": "path"', 1),
            _MANIFEST_REFUSED,
        ),
        ('lake-manifest.json', _MANIFEST + '\n', _MANIFEST_REFUSED),
        ('lakefile.toml', _LAKEFILE + '\n[[lean_lib]]\nname = "Stray"\n', _CONFIGURED),
    ],
    ids=[
        'second-line',
        'other-origin',
        'no-line-break',
        'trailing-space',
        'path-entry',
        'one-more-byte',
        'lakefile',
    ],
)
def test_gate_admits_the_pin_files_before_any_lake_call(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    name: str,
    content: str,
    message: str,
    mode: str,
) -> None:
    """Refuse another toolchain file, manifest or lakefile before Lake or the toolchain runs.

    Lake reads the manifest, and runs the configuration of every package it
    names, when it loads the project for its first command. In clean mode the
    refusal therefore comes before the cache is fetched, itself a call of Lake.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    assert content != (lean_project / name).read_text(encoding='utf-8')
    _write(lean_project / name, content)
    if mode == 'clean':
        _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
        _git(lean_project.parent, shell_environment, 'add', 'lean')
        _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert message in result.stderr
    assert _commands(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('variable', 'refused'),
    argvalues=[
        ('elsewhere/lean4:v4.34.1', True),
        ('', True),
        (_TOOLCHAIN.strip(), False),
    ],
    ids=['other-origin', 'empty', 'admitted-name'],
)
def test_gate_holds_a_callers_toolchain_variable_to_the_admitted_name(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    variable: str,
    refused: bool,
) -> None:
    """Refuse an ``ELAN_TOOLCHAIN`` that names anything but the admitted toolchain.

    The variable outranks the toolchain file, so the file's admission alone
    would not say which binaries run. Inside ``lake env`` elan sets it to the
    name it resolved, which passes.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['ELAN_TOOLCHAIN'] = variable
    result = _run(lean_project, shell_environment)
    if refused:
        assert result.returncode != 0, result.stdout + result.stderr
        assert (
            f"ELAN_TOOLCHAIN is set to '{variable}', not the toolchain the gate admits"
            f' ({_TOOLCHAIN.strip()}).' in result.stderr
        )
        assert _commands(shell_environment) == []
    else:
        assert result.returncode == 0, result.stdout + result.stderr
        assert _commands(shell_environment) == _GATE


@pytest.mark.parametrize(
    argnames=('entry', 'folder'),
    argvalues=[('.git', False), ('Collatz/.git', True), ('Collatz/.GIT', False)],
    ids=['a-file-at-the-top', 'a-folder-below', 'another-case'],
)
def test_gate_refuses_a_repository_of_its_own_under_lean(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    entry: str,
    folder: bool,
) -> None:
    """Refuse a ``.git`` entry under ``lean/``, which has Git answer for another repository.

    A file ``lean/.git`` that names no repository makes every Git command in
    ``lean/`` fail, so the launcher would take a checkout for no checkout and
    judge nothing that is tracked; a ``.git`` below hides the files beside it.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    if folder:
        (lean_project / entry).mkdir()
    else:
        _write(lean_project / entry, 'gitdir: /nonexistent\n')
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'lean/ holds a .git entry ({entry}); nothing under lean/ is a repository'
        ' of its own.' in result.stderr
    )
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


def test_gate_refuses_a_tree_that_lacks_a_file_the_index_lists(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse to name a tree that leaves out an empty file added with intent to add.

    Such a file is in the index, with the empty blob its bytes hash to, and
    Lake compiles it; the tree Git writes for the index leaves it out.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    _write(lean_project / 'Collatz/Empty.lean', '')
    _git(root, shell_environment, 'add', '--intent-to-add', 'lean/Collatz/Empty.lean')
    listed = len(_git_output(root, shell_environment, 'ls-files', 'lean').splitlines())
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'the tree of lean/ holds {listed - 1} files where the index lists {listed};'
        ' the gate names the tree it judges and cannot.' in result.stderr
    )
    assert _commands(shell_environment) == []


def test_gate_refuses_a_tracked_link_that_the_disk_holds_as_a_file(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse an index entry that is not a regular file, though no link is on disk.

    Where the machine writes links as plain files (``core.symlinks false``), a
    tracked link is a file holding the link's text: the refusal of links sees
    none, and the tree the gate would name holds a link.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    blob = _blob(root, shell_environment, 'Basic.lean')
    _index_info(root, shell_environment, f'120000 {blob}\tlean/Collatz/Linked.lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    _write(lean_project / 'Collatz/Linked.lean', 'Basic.lean')
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'lean/Collatz/Linked.lean is tracked as something other than a regular file.'
        in result.stderr
    )
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('change', 'replayed', 'modules'),
    argvalues=[
        ('sources', ['Collatz.Basic', 'Collatz.Extra.New'], 4),
        ('no-source', [], 3),
    ],
)
def test_partial_replay_takes_the_modules_whose_source_differs(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    change: str,
    replayed: list[str],
    modules: int,
) -> None:
    """Replay only the modules whose source differs between the base tree and the named one.

    The list is Git's difference of the two ``lean/`` trees. The last line says
    "partial", counts the modules replayed of all there are, and names no
    tree. A change that touches no source replays nothing.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    base = _git_output(root, shell_environment, 'rev-parse', 'HEAD:lean')
    if change == 'sources':
        _write(lean_project / 'Collatz/Basic.lean', '-- first revision, edited\n')
        _write(lean_project / 'Collatz/Extra/New.lean', '-- a new module\n')
    else:
        _write(lean_project / 'README.md', 'A note.\n')
    _git(root, shell_environment, 'add', 'lean')
    tree = _git_output(root, shell_environment, 'write-tree', '--prefix=lean/')
    result = _run(lean_project, shell_environment, '--partial', base, tree)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[-1] == (
        f'Lean gate passed, replay partial: {len(replayed)} of {modules} modules.'
    )
    assert ' on tree ' not in result.stdout
    checker = (
        [f'env /toolchain/bin/leanchecker {" ".join(replayed)}'] if replayed else []
    )
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        _SOURCES,
        'build',
        'exe audit --check',
        *checker,
    ]


@pytest.mark.parametrize(
    'fallback',
    [
        'unknown-base',
        'another-tree',
        'a-pin-moved',
        'the-audit-changed',
        'a-script-changed',
        'a-dotted-name',
        'a-digit-led-name',
        'an-unstaged-edit',
    ],
)
def test_partial_replay_falls_back_to_the_full_replay(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    fallback: str,
) -> None:
    """Replay everything, and end as a full run does, where two trees cannot be compared.

    That is when Git does not hold the base, when the tree this run names is
    not the one the caller gave, when one of the gate's own files differs
    between the two (a pin file, the audit, a script), when a changed source's
    path is not its module's name part for part, and when this run names no
    tree because something is edited and not staged. Lake calls
    ``Collatz/Extra.New.lean`` the module ``Collatz.«Extra.New»``, which is not
    the ``Collatz.Extra.New`` that a replay by path would ask for.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    base = _git_output(root, shell_environment, 'rev-parse', 'HEAD:lean')
    _write(lean_project / 'Collatz/Basic.lean', '-- first revision, edited\n')
    if fallback == 'a-pin-moved':
        moved = re.sub('rev = "[0-9a-f]{40}"', f'rev = "{"0" * 40}"', _LAKEFILE)
        _write(lean_project / 'lakefile.toml', moved)
        _stamp(lean_project, shell_environment)
    if fallback == 'the-audit-changed':
        _write(lean_project / 'Audit/alpha.lean', '-- changed audit source\n')
        _stamp(lean_project, shell_environment)
    if fallback == 'a-script-changed':
        _write(lean_project / 'scripts/notes.sh', '# a new script\n')
    if fallback == 'a-dotted-name':
        _write(lean_project / 'Collatz/Extra.New.lean', '-- a dotted name\n')
    if fallback == 'a-digit-led-name':
        _write(
            lean_project / 'Collatz/1st.lean', '-- a name that begins with a digit\n'
        )
    if fallback != 'an-unstaged-edit':
        _git(root, shell_environment, 'add', 'lean')
    tree = _git_output(root, shell_environment, 'write-tree', '--prefix=lean/')
    given = {'unknown-base': ('1' * 40, tree), 'another-tree': (base, base)}
    result = _run(
        lean_project, shell_environment, '--partial', *given.get(fallback, (base, tree))
    )
    assert result.returncode == 0, result.stdout + result.stderr
    verdict = result.stdout.splitlines()[-1]
    if fallback == 'an-unstaged-edit':
        assert verdict == (
            'Lean gate passed, not on the tracked text: 1 tracked files edited,'
            ' 0 untracked.'
        )
    else:
        assert verdict == f'Lean gate passed on tree {tree}.'
    assert _commands(shell_environment) == _GATE


@pytest.mark.parametrize(
    argnames=('silenced', 'message', 'calls'),
    argvalues=[
        (
            'no-sources',
            "the audit's source pass ended without its verdict line",
            [_AUDIT_BUILD, _SOURCES],
        ),
        (
            'short-sources',
            "the audit's source pass ended without its verdict line",
            [_AUDIT_BUILD, _SOURCES],
        ),
        (
            'no-audit',
            'the audit ended without its verdict line',
            [_AUDIT_BUILD, _SOURCES, 'build', 'exe audit --check'],
        ),
    ],
    ids=['source-pass', 'source-pass-short-of-its-count', 'audit'],
)
def test_gate_requires_each_audit_pass_to_end_with_its_verdict(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    silenced: str,
    message: str,
    calls: list[str],
) -> None:
    """Fail when an audit pass exits zero without printing its verdict line.

    The source pass's line counts for a verdict only when it read every source
    it counted: "read 2 of 3 sources", with "SOURCES PASS" after it, is refused.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_VERDICT'] = silenced
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert message in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == calls


def test_gate_rejects_a_failed_kernel_replay(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail when the kernel replay refuses a corpus that built and passed the audit."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_REPLAY'] = 'corpus'
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'corpus replay error' in result.stdout
    assert 'Lean gate passed' not in result.stdout
    commands = _commands(shell_environment)
    assert commands == _GATE


# ------ self-test safety and freshness


@pytest.mark.parametrize('kind', ['regular', 'symlink', 'dangling'])
def test_selftest_preserves_existing_probe_paths(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    kind: str,
) -> None:
    """Refuse owned probe paths without touching their bytes, targets, or stamp."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    probe = lean_project / 'Collatz/AuditSelfTestProbe.lean'
    target = lean_project.parent / 'owned-source.lean'
    content = b'owned probe\x00\n'
    if kind == 'regular':
        probe.write_bytes(content)
    else:
        if kind == 'symlink':
            target.write_bytes(content)
        probe.symlink_to(target)
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0
    assert 'refusing to replace existing probe path' in result.stdout + result.stderr
    assert _calls(shell_environment) == []
    assert stamp.read_bytes() == original_stamp
    if kind == 'regular':
        assert not probe.is_symlink()
        assert probe.read_bytes() == content
    else:
        assert probe.is_symlink()
        assert probe.readlink() == target
        if kind == 'symlink':
            assert target.read_bytes() == content
        else:
            assert not target.exists()


def test_cold_selftest_creates_no_probe_or_stamp(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse a cold self-test before creating a probe or claiming a fresh stamp."""
    stamp = lean_project / 'scripts/selftest.stamp'
    stamp.unlink()
    _write(lean_project / '.lake/packages/mathlib/Mathlib.lean', '-- source only\n')
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0
    assert 'binary cache is missing' in result.stdout + result.stderr
    assert _calls(shell_environment) == []
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()
    assert not stamp.exists()


@pytest.mark.parametrize(
    argnames='header',
    argvalues=[
        '',
        '-- EXEPCT: fixture refusal\n',
        '-- EXPECT: \n',
        '-- EXPECT: fixture refusal\n-- EXPECT: \n',
    ],
    ids=['missing', 'mistyped', 'empty', 'empty-second'],
)
def test_selftest_rejects_missing_expect(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    header: str,
) -> None:
    """Reject malformed fixture expectations before building a probe or stamping."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(lean_project / 'scripts/selftest/refusal.lean', header + '-- fixture\n')
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'selftest FAIL refusal: missing EXPECT' in result.stdout
    assert 'SELFTEST PASS' not in result.stdout
    assert _commands(shell_environment) == [_AUDIT_BUILD, *_CONTROL]
    assert {
        line.split('|', 1)[1] for line in _calls(shell_environment) if '|' in line
    } == {f'{lean_project.resolve()}|-- first revision|4'}
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()
    assert stamp.read_bytes() == original_stamp


@pytest.mark.parametrize(
    argnames=('audit', 'diagnostic'),
    argvalues=[
        ('report', None),
        ('refuse', 'audit refused an admitted corpus'),
        ('silent', "audit passed without expected report 'fixture admitted'"),
    ],
    ids=['admitted', 'refused', 'unreported'],
)
def test_selftest_admit_fixture_needs_pass_and_report(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    audit: str,
    diagnostic: str | None,
) -> None:
    """Pass an admit fixture only when the audit exits zero and prints its report."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/admit.lean',
        '-- EXPECT: fixture admitted\n-- MODE: admit\n',
    )
    shell_environment['LEAN_TEST_ADMIT'] = audit
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   admit' in result.stdout
        assert 'selftest ok   refusal' in result.stdout
        assert 'SELFTEST PASS (stamp written)' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert f'selftest FAIL admit: {diagnostic}' in result.stdout
        assert 'SELFTEST PASS' not in result.stdout
        assert stamp.read_bytes() == original_stamp
    # the kernel replay runs only on a probe the audit admitted with its report
    replayed = [_PROBE_REPLAY] if audit == 'report' else []
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        *replayed,
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


def test_selftest_admit_fixture_must_pass_the_kernel_replay(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail an admit fixture that the audit admits and the kernel replay refuses."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/admit.lean',
        '-- EXPECT: fixture admitted\n-- MODE: admit\n',
    )
    shell_environment['LEAN_TEST_REPLAY'] = 'admit'
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'selftest FAIL admit: kernel replay refused an admitted corpus' in result.stdout
    )
    assert 'admitted replay error' in result.stdout
    assert 'SELFTEST PASS' not in result.stdout
    assert stamp.read_bytes() == original_stamp


def test_selftest_runs_check_fixtures_under_check(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Route a check fixture to `audit --check`, the only mode that refuses it."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/stale.lean',
        '-- EXPECT: fixture stale\n-- MODE: check\n',
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'selftest ok   stale' in result.stdout
    assert 'SELFTEST PASS (stamp written)' in result.stdout
    assert stamp.read_bytes() != original_stamp
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        'build',
        'exe audit --check',
        *_CONTROL,
    ]
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


@pytest.mark.parametrize(
    argnames=('replay', 'diagnostic'),
    argvalues=[
        ('refuse', None),
        ('audit', 'audit refused a fixture meant for the replay'),
        ('pass', 'replay passed on an unchecked declaration'),
        ('mismatch', "replay failed without expected message 'fixture replay refusal'"),
    ],
    ids=['refused', 'audit-refused', 'replayed', 'mismatched'],
)
def test_selftest_replay_fixture_needs_audit_pass_and_kernel_refusal(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    replay: str,
    diagnostic: str | None,
) -> None:
    """Pass a replay fixture only when the audit passes it and the replay refuses it.

    Whatever the verdict, the probe's built module is removed and no other
    built module is: the launcher replays every built module, so a refused
    probe left built would fail the next gate.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/unchecked.lean',
        '-- EXPECT: fixture replay refusal\n-- MODE: replay\n',
    )
    built = lean_project / '.lake/build/lib/lean/Collatz/Basic.olean'
    _write(built, 'object\n')
    shell_environment['LEAN_TEST_REPLAY'] = replay
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   unchecked' in result.stdout
        assert 'SELFTEST PASS (stamp written)' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert f'selftest FAIL unchecked: {diagnostic}' in result.stdout
        assert 'SELFTEST PASS' not in result.stdout
        assert stamp.read_bytes() == original_stamp
    replayed = [] if replay == 'audit' else [_PROBE_REPLAY]
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        'build',
        'exe audit',
        *replayed,
        *_CONTROL,
    ]
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()
    assert not (lean_project / _BUILT_PROBE).exists()
    assert built.exists()


@pytest.mark.parametrize(
    argnames=('sources', 'pins', 'diagnostic'),
    argvalues=[
        ('fixture', 'refuse', None),
        (
            'pass',
            'refuse',
            'selftest FAIL sourced: source pass passed on a refused source',
        ),
        (
            'mismatch',
            'refuse',
            'selftest FAIL sourced: source pass failed without expected message '
            "'fixture source refusal'",
        ),
        ('fixture', 'pass', 'selftest FAIL pins: source pass passed on other pins'),
        ('corpus', 'refuse', 'selftest FAIL control: clean corpus does not pass'),
    ],
    ids=['refused', 'passed', 'other-message', 'pins-passed', 'corpus-refused'],
)
def test_selftest_source_fixture_is_refused_and_never_built(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    sources: str,
    pins: str,
    diagnostic: str | None,
) -> None:
    """Read a source fixture in the scratch project alone, and check the pins and the corpus."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/sourced.lean',
        '-- EXPECT: fixture source refusal\n-- MODE: sources\n',
    )
    shell_environment['LEAN_TEST_SOURCES'] = sources
    shell_environment['LEAN_TEST_PINS'] = pins
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   sourced' in result.stdout
        assert 'selftest ok   pins (other pins are refused)' in result.stdout
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert diagnostic in result.stdout
        assert 'SELFTEST PASS' not in result.stdout
    # the other fixture is built and audited; the source fixture is only read
    control = [_SCRATCH, _SCRATCH, _SOURCES] if sources == 'corpus' else _CONTROL
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        _SCRATCH,
        *control,
    ]
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


@pytest.mark.parametrize(
    argnames=('named', 'module'),
    argvalues=[('', 'AuditSelfTestStray'), (' Qq', 'Qq')],
    ids=['the-usual-module', 'a-named-module'],
)
def test_selftest_plants_a_stray_module_for_a_source_fixture(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    named: str,
    module: str,
) -> None:
    """Compile the stray module before the source pass reads the fixture, and remove it after.

    A fixture may name the module after the folder, so that the planted file
    stands under a real package's module name ahead of that package.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    scripts = lean_project.resolve() / 'scripts'
    source = scripts / f'selftest/stray/{module}.lean'
    _write(source, '-- stray source\n')
    folder = '.lake/packages/mathlib/.lake/build/lib/lean'
    _write(
        lean_project / 'scripts/selftest/sourced.lean',
        '-- EXPECT: fixture source refusal\n-- MODE: sources\n'
        f'-- STRAY: {folder}{named}\n',
    )
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'selftest ok   sourced' in result.stdout
    planted = lean_project.resolve() / folder / module
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        f'env lean -R {source.parent} -o {planted}.olean -i {planted}.ilean {source}',
        _SCRATCH,
        *_CONTROL,
    ]
    assert not planted.with_suffix('.olean').exists()
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


def test_selftest_never_replaces_a_built_file_with_a_stray_module(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail a fixture whose stray module would land on a built file, and leave the file."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(lean_project / 'scripts/selftest/stray/Qq.lean', '-- stray source\n')
    folder = '.lake/packages/Qq/.lake/build/lib/lean'
    built = lean_project / folder / 'Qq.olean'
    _write(built, 'the real built file\n')
    _write(
        lean_project / 'scripts/selftest/sourced.lean',
        f'-- EXPECT: fixture source refusal\n-- MODE: sources\n-- STRAY: {folder} Qq\n',
    )
    stamp = (lean_project / 'scripts/selftest.stamp').read_text(encoding='utf-8')
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'selftest FAIL sourced: a built file stands where the stray module would go'
        in result.stdout
    )
    assert built.read_text(encoding='utf-8') == 'the real built file\n'
    assert not any(
        command.startswith('env lean -R ') for command in _commands(shell_environment)
    )
    assert (lean_project / 'scripts/selftest.stamp').read_text(
        encoding='utf-8'
    ) == stamp


def test_selftest_refuses_a_linked_source_in_the_scratch_project(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail when the source pass passes a symbolic link among the scratch project's sources."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_LINKS'] = 'pass'
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'selftest FAIL links: source pass passed on a linked source' in result.stdout
    assert 'SELFTEST PASS' not in result.stdout


def test_selftest_plants_a_shadow_of_the_probe_and_removes_it(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Copy the probe's built module where a fixture names, for the audit, and remove it after."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    folder = '.lake/packages/mathlib/.lake/build/lib/lean'
    _write(
        lean_project / 'scripts/selftest/shadowed.lean',
        f'-- EXPECT: shadow seen\n-- SHADOW: {folder}\n',
    )
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    # the audit ran with the shadow in place, and neither it nor its folder is left
    assert 'selftest ok   shadowed' in result.stdout
    assert not (lean_project / folder / 'Collatz').exists()
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


def test_selftest_plants_a_stray_module_and_removes_it(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Compile a fixture's stray module where the fixture names, and remove it after."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    scripts = lean_project.resolve() / 'scripts'
    source = scripts / 'selftest/stray/AuditSelfTestStray.lean'
    _write(source, '-- stray source\n')
    _write(
        lean_project / 'scripts/selftest/strayed.lean',
        '-- EXPECT: fixture refusal\n-- STRAY: .lake/build/lib/lean\n',
    )
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'selftest ok   strayed' in result.stdout
    planted = lean_project.resolve() / '.lake/build/lib/lean/AuditSelfTestStray'
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        f'env lean -R {source.parent} -o {planted}.olean -i {planted}.ilean {source}',
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not planted.with_suffix('.olean').exists()
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


@pytest.mark.parametrize(
    argnames=('setting', 'value', 'diagnostic', 'output'),
    argvalues=[
        (
            'LEAN_TEST_BUILD',
            'probe-error',
            'refusal: fixture does not build',
            'fixture build error',
        ),
        (
            'LEAN_TEST_REFUSAL',
            'pass',
            'refusal: audit passed on a violating corpus',
            'fixture audit passed',
        ),
        (
            'LEAN_TEST_REFUSAL',
            'mismatch',
            "refusal: audit failed without expected message 'fixture refusal'",
            'FAIL another refusal',
        ),
        (
            'LEAN_TEST_CONTROL',
            'fail',
            'control: clean corpus does not pass',
            'FAIL control audit error',
        ),
        (
            'LEAN_TEST_BUILD',
            'edit',
            "inputs: the stamp's inputs changed during the run",
            None,
        ),
    ],
    ids=['unbuilt', 'passed', 'mismatched', 'control', 'edited'],
)
def test_selftest_failures_print_output_and_keep_the_stamp(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    setting: str,
    value: str,
    diagnostic: str,
    output: str | None,
) -> None:
    """Fail each broken verdict with its diagnostic, never stamping or leaving a probe."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment[setting] = value
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert f'selftest FAIL {diagnostic}' in result.stdout
    if output is not None:
        assert output in result.stdout
    assert 'SELFTEST PASS' not in result.stdout
    assert stamp.read_bytes() == original_stamp
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


@pytest.mark.parametrize(
    argnames=('fragments', 'missing'),
    argvalues=[
        (['fixture refusal', 'FAIL fixture'], None),
        (['fixture refusal', 'absent fragment'], 'absent fragment'),
        (['absent fragment', 'fixture refusal'], 'absent fragment'),
    ],
    ids=['all', 'second-missing', 'first-missing'],
)
def test_selftest_requires_every_expected_fragment(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    fragments: list[str],
    missing: str | None,
) -> None:
    """Pass a fixture only when the audit output holds every one of its fragments."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/refusal.lean',
        ''.join(f'-- EXPECT: {fragment}\n' for fragment in fragments),
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if missing is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   refusal' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert (
            f"selftest FAIL refusal: audit failed without expected message '{missing}'"
            in result.stdout
        )
        assert stamp.read_bytes() == original_stamp


@pytest.mark.parametrize(
    argnames=('placement', 'diagnostic'),
    argvalues=[
        ('placed', None),
        ('unlisted', "L9994 records [], not ['Collatz.L9995.claim']"),
        (
            'extra',
            "top records ['Collatz.L9994.claim', 'Collatz.L9995.claim'],"
            " not ['Collatz.L9995.claim']",
        ),
        ('foreign', 'L9995 records a declaration of Collatz.Elsewhere'),
        ('unlisted-axiom', f'L9995 records {_MINTED} outside its axioms'),
        ('detached', 'L9995 records a record the top-level array lacks'),
        ('leaked', 'L1 records a probe declaration that no RECORD line places'),
        ('unprinted', 'no manifest in the audit output'),
    ],
)
def test_selftest_places_compiler_records_by_structure(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    placement: str,
    diagnostic: str | None,
) -> None:
    """Read a print fixture's manifest and find each compiler record where its rows say."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/record.lean',
        '-- EXPECT: fixture admitted\n'
        '-- MODE: print\n'
        '-- RECORD: L9995 Collatz.L9995.claim\n'
        '-- RECORD: L9994 Collatz.L9995.claim\n'
        '-- RECORD: top Collatz.L9995.claim\n',
    )
    record = {
        'axiom': _MINTED,
        'declaration': 'Collatz.L9995.claim',
        'module': 'Collatz.AuditSelfTestProbe',
    }
    manifest = {
        'compiler': [record],
        'claims': [
            {'id': 'L9994', 'axioms': [_MINTED], 'compiler': [record]},
            {'id': 'L9995', 'axioms': [_MINTED], 'compiler': [record]},
        ],
    }
    if placement == 'unlisted':
        manifest['claims'][0]['compiler'] = []
    elif placement == 'extra':
        manifest['compiler'] = [
            record,
            {**record, 'declaration': 'Collatz.L9994.claim'},
        ]
    elif placement == 'foreign':
        record['module'] = 'Collatz.Elsewhere'
    elif placement == 'unlisted-axiom':
        manifest['claims'][1]['axioms'] = []
    elif placement == 'detached':
        manifest['compiler'] = [{**record, 'axiom': 'Collatz.other_axiom'}]
    elif placement == 'leaked':
        manifest['claims'].append({'id': 'L1', 'axioms': [], 'compiler': [record]})
    if placement != 'unprinted':
        _write(
            pathlib.Path(shell_environment['LEAN_TEST_MANIFEST']),
            json.dumps(manifest, indent=1) + '\n',
        )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   record' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert (
            f'selftest FAIL record: record check failed: {diagnostic}' in result.stdout
        )
        assert stamp.read_bytes() == original_stamp
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit --print',
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not (lean_project / 'Collatz/AuditSelfTestProbe.lean').exists()


def test_selftest_rejects_a_print_fixture_without_records(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse a print fixture that places no record before building its probe."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/record.lean',
        '-- EXPECT: fixture admitted\n-- MODE: print\n',
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'selftest FAIL record: missing RECORD' in result.stdout
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert stamp.read_bytes() == original_stamp


def test_digest_is_independent_of_locale(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Hash the same mixed-case source paths identically in C and US UTF-8 locales."""
    locales = subprocess.run(
        ['locale', '-a'],
        env=shell_environment,
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    ).stdout.splitlines()
    english = next(
        (name for name in locales if name.lower().replace('-', '') == 'en_us.utf8'),
        None,
    )
    if english is None:
        pytest.skip('en_US UTF-8 locale is not installed')
    baseline = _run(lean_project, shell_environment, script='selftest_digest.sh')
    shell_environment['LC_ALL'] = english
    localized = _run(lean_project, shell_environment, script='selftest_digest.sh')
    assert baseline.returncode == 0, baseline.stdout + baseline.stderr
    assert localized.returncode == 0, localized.stdout + localized.stderr
    assert baseline.stdout == localized.stdout


@pytest.mark.parametrize(
    argnames=('source', 'invalidates'),
    argvalues=[
        ('Audit/alpha.lean', True),
        ('lean-toolchain', True),
        ('lakefile.toml', True),
        ('lake-manifest.json', True),
        ('scripts/audit_selftest.sh', True),
        ('scripts/selftest/refusal.lean', True),
        ('scripts/gate.sh', False),
        ('scripts/selftest_digest.sh', False),
    ],
)
def test_digest_tracks_only_refusal_inputs(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    source: str,
    invalidates: bool,
) -> None:
    """Hash refusal inputs; gate or helper edits alone need no new self-test stamp."""
    stamp = (lean_project / 'scripts/selftest.stamp').read_text(encoding='utf-8')
    path = lean_project / source
    _write(path, path.read_text(encoding='utf-8') + '\n')
    result = _run(lean_project, shell_environment, script='selftest_digest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    if invalidates:
        assert result.stdout != stamp
    else:
        assert result.stdout == stamp


# ------ thread cap


@pytest.mark.parametrize(
    argnames=('caller', 'threads'),
    argvalues=[('2', '2'), ('', '4')],
    ids=['caller-value', 'empty'],
)
@pytest.mark.parametrize('run', ['in-place', 'clean', 'self-test'])
def test_lake_calls_receive_the_thread_cap(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    run: str,
    caller: str,
    threads: str,
) -> None:
    """Keep a caller's thread cap for every Lake call, and default an empty one to 4."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    if run == 'clean':
        _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
        _git(lean_project.parent, shell_environment, 'add', 'lean')
        _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_NUM_THREADS'] = caller
    arguments = ['--clean'] if run == 'clean' else []
    script = 'audit_selftest.sh' if run == 'self-test' else 'gate.sh'
    result = _run(lean_project, shell_environment, *arguments, script=script)
    assert result.returncode == 0, result.stdout + result.stderr
    calls = [line.split('|') for line in _calls(shell_environment)]
    assert calls
    assert {cap for _, _, _, cap in calls} == {threads}


@pytest.mark.parametrize('threads', ['0', '-1', 'four'])
@pytest.mark.parametrize('run', ['in-place', 'clean', 'self-test'])
def test_invalid_thread_caps_fail_before_lake(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    run: str,
    threads: str,
) -> None:
    """Refuse a thread cap that is not a positive whole number before any Lake call."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    if run == 'clean':
        _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
        _git(lean_project.parent, shell_environment, 'add', 'lean')
        _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_NUM_THREADS'] = threads
    arguments = ['--clean'] if run == 'clean' else []
    script = 'audit_selftest.sh' if run == 'self-test' else 'gate.sh'
    result = _run(lean_project, shell_environment, *arguments, script=script)
    assert result.returncode == 2, result.stdout + result.stderr
    assert (
        f"Error: LEAN_NUM_THREADS must be a positive whole number, not '{threads}'."
        in result.stderr
    )
    assert _calls(shell_environment) == []


# ------ helpers


def _write(path: pathlib.Path, content: str) -> None:
    """Write a UTF-8 fixture file and create its parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')


def _run(
    lean: pathlib.Path,
    environment: dict[str, str],
    *arguments: str,
    script: str = 'gate.sh',
) -> subprocess.CompletedProcess[str]:
    """Invoke a copied real script from outside the Lean project."""
    return subprocess.run(
        ['bash', str(lean / 'scripts' / script), *arguments],
        cwd=lean.parent,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )


def _stamp(lean: pathlib.Path, environment: dict[str, str]) -> None:
    """Stamp only a pytest fixture's copied audit surface."""
    result = _run(lean, environment, script='selftest_digest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    _write(lean / 'scripts/selftest.stamp', result.stdout)


def _calls(environment: dict[str, str]) -> list[str]:
    """Read the fake Lake boundary log, or no calls when the script refused early."""
    path = pathlib.Path(environment['LEAN_TEST_CALLS'])
    return path.read_text(encoding='utf-8').splitlines() if path.exists() else []


def _commands(environment: dict[str, str]) -> list[str]:
    """Return the fake Lake calls by command, a scratch source pass as `_SCRATCH`."""
    commands = [line.split('|')[0] for line in _calls(environment)]
    return [
        _SCRATCH if command.startswith('env bash -c ') else command
        for command in commands
    ]


def _git(
    root: pathlib.Path,
    environment: dict[str, str],
    *arguments: str,
) -> None:
    """Run real Git only in a pytest repository with an isolated author and hooks."""
    subprocess.run(
        [
            'git',
            '-c',
            'user.name=Lean workflow tests',
            '-c',
            'user.email=lean@example.test',
            '-c',
            'core.hooksPath=/dev/null',
            '-c',
            'commit.gpgsign=false',
            *arguments,
        ],
        cwd=root,
        env=environment,
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )


def _git_output(
    root: pathlib.Path,
    environment: dict[str, str],
    *arguments: str,
) -> str:
    """Return what a read-only Git command prints in a pytest repository."""
    result = subprocess.run(
        ['git', *arguments],
        cwd=root,
        env=environment,
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )
    return result.stdout.strip()


def _blob(root: pathlib.Path, environment: dict[str, str], content: str) -> str:
    """Store ``content`` as a blob, no filter applied, and return its id."""
    result = subprocess.run(
        ['git', 'hash-object', '-w', '--no-filters', '--stdin'],
        cwd=root,
        env=environment,
        input=content,
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )
    return result.stdout.strip()


def _index_info(
    root: pathlib.Path,
    environment: dict[str, str],
    *records: str,
) -> None:
    """Feed index records to Git as they stand, so no disk or filter touches a path."""
    subprocess.run(
        ['git', 'update-index', '-z', '--index-info'],
        cwd=root,
        env=environment,
        input=''.join(f'{record}\0' for record in records),
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )
