#!/usr/bin/env python3
"""Validate station deployment in retained external Git fixtures, without models.

Requires an installed Fractal development environment. Invoke with --repo and
--output, both explicit; --output must be outside the source repository. Every
run creates a new directory there, never overwriting an earlier receipt.

The bounded --check-source mode needs Jinja2 and the target's declared Python
dependencies, but never initializes Fractal or writes Git state. An optional
--receipt saves its full results to a new external JSON file.

This exercises real template rendering, Node.init, step discovery and dispatch
up to the provider process boundary. It does not establish model availability,
instruction compliance, mathematical correctness, or the semantics of arbitrary
pruning combinations. Human review of surviving duties remains required.
"""

from __future__ import annotations

import argparse
from contextlib import ExitStack, redirect_stdout
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
from importlib import metadata, util
import io
import json
import os
from pathlib import Path
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
import traceback
from types import SimpleNamespace
from unittest.mock import patch


GUIDANCE_TREES = ('docs', 'campaign/guides')
#: the project wiki's index and settings and the engine's settings file naming its folder,
#: which the engine's init reads on the base and the fixture must therefore carry
PROJECT_WIKI_FILES = ('docs/_index.md', 'docs/.wiki/settings.json', '.fractal/.settings.json')
GUIDANCE_FILES = (
    'README.md', 'AGENTS.md', 'CLAUDE.md', 'campaign/README.md', 'campaign/AGENTS.md',
)
IMPORT_FILES = ('pyproject.toml', 'uv.lock', 'tools/README.md')
CHAINS = {
    'admiral': 'PREPARE PLAN ATTACK MANAGE INTEGRATE CHALLENGE RESOLVE COMMIT',
    'crew': 'PREPARE PLAN ADVANCE ATTACK MANAGE INTEGRATE CHALLENGE RESOLVE COMMIT',
    'scout': 'PREPARE PLAN EXPLORE MANAGE INTEGRATE CHALLENGE RESOLVE COMMIT',
    'surveyor': 'PREPARE ATTACK COMMIT',
    'shipwright': 'PREPARE PLAN WORK MANAGE INTEGRATE CHALLENGE RESOLVE COMMIT',
    'engineer': 'PREPARE PLAN WORK MANAGE INTEGRATE CHALLENGE RESOLVE COMMIT',
    'librarian': 'PREPARE INVENTORY EXTRACT INTEGRATE COMMIT',
}
CORE = {
    'admiral': {'PREPARE', 'ATTACK', 'MANAGE', 'COMMIT'},
    'crew': {'PREPARE', 'ATTACK', 'COMMIT'},
    'scout': {'PREPARE', 'EXPLORE', 'COMMIT'},
    'surveyor': {'PREPARE', 'ATTACK', 'COMMIT'},
    'shipwright': {'PREPARE', 'WORK', 'COMMIT'},
    'engineer': {'PREPARE', 'WORK', 'COMMIT'},
    'librarian': {'PREPARE', 'INVENTORY', 'EXTRACT', 'INTEGRATE', 'COMMIT'},
}
# The main step of each station, the step the ops scripts watch by role; the
# name differs per station.
MAIN = {
    'admiral': 'ATTACK',
    'crew': 'ATTACK',
    'scout': 'EXPLORE',
    'surveyor': 'ATTACK',
    'shipwright': 'WORK',
    'engineer': 'WORK',
}
# The steps at the work_timeout ceiling.
WORK_STEPS = {
    'admiral': {'ATTACK', 'INTEGRATE', 'RESOLVE'},
    'crew': {'ADVANCE', 'ATTACK', 'INTEGRATE', 'RESOLVE'},
    'scout': {'EXPLORE', 'INTEGRATE', 'RESOLVE'},
    'surveyor': {'ATTACK'},
    'shipwright': {'WORK', 'INTEGRATE', 'RESOLVE'},
    'engineer': {'WORK', 'INTEGRATE', 'RESOLVE'},
    'librarian': {'INVENTORY', 'EXTRACT', 'INTEGRATE'},
}
CODEX_CONFIG = {
    'model_reasoning_effort': 'max', 'plan_mode_reasoning_effort': 'max',
    'sandbox_mode': 'danger-full-access', 'approval_policy': 'never',
    'features': {
        'fast_mode': False, 'memories': False,
        'context_management': {'experimental_mode': True},
        'multi_agent': True, 'multi_agent_v2': {'enabled': True},
    },
    'analytics': {'enabled': False},
}
CLAUDE_CONFIG = {
    'fastMode': False, 'alwaysThinkingEnabled': True, 'autoMemoryEnabled': False,
    'permissions': {'defaultMode': 'bypassPermissions'},
    'env': {'CLAUDE_CODE_DISABLE_AUTO_MEMORY': '1', 'CLAUDE_CODE_ENABLE_TELEMETRY': '0',
            'CLAUDE_CODE_MAX_OUTPUT_TOKENS': '128000'},
}
SURVEYOR_CLAUDE_DENY = [
    'Bash(ps)', 'Bash(ps:*)', 'Bash(pgrep:*)', 'Bash(pkill:*)', 'Bash(killall:*)',
    'Bash(top)', 'Bash(top:*)', 'Bash(htop)', 'Bash(htop:*)',
]
NODE_CONFIG = {
    'agent': 'codex', 'model': 'gpt-6-astra', 'effort': 'max',
    'sync': False, 'detached': False, 'step_timeout': '2h',
    'max_depth': 0, 'max_children': 0, 'max_descendants': 0,
}
NATIVE_ONLY = (
    'model_instructions_file', 'developer_instructions',
    'experimental_instructions_file', '--system-prompt', '--system-prompt-file',
    '--append-system-prompt', '--append-system-prompt-file',
)
PROJECT_SELECTORS = ('VIRTUAL_ENV', 'UV_PROJECT', 'UV_PROJECT_ENVIRONMENT', 'UV_WORKING_DIR', 'UV_NO_PROJECT')
PRESERVED_MARKERS = {
    'OPENAI_API_KEY': 'validator-inert-openai-marker',
    'ANTHROPIC_API_KEY': 'validator-inert-anthropic-marker',
    '_NODE': 'validator-node-marker', 'NODE_DIR': 'validator-node-dir-marker',
    'RUN_ID': 'validator-run-marker', 'STEP_ID': 'validator-step-marker',
    'UV_RUN_RECURSION_DEPTH': '1',
}
COMMISSION = (
    'Validate this dormant station fixture only; do not launch any agent.\n'
    'Literal data: {{ untouched_name }}; {% untouched_block %}; {x: y}.\n'
    'Quotes remain "double" and \'single\'.\n'
    'Output: the fixture receipt. No mathematical work or outside communication.'
)


@dataclass(frozen=True)
class Case:
    label: str
    excludes: tuple[str, ...] = ()
    effort: str = 'max'
    agent: str = 'codex'
    model: str = 'gpt-6-astra'
    work_timeout: str = '20m'
    node_options: tuple[tuple[str, object], ...] = ()
    documented_argv: tuple[str, ...] = ()
    fixture_substitutions: tuple[tuple[str, str], ...] = ()
    documented_paragraph: str = ''


def run(argv, *, cwd, env=None, check=True):
    return subprocess.run(argv, cwd=cwd, env=env, check=check, text=True, capture_output=True)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def json_digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def file_record(path):
    if path.is_symlink():
        return {'symlink': os.readlink(path)}
    return {'sha256': digest(path), 'executable': bool(path.stat().st_mode & 0o111)}


def import_inputs(source):
    """The actual flat package and packaging inputs needed by import probes."""
    paths = [source / relative for relative in IMPORT_FILES]
    paths.extend(sorted((source / 'tools').rglob('*.py')))
    assert source / 'tools/__init__.py' in paths, 'Flat tools package is missing.'
    assert all(path.is_file() for path in paths), 'Required flat-package inputs are missing.'
    return paths


def source_inventory(source):
    """Hash station, guidance, flat-package, and validator inputs."""
    paths = set((source / 'campaign/stations').rglob('*'))
    paths.update(import_inputs(source))
    for relative in GUIDANCE_TREES:
        paths.update(p for p in (source / relative).rglob('*.md')
                     if not any(part.startswith('.') for part in p.relative_to(source).parts))
    paths.update(source / p for p in GUIDANCE_FILES)
    paths.update(source / p for p in PROJECT_WIKI_FILES)
    for charter in (source / 'campaign/stations').glob('*/NODE.md'):
        paths.update(source / relative for relative in reading_paths(charter.read_text()))
    helper = source / 'campaign/scripts/validate_stations.py'
    if helper.is_file():
        paths.add(helper)
    result = {}
    for path in sorted(paths):
        if path.is_file() or path.is_symlink():
            if path.is_symlink():
                assert path.resolve().is_relative_to(source), f'External source symlink: {path}'
            result[path.relative_to(source).as_posix()] = file_record(path)
    return result


def index_digest(repo):
    path = Path(run(['git', 'rev-parse', '--git-path', 'index'], cwd=repo).stdout.strip())
    if not path.is_absolute():
        path = repo / path
    return digest(path) if path.exists() else None


def filenames(station):
    return [f'{i:02d}-{name}.md' for i, name in enumerate(CHAINS[station].split())]


def names(files):
    return [Path(name).stem.split('-', 1)[1] for name in files]


def exclusions_for(station, kept):
    return tuple('steps/' + f for f in filenames(station) if names([f])[0] not in kept)


def documented_recipes(station, readme):
    """Parse complete init recipes and flag-only fragments without shell execution.

    Only named fixture inputs and explicit resource placeholders are replaced.
    Literal route, resource, timeout, and selection flags reach Node.init; an
    unsupported flag is an error rather than silently disappearing from a case.
    """
    recipes = []
    booleans = {'--local': ('local', True), '--blind': ('blind', True),
                '--sealed': ('sealed', True), '--no-sync': ('sync', False)}
    converters = {
        '--agent': str, '--model': str, '--effort': str, '--step-timeout': str,
        '--max-depth': int, '--max-children': int, '--max-descendants': int,
        '--max-cost': float, '--reserve-budget': str, '--max-iters': int,
        '--timeout': str, '--iter-timeout': str,
    }
    placeholders = {
        ('--max-cost', 'CAP'): '10', ('--reserve-budget', 'RESERVE'): '1',
        ('--max-iters', 'ITERATIONS'): '1', ('--timeout', 'RUN_LIMIT'): '1h',
    }
    pattern = r'^[ \t]*```(?:sh|shell|bash|zsh)?[ \t]*\n(.*?)^[ \t]*```'
    for fence in re.finditer(pattern, readme, re.M | re.S):
        block = fence.group(1).replace('\\\n', ' ')
        # The recipe's prose is the paragraph immediately before its fence.
        paragraph = readme[:fence.start()].rstrip().rsplit('\n\n', 1)[-1]
        for line in block.splitlines():
            words = shlex.split(line, comments=True)
            if not words:
                continue
            full_command = words[:3] == ['fractal', 'node', 'init']
            if not full_command and not words[0].startswith('--'):
                continue
            arguments = words[3:] if full_command else words[:]
            substitutions = []
            if full_command:
                assert arguments and arguments[0] == 'TASK', (station, line)
                substitutions.append(('TASK', 'unique dormant fixture name'))
                arguments.pop(0)
            cut, options, values, seen = [], {}, {}, set()
            index = 0
            while index < len(arguments):
                word = arguments[index]
                index += 1
                flag, equals, value = word.partition('=')
                assert flag == '--exclude' or flag not in seen, (station, 'Repeated documented flag', flag)
                seen.add(flag)
                if flag in booleans:
                    assert not equals, (station, word)
                    key, converted = booleans[flag]
                else:
                    assert flag in converters or flag in ('--exclude', '--set', '--template', '--values', '--pin'), (
                        station, 'Unsupported documented flag', flag)
                    if not equals:
                        assert index < len(arguments), (station, 'Missing flag value', flag)
                        value = arguments[index]
                        index += 1
                    assert value and not value.startswith('--'), (station, 'Missing flag value', flag)
                    if flag == '--exclude':
                        cut.append(value)
                        continue
                    if flag == '--set':
                        parsed = tomllib.loads(value)
                        assert set(parsed) == {'work_timeout'} and isinstance(parsed['work_timeout'], str), (
                            station, 'Unsupported documented template value', value)
                        assert not values, (station, 'Repeated work_timeout', line)
                        values.update(parsed)
                        continue
                    if flag in ('--template', '--values', '--pin'):
                        expected = {'--template': f'campaign/stations/{station}@REF',
                                    '--values': 'tmp/commission.toml', '--pin': 'COMMIT'}[flag]
                        assert value == expected, (station, flag, value)
                        assert flag != '--pin' or station == 'surveyor', (station, flag)
                        replacements = {'--template': 'captured station template at fixture commit',
                                        '--values': 'inert fixture commission TOML',
                                        '--pin': 'frozen fixture subject commit'}
                        substitutions.append((word if equals else f'{flag} {value}', replacements[flag]))
                        continue
                    replacement = placeholders.get((flag, value))
                    if replacement is not None:
                        substitutions.append((f'{flag}={value}', f'{flag}={replacement}'))
                        value = replacement
                    key = flag[2:].replace('-', '_')
                    converted = converters[flag](value)
                assert key not in options, (station, 'Repeated documented flag', flag)
                options[key] = converted
            if full_command:
                required = {'--template', '--values'}
                if station == 'surveyor':
                    required.update(('--pin', '--blind', '--sealed'))
                assert required <= seen, (station, 'Incomplete documented init command', sorted(required - seen))
            assert len(cut) == len(set(cut)), (station, line)
            assert all(re.fullmatch(r'steps/\d{2}-[A-Z_]+\.md', path) for path in cut), cut
            route = {key: options.pop(key) for key in ('agent', 'model', 'effort') if key in options}
            assert station == 'surveyor' or route.get('agent', 'codex') == 'codex', (station, route)
            if station == 'librarian':
                assert not {'agent', 'model'} & route.keys(), (station, 'Forbidden launch route override', route)
            recipes.append(Case(f'recipe_{len(recipes) + 1}', tuple(cut), **route,
                                work_timeout=values.get('work_timeout', '6h'),
                                node_options=tuple(options.items()), documented_argv=tuple(words),
                                fixture_substitutions=tuple(substitutions), documented_paragraph=paragraph))
    return recipes


def child_grant(node_options):
    """Whether the documented init options raise any child cap above the zero preset."""
    return any(value > 0 for key, value in node_options
               if key in ('max_depth', 'max_children', 'max_descendants'))


def optional_manage(station):
    return 'MANAGE' in CHAINS[station].split() and 'MANAGE' not in CORE[station]


def validate_selection(station, excludes, node_options=()):
    """Validate the station's core, coupled review module, and child modules before deployment."""
    full = {'steps/' + filename for filename in filenames(station)}
    if not set(excludes) <= full or len(excludes) != len(set(excludes)):
        raise ValueError(f'{station}: unknown or repeated exclusion: {excludes}')
    kept = set(names(full - set(excludes)))
    if not CORE[station] <= kept:
        raise ValueError(f'{station}: excluded a core step: {kept}')
    if 'CHALLENGE' in CHAINS[station].split():
        if ('CHALLENGE' in kept) != ('RESOLVE' in kept):
            raise ValueError(f'{station}: CHALLENGE and RESOLVE must be selected together')
    if optional_manage(station) and 'MANAGE' in kept and 'INTEGRATE' not in kept:
        raise ValueError(f'{station}: MANAGE requires INTEGRATE')
    if 'MANAGE' in CHAINS[station].split() and child_grant(node_options):
        if 'MANAGE' not in kept:
            raise ValueError(f'{station}: child grant without MANAGE')
        if 'INTEGRATE' not in kept:
            raise ValueError(f'{station}: child grant without intake')
    if child_grant(node_options) and dict(node_options).get('max_iters') == 1:
        raise ValueError(f'{station}: a one-iteration node cannot take a child grant')
    return kept


def literal_one_iteration(recipe):
    """Whether the documented recipe carries a literal `--max-iters=1`, not the ITERATIONS placeholder."""
    return (dict(recipe.node_options).get('max_iters') == 1
            and '--max-iters=ITERATIONS' not in dict(recipe.fixture_substitutions))


def assert_recipe_composition(station, recipe):
    """A documented recipe keeps MANAGE or INTEGRATE only under a child grant.

    A recipe with a literal `--max-iters=1` is an exploration child: it keeps
    only the station's core steps and carries no child grant.
    """
    kept = set(names({'steps/' + f for f in filenames(station)} - set(recipe.excludes)))
    if literal_one_iteration(recipe):
        if kept != CORE[station]:
            raise ValueError(f'{station}: one-iteration recipe keeps more than the core: {recipe.documented_argv}')
        if child_grant(recipe.node_options):
            raise ValueError(f'{station}: one-iteration recipe carries a child grant: {recipe.documented_argv}')
    if 'MANAGE' not in CHAINS[station].split() or child_grant(recipe.node_options):
        return
    if optional_manage(station) and 'MANAGE' in kept:
        raise ValueError(f'{station}: recipe keeps MANAGE without a child grant: {recipe.documented_argv}')
    if 'INTEGRATE' in kept:
        raise ValueError(f'{station}: recipe keeps INTEGRATE without a child grant: {recipe.documented_argv}')


DEFAULT_CEILINGS = {'work_timeout': '6h', 'step_timeout': '2h'}


def recipe_ceiling(station, recipe):
    """A recipe's printed ceiling sum, the bold `**<N>h**` of its paragraph, equals its retained steps' sum.

    The sum is recomputed at the README defaults, or at a recipe's own ceiling
    flags when its paragraph states their values; a recipe that prints no sum,
    or changes a ceiling its paragraph does not state, is skipped and recorded.
    """
    record = {'recipe': recipe.label, 'documented_argv': list(recipe.documented_argv)}
    printed = re.findall(r'\*\*(\d+)h\*\*', recipe.documented_paragraph)
    assert len(printed) <= 1, (station, 'Several printed ceiling sums', recipe.documented_argv)
    if not printed:
        return {**record, 'skipped': 'the recipe paragraph prints no bold ceiling sum'}
    ceilings = {'work_timeout': recipe.work_timeout,
                'step_timeout': dict(recipe.node_options).get('step_timeout', DEFAULT_CEILINGS['step_timeout'])}
    changed = {key: value for key, value in ceilings.items() if value != DEFAULT_CEILINGS[key]}
    if any(value not in recipe.documented_paragraph for value in changed.values()):
        return {**record, 'skipped': f'the recipe changes a ceiling its paragraph does not state: {changed}'}
    hours = {}
    for key, value in ceilings.items():
        match = re.fullmatch(r'(\d+)h', value)
        if match is None:
            return {**record, 'skipped': f'{key} {value} is not a whole number of hours'}
        hours[key] = int(match.group(1))
    kept = names({'steps/' + f for f in filenames(station)} - set(recipe.excludes))
    computed = sum(hours['work_timeout'] if step in WORK_STEPS[station] else hours['step_timeout'] for step in kept)
    if computed != int(printed[0]):
        raise ValueError(f'{station}: recipe prints {printed[0]}h but its retained steps sum to {computed}h: '
                         f'{recipe.documented_argv}')
    return {**record, 'printed_hours': int(printed[0]), 'computed_hours': computed, 'ceilings': ceilings}


def invalid_recipes(station):
    """Documented recipes the validator must refuse, each with the substring its error names."""
    core = exclusions_for(station, CORE[station])
    grant = (('max_depth', 1), ('max_children', 1), ('max_descendants', 1))
    optional = [step for step in CHAINS[station].split() if step not in CORE[station]]
    invalid = [
        ('one_iteration_with_grant',
         Case('one_iteration_with_grant', core, node_options=(('max_iters', 1), *grant),
              documented_argv=('--max-iters=1', *core)),
         'carries a child grant'),
        ('printed_sum_differs',
         Case('printed_sum_differs', core, work_timeout=DEFAULT_CEILINGS['work_timeout'], documented_argv=core,
              documented_paragraph='Core steps; default ceiling sum **99h**.'),
         'retained steps sum to'),
    ]
    if optional:
        invalid.append(('one_iteration_beyond_core',
                        Case('one_iteration_beyond_core', exclusions_for(station, CORE[station] | {optional[0]}),
                             node_options=(('max_iters', 1),), documented_argv=('--max-iters=1',)),
                        'keeps more than the core'))
    if 'MANAGE' in CHAINS[station].split():
        invalid.append(('dead_weight', Case('dead_weight', documented_argv=('--max-iters=3',)), 'without a child grant'))
    return invalid


def assert_recipes_refused(station):
    """Every invalid recipe raises the named ValueError; an acceptance is a defect."""
    refused = []
    for label, recipe, message in invalid_recipes(station):
        try:
            assert_recipe_composition(station, recipe)
            recipe_ceiling(station, recipe)
        except ValueError as error:
            assert message in str(error), (station, label, str(error))
            refused.append({'case': f'{station}_{label}', 'exclude': list(recipe.excludes),
                            'node_options': dict(recipe.node_options), 'validator_rejected': str(error)})
        else:
            raise AssertionError((station, 'Invalid recipe accepted', label, recipe))
    return refused


def cases_for(station, readme):
    documented = documented_recipes(station, readme)
    assert documented, f'{station}: no literal documented init recipe or flag fragment'
    for recipe in documented:
        assert_recipe_composition(station, recipe)
        recipe_ceiling(station, recipe)
    cases = [Case('full'), Case('core', exclusions_for(station, CORE[station])), *documented]
    cases.append(Case('lower_astra_effort', effort='high'))
    # Capture untouched defaults separately from the 20m acceptance override.
    cases.append(Case('default_work_timeout', work_timeout='6h'))
    cases.append(Case('node_step_timeout_override', node_options=(('step_timeout', '7m'),)))
    if station == 'crew':
        interactions = {
            'advance_without_plan_or_resolve': {'PREPARE', 'ADVANCE', 'ATTACK', 'COMMIT'},
            'challenge_without_plan': {'PREPARE', 'ATTACK', 'CHALLENGE', 'RESOLVE', 'COMMIT'},
            'plan_challenge_without_advance': {'PREPARE', 'PLAN', 'ATTACK', 'CHALLENGE', 'RESOLVE', 'COMMIT'},
            'integrate_without_manage': {'PREPARE', 'ATTACK', 'INTEGRATE', 'COMMIT'},
            'advance_with_manage_and_integrate': {'PREPARE', 'ADVANCE', 'ATTACK', 'MANAGE', 'INTEGRATE', 'COMMIT'},
        }
        for label, kept in interactions.items():
            cut = exclusions_for(station, kept)
            if not any(case.excludes == cut for case in cases):
                cases.append(Case(label, cut))
    if station == 'surveyor':
        launch = next(case for case in documented
                      if case.documented_argv[:3] == ('fractal', 'node', 'init'))
        for effort in ('xhigh', 'max'):
            route_flags = ('--agent=claude', '--model=claude-fable-5-1', f'--effort={effort}')
            cases.append(Case(f'fable_{effort}', launch.excludes, agent='claude',
                              model='claude-fable-5-1', effort=effort,
                              work_timeout=launch.work_timeout, node_options=launch.node_options,
                              documented_argv=(*launch.documented_argv, *route_flags),
                              fixture_substitutions=launch.fixture_substitutions))
    for case in cases:
        validate_selection(station, case.excludes, case.node_options)
        if station in ('surveyor', 'librarian'):
            assert not child_grant(case.node_options), (station, 'Leaf station child grant', case)
    return cases


def invalid_selections(station):
    """Selections the validator must refuse, each with the substring its error names."""
    chain = set(CHAINS[station].split())
    invalid = [('unknown_step', ('steps/99-UNKNOWN.md',), (), 'unknown or repeated exclusion')]
    invalid.extend((f'without_core_{step.lower()}', exclusions_for(station, chain - {step}), (),
                    'excluded a core step') for step in sorted(CORE[station]))
    if 'CHALLENGE' in chain:
        invalid.extend((f'without_{step.lower()}', exclusions_for(station, chain - {step}), (),
                        'selected together') for step in ('CHALLENGE', 'RESOLVE'))
    grant = (('max_depth', 1), ('max_children', 1), ('max_descendants', 1))
    if optional_manage(station):
        invalid.append(('manage_without_integrate', exclusions_for(station, chain - {'INTEGRATE'}), (),
                        'MANAGE requires INTEGRATE'))
        invalid.append(('child_grant_without_manage', exclusions_for(station, chain - {'MANAGE'}), grant,
                        'child grant without MANAGE'))
    elif 'MANAGE' in chain:
        # Admiral's core MANAGE is already covered by its core-exclusion case.
        invalid.append(('child_grant_without_intake', exclusions_for(station, chain - {'INTEGRATE'}), grant,
                        'child grant without intake'))
    if 'MANAGE' in chain:
        invalid.append(('one_iteration_with_grant', (), (*grant, ('max_iters', 1)),
                        'one-iteration node cannot take a child grant'))
    return invalid


def assert_refused(station, invalid):
    """Every invalid selection raises the named ValueError; an acceptance is a defect."""
    refused = []
    for label, excludes, node_options, message in invalid:
        try:
            validate_selection(station, excludes, node_options)
        except ValueError as error:
            assert message in str(error), (station, label, str(error))
            refused.append({'case': f'{station}_{label}', 'exclude': list(excludes),
                            'node_options': dict(node_options), 'validator_rejected': str(error)})
        else:
            raise AssertionError((station, 'Invalid selection accepted', label, excludes, node_options))
    return refused


def expected_frontmatter(station, step_name, case):
    front = {'requires_approval': 'false'}
    if station == 'librarian':
        front['effort'] = 'high'
    pinned = station != 'surveyor' and (
        step_name == 'PLAN' or (station == 'crew' and step_name == 'ADVANCE')
        or (station in ('admiral', 'crew', 'scout') and step_name == 'CHALLENGE')
    )
    if pinned:
        # Fable on PLAN, Opus 5.5 on crew ADVANCE and the research CHALLENGE, every pin at max.
        front.update(agent='claude',
                     model='claude-fable-5-1' if step_name == 'PLAN' else 'claude-opus-5-5',
                     effort='max')
    if station in ('shipwright', 'engineer') and step_name == 'CHALLENGE':
        front['detached'] = 'true'
    if station in MAIN and station != 'surveyor' and step_name == MAIN[station]:
        front['detached'] = 'true'
    if step_name in WORK_STEPS[station]:
        front['timeout'] = case.work_timeout
    return front


def assert_frontmatter_text(text, expected, identity):
    """Reject duplicate, ignored, quoted or reordered route scalars before parsing."""
    match = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    assert match is not None, (identity, 'Missing initial frontmatter')
    lines = [f'{key}: {value}' for key, value in expected.items()]
    assert match.group(1).splitlines() == lines, (identity, 'Noncanonical frontmatter', match.group(1), lines)


def assert_librarian_readme(readme):
    """The leaf workflow documents the exact deployable chain and effort split."""
    rows = [[cell.strip() for cell in line.strip().strip('|').split('|')]
            for line in readme.splitlines() if line.startswith('|')]
    expected = [['Step', 'Runs as', 'Ceiling', 'Module', 'Keep when', 'Exclude'], ['---'] * 6]
    for filename in filenames('librarian'):
        step_name = names([filename])[0]
        ceiling = 'work_timeout' if step_name in WORK_STEPS['librarian'] else 'node'
        expected.append([f'`steps/{filename}`', 'Astra high, node session', ceiling, 'core', 'always', ''])
    assert rows == expected, ('librarian', 'README step table differs', rows, expected)
    for heading in ('Steps', 'Routing', 'Recipes'):
        assert readme.count(f'\n## {heading}\n') == 1, ('librarian', 'Missing or repeated README section', heading)
    return {'station': 'librarian', 'readme_step_rows': rows[2:]}


GUIDANCE_LABELS = ('Buys', 'Keep when', 'Drop when', 'Price')


def keep_when_cells(readme, station):
    rows = [[cell.strip() for cell in line.strip().strip('|').split('|')]
            for line in readme.splitlines() if line.startswith('| `steps/')]
    cells = {row[0].strip('`'): row[4] for row in rows}
    assert list(cells) == ['steps/' + f for f in filenames(station)], (station, 'README step table rows', list(cells))
    return cells


def assert_step_guidance(station, readme, commissioning):
    """One entry per step in chain order; an optional step's Keep when equals its table cell."""
    assert readme.count('\n## Step guidance\n') == 1, (station, 'Missing or repeated Step guidance')
    section = re.search(r'^## Step guidance[ \t]*\n(.*?)(?=^## |\Z)', readme, re.M | re.S).group(1)
    parts = re.split(r'^\*\*`(steps/\d{2}-[A-Z_]+\.md)`\*\*[ \t]*\n', section, flags=re.M)
    entries = dict(zip(parts[1::2], parts[2::2]))
    assert list(entries) == ['steps/' + f for f in filenames(station)], (station, 'Step guidance entries', list(entries))
    cells = keep_when_cells(readme, station)
    table = {(row[0], row[1]): row[3] for row in (
        [cell.strip() for cell in line.strip().strip('|').split('|')]
        for line in commissioning.splitlines() if line.startswith('| '))
        if len(row) == 5 and row[1] == station}
    for path, body in entries.items():
        step_name = names([Path(path).name])[0]
        if step_name in CORE[station]:
            assert body.lstrip().startswith('Core'), (station, path, 'Core entry must begin with Core')
            continue
        lines = [line for line in body.splitlines() if line.startswith('- **')]
        labels = [re.match(r'- \*\*([^*]+):\*\*', line).group(1) for line in lines]
        assert tuple(labels) == GUIDANCE_LABELS, (station, path, labels)
        keep = re.sub(r'^- \*\*Keep when:\*\*\s*', '', lines[1])
        continued = body.split(lines[1], 1)[1].split('\n- **', 1)[0]
        keep = ' '.join((keep + ' ' + continued).split())
        assert keep == cells[path], (station, path, 'Keep when differs from table cell', keep, cells[path])
        assert table.get((step_name, station)) == cells[path], (
            station, path, 'commissioning module table differs from README cell', table.get((step_name, station)))
        assert len(body.split()) <= 70, (station, path, 'Step guidance entry over seventy words')
    return {'station': station, 'step_guidance_entries': list(entries)}


def reject_agent_call(*args, **kwargs):
    raise AssertionError('Dormant validation must never start a loop or call an agent.')


def reading_paths(charter):
    """Extract named Markdown inputs, including conditional reads, from Reading."""
    sections = re.findall(r'^## Reading[ \t]*\n(.*?)(?=^##[ \t]+|\Z)', charter, re.M | re.S)
    assert len(sections) == 1, 'Expected one charter Reading section.'
    paths = sorted({token for token in re.findall(r'`([^`\n]+)`', sections[0])
                    if token.endswith('.md')})
    assert paths, 'Reading section names no Markdown input files.'
    for relative in paths:
        path = Path(relative)
        assert not path.is_absolute() and '..' not in path.parts, ('Nonlocal Reading input', relative)
    return paths


def assert_reading_inputs(node, captured):
    """Check rendered names and bytes, without asserting that any agent read them."""
    paths = reading_paths((node.node_dir / 'NODE.md').read_text())
    for relative in paths:
        document = node.worktree / relative
        assert document.is_file(), ('Named Reading input missing', relative)
        assert document.resolve().is_relative_to(node.worktree), ('Reading input escapes worktree', relative)
        assert relative in captured, ('Reading input missing from source snapshot', relative)
        assert file_record(document) == captured[relative], ('Reading input bytes changed', relative)
    return paths


def assert_shared_station_inputs(station_root):
    """Keep common research behavior identical despite shifted crew filenames."""
    research = ('admiral', 'scout', 'crew')
    ordinary = (*research, 'engineer', 'shipwright')
    charters = {station: (station_root / station / 'NODE.md').read_bytes().decode() for station in ordinary}
    checks = []
    for section, stations in (('Context', research), ('Reading', research), ('Rules', ordinary)):
        contents = {}
        for station in stations:
            matches = re.findall(rf'^## {section}[ \t]*\n(.*?)(?=^##[ \t]+|\Z)',
                                 charters[station], re.M | re.S)
            assert len(matches) == 1, (station, 'Expected one charter section', section)
            contents[station] = matches[0]
        assert len(set(contents.values())) == 1, ('Shared charter section differs', section, stations)
        checks.append({'section': section, 'stations': list(stations),
                       'sha256': hashlib.sha256(contents[stations[0]].encode()).hexdigest()})
    for step_name in ('PREPARE', 'MANAGE', 'INTEGRATE', 'CHALLENGE', 'RESOLVE', 'COMMIT'):
        contents = {}
        for station in research:
            filename = next(filename for filename in filenames(station) if names([filename])[0] == step_name)
            contents[station] = (station_root / station / 'steps' / filename).read_bytes()
        assert len(set(contents.values())) == 1, ('Shared research step differs', step_name, research)
        checks.append({'step': step_name, 'stations': list(research),
                       'sha256': hashlib.sha256(contents[research[0]]).hexdigest()})
    return checks


def isolate_environment():
    """Prevent ambient Git or Fractal selectors redirecting fixture mutations."""
    for key in tuple(os.environ):
        if key.startswith('GIT_') or key in (
            '_NODE', 'NODE_DIR', 'NODE_BRANCH', 'RUN_ID', 'ITER_ID', 'STEP_ID', 'ITER',
            'MAX_DEPTH', 'MAX_CHILDREN', 'MAX_COST', 'FRACTAL_HEADLESS', 'TMUX',
        ):
            os.environ.pop(key, None)
    os.environ['OFFLINE_MODE'] = 'true'
    # Read-only source status must not refresh its index's cached stat data.
    os.environ['GIT_OPTIONAL_LOCKS'] = '0'


def write_command_recorder(binary, directory, commands):
    """Record shell calls; uv probes imports with Fractal Python but installs nothing."""
    recorder = directory / 'record-command.py'
    recorder.write_text('''import importlib.machinery
import json
import os
from pathlib import Path
import sys
import sysconfig

command = sys.argv[1]
arguments = sys.argv[2:]
worktree = Path(os.environ['VALIDATOR_WORKTREE'])
project_selectors = ''' + repr(PROJECT_SELECTORS) + '''
preserved = json.loads(os.environ['VALIDATOR_EXPECTED_ENVIRONMENT'])
record = {'command': command, 'argv': arguments, 'cwd': os.getcwd(),
          'pythonpath': os.environ.get('PYTHONPATH', ''),
          'project_selectors_present': [key for key in project_selectors if key in os.environ],
          'preserved_environment': {key: os.environ.get(key) == value for key, value in preserved.items()},
          'python_executable': sys.executable, 'sys_prefix': sys.prefix}
try:
    if command == 'git':
        if arguments == ['rev-parse', '--show-toplevel']:
            print(worktree)
        else:
            assert arguments == ['lfs', 'version'], arguments
    elif command == 'uv':
        # Inspect the fresh search path even if site startup already imported typing.
        typing_spec = importlib.machinery.PathFinder.find_spec('typing', sys.path)
        stdlib_typing = (Path(sysconfig.get_path('stdlib')) / 'typing.py').resolve()
        assert typing_spec is not None and Path(typing_spec.origin).resolve() == stdlib_typing
        import tools
        import typing
        assert Path(tools.__file__).resolve() == worktree / 'tools/__init__.py', tools.__file__
        assert Path(typing.__file__).resolve() == stdlib_typing, typing.__file__
        record.update(tools_module=tools.__file__, typing_module=typing.__file__,
                      typing_search_origin=typing_spec.origin)
        sentinel_spec = importlib.machinery.PathFinder.find_spec('validator_path_sentinel', sys.path)
        record['external_module_visible'] = sentinel_spec is not None
    else:
        assert command == 'lake' and arguments == ['exe', 'cache', 'get'], (command, arguments)
finally:
    with open(os.environ['VALIDATOR_COMMAND_RECORD'], 'a') as stream:
        stream.write(json.dumps(record) + '\\n')
status = int(os.environ.get('VALIDATOR_' + command.upper() + '_STATUS', '0'))
if command == 'git' and arguments == ['lfs', 'version']:
    status = int(os.environ.get('VALIDATOR_LFS_STATUS', '0'))
target = os.environ.get('VALIDATOR_UV_FAIL_TARGET')
if command == 'uv' and target and target not in arguments:
    status = 0
sys.exit(status)
''')
    for command in commands:
        executable = binary / command
        executable.write_text('#!/bin/sh\nexec ' + shlex.quote(sys.executable) + ' -B '
                              + shlex.quote(str(recorder)) + ' ' + command + ' "$@"\n')
        executable.chmod(0o755)


def make_pythonpath_sentinel(directory):
    sentinel = directory / 'existing-pythonpath'
    sentinel.mkdir()
    (sentinel / 'validator_path_sentinel.py').write_text('VALUE = "must be excluded"\n')
    (sentinel / 'tools').mkdir()
    (sentinel / 'tools/__init__.py').write_text('raise AssertionError("Wrong tools import from inherited path")\n')
    (sentinel / 'tools/typing.py').write_text('raise AssertionError("Inherited tools shadows stdlib typing")\n')
    return sentinel


def script_test_environment(env, sentinel=None):
    """Supply controlled project poison and nonsecret preservation markers."""
    env = {**env, **PRESERVED_MARKERS}
    for key in (*PROJECT_SELECTORS, 'PYTHONPATH'):
        env.pop(key, None)
    if sentinel:
        env.update(VIRTUAL_ENV=str(sentinel / '.venv'), UV_PROJECT=str(sentinel),
                   UV_PROJECT_ENVIRONMENT=str(sentinel / '.venv'), UV_WORKING_DIR=str(sentinel),
                   UV_NO_PROJECT='1', PYTHONPATH=os.pathsep.join((str(sentinel / 'tools'), str(sentinel))))
    # Compare inherited special paths in memory; retain only pass/fail booleans.
    preserved = {key: env.get(key) for key in (*PRESERVED_MARKERS, 'HOME', 'CODEX_HOME', 'PATH')}
    env['VALIDATOR_EXPECTED_ENVIRONMENT'] = json.dumps(preserved)
    return env


def assert_recorded_environment(record, worktree):
    assert record['pythonpath'] == str(worktree), (record, worktree)
    assert record['project_selectors_present'] == [], record
    assert all(record['preserved_environment'].values()), record
    assert Path(record['python_executable']).resolve() == Path(sys.executable).resolve(), record
    if record['command'] == 'uv':
        assert Path(record['tools_module']).resolve() == worktree / 'tools/__init__.py', record
        assert record['external_module_visible'] is False, record


def assert_hook_commands(node, output):
    """Execute actual hooks with inert uv, checking isolation and exit propagation."""
    binary = output / 'hook-bin'
    binary.mkdir()
    for name in ('bash', 'dirname', 'git'):
        executable = shutil.which(name)
        assert executable, f'{name} is required for hook validation'
        (binary / name).symlink_to(executable)
    write_command_recorder(binary, output, ('uv',))
    sentinel = make_pythonpath_sentinel(output)
    log = output / 'hook-invocations.jsonl'
    env = {**os.environ, 'VALIDATOR_COMMAND_RECORD': str(log),
           'VALIDATOR_WORKTREE': str(node.worktree),
           'PATH': str(binary)}
    gate = ['run', '--no-sync', 'collatz', 'gate', '--path', '.']
    expected = {
        'lint.sh': [[*gate, '--lean-if-changed', '--strict']],
        'validate.sh': [[*gate, '--lean', '--strict']],
        'test.sh': [[*gate, '--lean-if-changed', '--strict']],
    }
    records = []
    cases = (
        ('clean_environment', None, 0, ''),
        ('poisoned_environment', sentinel, 0, ''),
        ('gate_failure', sentinel, 29, 'gate'),
        ('scoped_selection', sentinel, 0, ''),
    )
    for label, inherited, status, target in cases:
        case_env = script_test_environment({**env, 'VALIDATOR_UV_STATUS': str(status),
                                            'VALIDATOR_UV_FAIL_TARGET': target}, inherited)
        for hook, commands in expected.items():
            extra = ['--no-precommit'] if label == 'scoped_selection' else []
            selected = [*commands[:-1], [*commands[-1], *extra]]
            result = run(['bash', str(node.node_dir / 'scripts' / hook), *extra],
                         cwd=node.worktree / 'tools/core', env=case_env, check=False)
            assert result.returncode == status, (label, hook, result)
            calls = [json.loads(line) for line in log.read_text().splitlines()]
            count = next(index + 1 for index, argv in enumerate(selected) if target in argv) if status else len(selected)
            expected_calls = selected[:count]
            new_calls = calls[len(records):]
            assert len(new_calls) == len(expected_calls), (label, hook, calls)
            for record, argv in zip(new_calls, expected_calls):
                assert record['command'] == 'uv' and record['argv'] == argv, (hook, record)
                assert record['cwd'] == str(node.worktree), record
                assert_recorded_environment(record, node.worktree)
                records.append({**record, 'case': label, 'hook': hook, 'exit_code': result.returncode})
    return records


def assert_setup_commands(node, station, output, steps, *, cache_matrix=False):
    """Run deployed setup in controlled cache directories and executable PATHs."""
    root = output / 'setup-cases'
    root.mkdir()
    shell = shutil.which('bash')
    assert shell, 'bash is required for setup validation'
    explicit_agents = sorted({step.agent for step in steps if step.agent})
    assert set(explicit_agents) <= {'claude'}, explicit_agents
    fetches = station in ('admiral', 'shipwright')
    variants = [('without_claude', 'modern', False, 0, 0, False),
                ('poisoned_environment', 'modern', True, 0, 0, True)]
    if cache_matrix:
        variants.extend((f'cache_{cache}', cache, True, 0, 0, False)
                        for cache in ('absent', 'source_only', 'modern', 'legacy'))
        variants.append(('sync_failure', 'source_only', True, 0, 31, True))
        if fetches:
            variants.append(('fetch_failure', 'source_only', True, 23, 0, True))
        if station == 'librarian':
            variants.append(('lfs_unavailable', 'modern', True, 0, 0, True))
    records = []
    for label, cache, claude_available, lake_status, sync_status, poison_environment in variants:
        case = root / label
        case.mkdir()
        binary = case / 'bin'
        binary.mkdir()
        worktree = case / 'worktree'
        (worktree / 'lean').mkdir(parents=True)
        for original in import_inputs(node.worktree):
            target = worktree / original.relative_to(node.worktree)
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(original, target)
            assert file_record(target) == file_record(original), target
        sentinel = make_pythonpath_sentinel(case) if poison_environment else None
        # Keep real PATH out: installed Claude must not mask a missing binary.
        for name in ('dirname', 'grep', 'awk', 'sort'):
            command = shutil.which(name)
            assert command, f'{name} is required for setup validation'
            (binary / name).symlink_to(command)
        for name in (['claude'] if claude_available else []):
            stub = binary / name
            stub.write_text('#!/bin/sh\necho "Unexpected dependency execution" >&2\nexit 98\n')
            stub.chmod(0o755)
        log = case / 'commands.jsonl'
        write_command_recorder(binary, case, ('git', 'uv', 'lake'))
        mathlib = worktree / 'lean/.lake/packages/mathlib'
        if cache != 'absent':
            mathlib.mkdir(parents=True)
        if cache in ('modern', 'legacy'):
            marker = mathlib / ('.lake/build/lib/lean/Mathlib.olean' if cache == 'modern'
                                else '.lake/build/lib/Mathlib.olean')
            marker.parent.mkdir(parents=True)
            marker.write_text('Fixture marker; not a compiled Lean artifact.\n')
        env = {**os.environ, 'PATH': str(binary), 'VALIDATOR_COMMAND_RECORD': str(log),
               'VALIDATOR_WORKTREE': str(worktree), 'VALIDATOR_UV_STATUS': str(sync_status),
               'VALIDATOR_LAKE_STATUS': str(lake_status),
               'VALIDATOR_LFS_STATUS': str(int(label == 'lfs_unavailable'))}
        env = script_test_environment(env, sentinel)
        result = run([shell, str(node.node_dir / 'scripts/setup.sh')],
                     cwd=worktree / 'tools/core', env=env, check=False)
        calls = [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []
        (case / 'stdout.txt').write_text(result.stdout)
        (case / 'stderr.txt').write_text(result.stderr)
        missing_claude = 'claude' in explicit_agents and not claude_available
        cold = cache in ('absent', 'source_only')
        git_calls = [call for call in calls if call['command'] == 'git']
        uv_calls = [call for call in calls if call['command'] == 'uv']
        lake_calls = [call for call in calls if call['command'] == 'lake']
        assert len(git_calls) == (2 if station == 'librarian' else 1), (station, label, calls)
        assert git_calls[0]['argv'] == ['rev-parse', '--show-toplevel'], git_calls
        assert git_calls[0]['cwd'] == str(worktree / 'tools/core'), git_calls
        if station == 'librarian':
            assert git_calls[1]['argv'] == ['lfs', 'version'], git_calls
            assert git_calls[1]['cwd'] == str(worktree), git_calls
            assert_recorded_environment(git_calls[1], worktree)
            assert ('Git LFS unavailable' in result.stderr) == (label == 'lfs_unavailable'), result
        if missing_claude:
            assert result.returncode != 0 and 'Missing step agent: claude' in result.stderr, (station, label, result)
            assert not uv_calls and not lake_calls, (station, label, calls)
        else:
            assert len(uv_calls) == 1, (station, label, calls)
            assert uv_calls[0]['argv'] == ['sync', '--group', 'test', '--group', 'lint', '--group', 'type'], uv_calls
            assert uv_calls[0]['cwd'] == str(worktree), uv_calls
            assert_recorded_environment(uv_calls[0], worktree)
            if sync_status:
                assert result.returncode == sync_status and not lake_calls, (station, label, result, calls)
                assert 'cold' not in result.stderr, (station, label, result.stderr)
            else:
                assert result.returncode == (lake_status if cold and fetches else 0), (station, label, result)
                assert len(lake_calls) == int(cold and fetches), (station, label, calls)
                for call in lake_calls:
                    assert call['argv'] == ['exe', 'cache', 'get'] and call['cwd'] == str(worktree / 'lean'), call
                    assert_recorded_environment(call, worktree)
                assert ('cold' in result.stderr) == cold, (station, label, result.stderr)
        expected_order = ['git'] * len(git_calls) + ([] if missing_claude else ['uv']) + ['lake'] * len(lake_calls)
        assert [call['command'] for call in calls] == expected_order, (station, label, calls)
        entry = {'case': label, 'cache_layout': cache, 'claude_available': claude_available,
                 'explicit_step_agents': explicit_agents, 'exit_code': result.returncode,
                 'inherited_project_environment_poisoned': sentinel is not None,
                 'command_calls': calls, 'uv_calls': uv_calls, 'lake_calls': lake_calls,
                 'stderr': result.stderr}
        (case / 'receipt.json').write_text(json.dumps(entry, indent=2) + '\n')
        records.append(entry)
    return records


def check_source(source, receipt=None):
    """Check source rendering, recipes, and inert hooks without Git writes or models."""
    from jinja2 import Environment, StrictUndefined, UndefinedError

    environment = Environment(undefined=StrictUndefined, keep_trailing_newline=True)
    before = source_inventory(source)
    before_index = index_digest(source)
    stations = source / 'campaign/stations'
    assert sorted(path.name for path in stations.iterdir() if path.is_dir()) == sorted(CHAINS)
    checks = {'shared': assert_shared_station_inputs(stations), 'stations': []}
    commissioning = (source / 'campaign/guides/commissioning.md').read_text()
    with tempfile.TemporaryDirectory(prefix='collatz-station-source-check-') as temporary:
        output = Path(temporary).resolve()
        for station in sorted(CHAINS):
            directory = stations / station
            assert sorted(path.name for path in (directory / 'steps').glob('*.md')) == filenames(station)
            assert json.loads((directory / 'config.json').read_text()) == NODE_CONFIG
            codex = {**CODEX_CONFIG}
            claude = {**CLAUDE_CONFIG}
            if station == 'surveyor':
                codex['tools'] = {'web_search': False}
                claude['permissions'] = {**CLAUDE_CONFIG['permissions'], 'deny': SURVEYOR_CLAUDE_DENY}
            assert tomllib.loads((directory / 'agents/codex/config.toml').read_text()) == codex
            assert json.loads((directory / 'agents/claude/settings.json').read_text()) == claude
            assert tomllib.loads((directory / '_template.toml').read_text()) == {'values': {'work_timeout': '6h'}}
            readme = (directory / 'README.md').read_text()
            if station == 'librarian':
                assert_librarian_readme(readme)
            charter = (directory / 'NODE.md').read_text()
            for relative in reading_paths(charter):
                assert (source / relative).is_file(), (station, relative)
            values = {'commission': COMMISSION, 'work_timeout': '20m'}
            if station == 'surveyor':
                values['pin'] = '1' * 40
            rendered = environment.from_string(charter).render(**values)
            assert COMMISSION in re.sub(r'^> ?', '', rendered, flags=re.M)
            for missing in ('commission', 'pin') if station == 'surveyor' else ('commission',):
                try:
                    environment.from_string(charter).render(**{key: value for key, value in values.items()
                                                              if key != missing})
                except UndefinedError:
                    pass
                else:
                    raise AssertionError((station, 'Missing input rendered', missing))
            cases = cases_for(station, readme)
            steps = []
            for filename in filenames(station):
                text = (directory / 'steps' / filename).read_text()
                step_name = names([filename])[0]
                assert_frontmatter_text(text, expected_frontmatter(
                    station, step_name, Case('source', work_timeout='{{ work_timeout }}')), filename)
                for case in cases:
                    if 'steps/' + filename not in case.excludes:
                        result = environment.from_string(text).render(work_timeout=case.work_timeout)
                        assert_frontmatter_text(result, expected_frontmatter(station, step_name, case), filename)
                steps.append(SimpleNamespace(agent='claude' if '\nagent: claude\n' in text else None))
            refused = assert_refused(station, invalid_selections(station))
            refused.extend(assert_recipes_refused(station))
            ceilings = [recipe_ceiling(station, case) for case in cases if case.label.startswith('recipe_')]
            guidance = None
            if 'MANAGE' in CHAINS[station].split():
                guidance = assert_step_guidance(station, readme, commissioning)
            for path in (directory / 'scripts').glob('*.sh'):
                run(['bash', '-n', str(path)], cwd=source)
                assert path.stat().st_mode & 0o111, ('Script not executable', path)
            node = SimpleNamespace(worktree=source, node_dir=directory)
            station_output = output / station
            station_output.mkdir()
            hooks = assert_hook_commands(node, station_output)
            setup = assert_setup_commands(node, station, station_output, steps, cache_matrix=True)
            checks['stations'].append({'station': station, 'recipe_and_route_cases': len(cases),
                                       'negative_selections': refused, 'recipe_ceilings': ceilings,
                                       'step_guidance': guidance, 'hooks': hooks, 'setup': setup})
    assert source_inventory(source) == before, 'Source changed during bounded checks.'
    assert index_digest(source) == before_index, 'Source index changed during bounded checks.'
    checks.update(status='passed', scope='Bounded source rendering and inert hook fixtures',
                  source_inventory=before, index_sha256=before_index,
                  limits=['No Fractal initialization or dispatch; no Git writes.',
                          'No provider, live task, mathematical job, native gate, or Lean execution.'])
    if receipt:
        with receipt.open('x') as stream:
            json.dump(checks, stream, indent=2)
            stream.write('\n')
    summary = {
        'status': checks['status'], 'scope': checks['scope'],
        'source_inventory_sha256': json_digest(before), 'index_sha256': before_index,
        'stations': [
            {'station': entry['station'], 'recipe_and_route_cases': entry['recipe_and_route_cases'],
             'negative_selections': len(entry['negative_selections']),
             'hook_calls': len(entry['hooks']), 'setup_cases': len(entry['setup'])}
            for entry in checks['stations']
        ],
        'receipt': str(receipt) if receipt else None, 'limits': checks['limits'],
    }
    print(json.dumps(summary, indent=2))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', type=Path, required=True, help='Source checkout; never modified.')
    parser.add_argument('--output', type=Path, help='External parent for retained runs.')
    parser.add_argument('--runtime-root', type=Path,
                        help='External parent for disposable runtime; defaults to the system temp directory.')
    parser.add_argument('--fractal-source', type=Path,
                        help='Optional explicit Fractal source checkout; otherwise use installed Fractal.')
    parser.add_argument('--check-source', action='store_true',
                        help='Bounded source/render/hook checks only; no Git writes or Fractal calls.')
    parser.add_argument('--receipt', type=Path,
                        help='New external JSON file for --check-source results; never overwritten.')
    args = parser.parse_args()
    isolate_environment()
    source = args.repo.resolve()
    if sys.flags.optimize:
        parser.error('Run without -O: validation assertions must remain enabled.')
    if args.check_source:
        if args.output or args.runtime_root or args.fractal_source:
            parser.error('--check-source takes only --repo')
        receipt = args.receipt.absolute() if args.receipt else None
        if receipt:
            if receipt.exists() or receipt.is_symlink():
                parser.error('--receipt must be a new file')
            if receipt.resolve().is_relative_to(source):
                parser.error('--receipt must be outside --repo')
            if not receipt.parent.is_dir():
                parser.error('--receipt parent must already exist')
        check_source(source, receipt)
        return
    if args.receipt:
        parser.error('--receipt is only supported with --check-source')
    if args.output is None:
        parser.error('--output is required for full dormant deployment checks')
    output = args.output.resolve()
    if output == source or output.is_relative_to(source):
        parser.error('--output must be outside --repo')
    if not (source / 'campaign/stations').is_dir():
        parser.error('--repo must contain campaign/stations')
    if sys.flags.optimize:
        parser.error('Run without -O: validation assertions must remain enabled.')
    runtime_hint = args.runtime_root
    if runtime_hint is None:
        # Validate an ambient temp location before tempfile probes it by writing.
        runtime_hint = next((Path(os.environ[key]) for key in ('TMPDIR', 'TEMP', 'TMP')
                             if os.environ.get(key)), None)
    runtime_parent = (runtime_hint or Path(tempfile.gettempdir())).resolve()
    if runtime_parent == source or runtime_parent.is_relative_to(source):
        parser.error('--runtime-root must be outside --repo')
    output.mkdir(parents=True, exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix='station-validation-', dir=output))
    runtime_parent.mkdir(parents=True, exist_ok=True)
    runtime = Path(tempfile.mkdtemp(prefix='station-validation-runtime-', dir=runtime_parent))
    sys.dont_write_bytecode = True
    if args.fractal_source:
        sys.path.insert(0, str(args.fractal_source.resolve()))
    import fractal
    from fractal.core import pricing, template
    from fractal.core.agent import Agent
    from fractal.core.config import parse_reserve_budget
    from fractal.core.loop import Loop, StepResult
    from fractal.core.node import Node
    from fractal.util import parse_duration_seconds
    import tomli_w

    module_path = Path(fractal.__file__).resolve()
    if args.fractal_source:
        assert module_path.is_relative_to(args.fractal_source.resolve())
    temp = runtime / 'tmp'
    temp.mkdir()
    os.environ['TMPDIR'] = str(temp)
    tempfile.tempdir = str(temp)
    # No installed model executable is needed, and accidental execution fails.
    binaries = runtime / 'nonexecuting-agents'
    binaries.mkdir()
    for name in ('codex', 'claude'):
        stub = binaries / name
        stub.write_text('#!/bin/sh\necho "Model execution forbidden in dormant validator" >&2\nexit 97\n')
        stub.chmod(0o755)
    os.environ['PATH'] = os.pathsep.join((str(binaries), str(Path(sys.executable).parent),
                                        os.environ.get('PATH', '')))
    fixture = runtime / 'fixture'
    fixture.mkdir()
    durable_inputs = work / 'source-inputs'
    durable_inputs.mkdir()
    before = source_inventory(source)
    before_index = index_digest(source)
    receipt = {
        'schema': 1, 'status': 'running', 'scope': 'Dormant station deployment and dispatch',
        'started_utc': datetime.now(timezone.utc).isoformat(),
        'source': str(source), 'source_head': run(['git', 'rev-parse', 'HEAD'], cwd=source).stdout.strip(),
        'runtime_directory': str(runtime), 'source_input_copy': str(durable_inputs),
        'source_head_tree': run(['git', 'rev-parse', 'HEAD^{tree}'], cwd=source).stdout.strip(),
        'source_status': run(['git', 'status', '--porcelain'], cwd=source).stdout,
        'source_index_sha256_before': before_index,
        'source_files': before, 'source_inventory_sha256': json_digest(before),
        'validator_sha256': digest(Path(__file__)),
        'fractal_module': str(module_path), 'python': sys.version, 'python_executable': sys.executable,
        'dependencies': {},
        'fractal_consumer_hashes': {}, 'checks': [], 'deployments': [],
        'limits': [
            'No live provider, model availability, auth, or model behavior tested; cost-capped Codex recipes read the local pricing cache recorded in dependencies.',
            'No mathematical correctness, tier, or independent verification established.',
            'No corpus battery or dependency installation runs: hook/setup shell flow uses recording uv, git, and lake stubs.',
            'Fresh import probes use the accepted Fractal Python and captured flat tools package, not a uv-managed Collatz environment.',
            'Hook/setup project subprocesses require exact worktree PYTHONPATH and five absent project selectors; unrelated environment preservation is checked with nonsecret markers.',
            'Setup uses controlled PATHs and cache-marker fixtures, not real dependencies or usable compiled caches.',
            'Setup checks explicit step agents; whole-node Fable Surveyor binary availability belongs to owner preflight.',
            'Documented recipes and named extra interactions are tested, not arbitrary subsets.',
            'Literal recipe flags reach dormant init; named task/input/resource placeholders are recorded substitutions.',
            'CHALLENGE/RESOLVE pairing, the MANAGE/INTEGRATE child-grant rules, the one-iteration recipe rule and the printed ceiling-sum check are station-validator preflight checks, not Fractal runtime restrictions.',
            'Librarian high-effort pins and separate max Surveyor dispatch are checked; source-fidelity commissioning and independence require human review.',
            'Step timeout replacement is dispatched; run/iteration deadlines and monetary enforcement need real-loop tests.',
            'Reading input bytes are available; reading compliance and pruning duties need review.',
            'Session continuity, separation and reset require separate real-loop tests; dispatch capture does not resume sessions.',
            'Pin validation is not filesystem isolation, nor validation of a free-form commission.',
            'Input inventory covers stations, guidance, and flat-package import inputs, not a whole-corpus candidate acceptance.',
        ],
    }
    package = module_path.parent
    for distribution, module in (('plasma-fractal', 'fractal'), ('plasma-wiki', 'wiki'),
                                 ('Jinja2', 'jinja2'), ('tomli-w', 'tomli_w'), ('typer', 'typer')):
        try:
            version = metadata.version(distribution)
        except metadata.PackageNotFoundError:
            version = None
        spec = util.find_spec(module)
        receipt['dependencies'][distribution] = {
            'version': version, 'module': spec.origin if spec else None,
        }
    # Codex steps under a cost cap consult fractal.core.pricing before dispatch, so a
    # missing model rate fails a capped recipe here without any provider involved.
    pricing_cache = Path(pricing._PRICING_CACHE).expanduser()
    receipt['dependencies']['pricing_cache'] = {
        'path': str(pricing_cache), 'sha256': digest(pricing_cache) if pricing_cache.is_file() else None,
    }
    receipt['wiki_executable'] = shutil.which('wiki')
    uv_executable = shutil.which('uv')
    receipt['dependencies']['uv'] = {
        'executable': uv_executable,
        'version': run([uv_executable, '--version'], cwd=source).stdout.strip() if uv_executable else None,
    }
    for relative in ('core/template.py', 'core/render.py', 'core/node.py', 'core/loop.py',
                     'core/agent.py', 'core/pricing.py', 'impl/codex.py', 'impl/claude.py', '_scripts/init.sh'):
        receipt['fractal_consumer_hashes'][relative] = digest(package / relative)
    fractal_git = run(['git', 'rev-parse', 'HEAD'], cwd=package, check=False)
    if fractal_git.returncode == 0:
        receipt['fractal_head'] = fractal_git.stdout.strip()
        receipt['fractal_status'] = run(['git', 'status', '--porcelain'], cwd=package).stdout
    receipt_path = work / 'receipt.json'

    def save_receipt():
        receipt_path.write_text(json.dumps(receipt, indent=2) + '\n')

    save_receipt()
    try:
        for relative in before:
            target = fixture / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source / relative, target, follow_symlinks=False)
            durable_target = durable_inputs / relative
            durable_target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(source / relative, durable_target, follow_symlinks=False)
        assert source_inventory(source) == before, 'Source changed while snapshotting; retry after handoff.'
        assert source_inventory(fixture) == before
        assert (fixture / 'CLAUDE.md').is_symlink()
        assert (fixture / 'CLAUDE.md').resolve() == fixture / 'AGENTS.md'
        run(['git', 'init', '-b', 'validation'], cwd=fixture)
        run(['git', 'config', 'user.name', 'Station validator'], cwd=fixture)
        run(['git', 'config', 'user.email', 'station-validator@example.invalid'], cwd=fixture)
        hooks = work / 'empty-git-hooks'
        hooks.mkdir()
        run(['git', 'config', 'core.hooksPath', str(hooks)], cwd=fixture)
        (fixture / '.gitignore').write_text('/.worktrees/\n')
        (fixture / '.gitattributes').write_text('**/_index.md merge=wiki\n')
        (fixture / 'frozen-subject.txt').write_text('Frozen subject: version A.\n')
        run(['git', 'add', '--all'], cwd=fixture)
        run(['git', 'commit', '-m', 'Dormant station validation subject'], cwd=fixture)
        sha = run(['git', 'rev-parse', 'HEAD'], cwd=fixture).stdout.strip()
        receipt['fixture_commit'] = sha
        receipt['fixture_tree'] = run(['git', 'rev-parse', 'HEAD^{tree}'], cwd=fixture).stdout.strip()
        frozen_base = runtime / 'frozen-subject-base'
        run(['git', 'worktree', 'add', '-b', 'frozen_subject', str(frozen_base), sha], cwd=fixture)
        values = work / 'values.toml'
        values.write_text(tomli_w.dumps({'commission': COMMISSION, 'unused_probe': 'file-value'}))

        class CaptureLoop(Loop):
            """Use real discovery/dispatch, stopping before the provider process."""

            def _launch(self, step, prompt, *, agent, budget):
                budget_arg = budget if agent.enforces_budget else None
                invocation = agent.invocation(
                    prompt, model=self._step_model, effort=self._step_effort,
                    budget=budget_arg,
                    env=self._agent_env(self._step_label),
                )
                env = invocation.env or {}
                argv = invocation.argv
                assert argv[-1] == prompt
                assert COMMISSION in re.sub(r'^> ?', '', prompt, flags=re.M)
                assert 'requires_approval:' not in prompt
                assert env['NODE_DIR'] == str(self.node.node_dir)
                assert env['ITER_REF'] == sha
                assert env['STEP_DETACHED'] == str(self._step_detached).lower()
                assert env['STEP_MODEL'] == self._step_model
                assert env['STEP_TIMEOUT_SECONDS'] == str(self._step_timeout_effective)
                assert env['STEP_BUDGET'] == (f'{budget:.6g}' if budget is not None else '')
                for key in ('max_depth', 'max_children', 'max_descendants'):
                    assert env[key.upper()] == str(self.node.config.get(key)), (key, env[key.upper()])
                assert invocation.cwd == self.node.worktree
                if agent.name == 'codex':
                    assert argv[argv.index('-m') + 1] == self._step_model
                    assert f'model_reasoning_effort="{self._step_effort}"' in argv
                    assert env['CODEX_HOME'] == str(self.node.node_dir / '.codex')
                else:
                    assert argv[argv.index('--model') + 1] == self._step_model
                    assert argv[argv.index('--effort') + 1] == self._step_effort
                    assert argv[argv.index('--settings') + 1] == str(self.node.node_dir / '.claude/settings.json')
                    if budget_arg is not None:
                        assert float(argv[argv.index('--max-budget-usd') + 1]) == budget_arg
                    else:
                        assert '--max-budget-usd' not in argv
                assert agent.provider is None
                assert not any(key in arg for key in NATIVE_ONLY for arg in argv[:-1])
                self.captured = {
                    'step': step.path.name, 'agent': agent.name, 'provider': agent.provider,
                    'model': self._step_model, 'effort': self._step_effort,
                    'detached': self._step_detached,
                    'timeout_seconds': self._step_timeout_effective,
                    'computed_step_budget': budget, 'native_budget_argument': budget_arg,
                    'argv_without_prompt': list(argv[:-1]),
                    'prompt_sha256': hashlib.sha256(prompt.encode()).hexdigest(),
                }
                (self.output / (step.path.name + '.prompt')).write_text(prompt)
                return StepResult(status='completed')

        actual = sorted(p.name for p in (fixture / 'campaign/stations').iterdir() if p.is_dir())
        assert actual == sorted(CHAINS), actual
        receipt['checks'].append({'shared_station_inputs': assert_shared_station_inputs(fixture / 'campaign/stations')})
        with ExitStack() as stack:
            for owner, method in ((Agent, 'spawn'), (Agent, 'preflight'), (Node, 'start'), (Loop, 'run')):
                stack.enter_context(patch.object(owner, method, reject_agent_call))
            Node(fixture).init(user=True, agent='codex')
            parent = Node(fixture)
            parent.config.set('local', True)
            surveyors = []
            for station in sorted(CHAINS):
                station_path = f'campaign/stations/{station}'
                source_dir = fixture / station_path
                full = filenames(station)
                assert sorted(p.name for p in (source_dir / 'steps').glob('*.md')) == full
                readme = (source_dir / 'README.md').read_text()
                if station == 'librarian':
                    receipt['checks'].append(assert_librarian_readme(readme))
                if 'MANAGE' in CHAINS[station].split():
                    receipt['checks'].append(assert_step_guidance(
                        station, readme, (fixture / 'campaign/guides/commissioning.md').read_text()))
                for filename in full:
                    step_name = names([filename])[0]
                    front = expected_frontmatter(station, step_name, Case('source', work_timeout='{{ work_timeout }}'))
                    assert_frontmatter_text((source_dir / 'steps' / filename).read_text(), front,
                                            f'{station}/steps/{filename}')
                receipt['checks'].extend(assert_refused(station, invalid_selections(station)))
                receipt['checks'].extend(assert_recipes_refused(station))
                receipt['checks'].append({'station': station, 'recipe_ceilings': [
                    recipe_ceiling(station, case) for case in documented_recipes(station, readme)]})
                assert json.loads((source_dir / 'config.json').read_text()) == NODE_CONFIG
                expected_codex = {**CODEX_CONFIG}
                if station == 'surveyor':
                    expected_codex['tools'] = {'web_search': False}
                assert tomllib.loads((source_dir / 'agents/codex/config.toml').read_text()) == expected_codex
                expected_claude = {**CLAUDE_CONFIG}
                if station == 'surveyor':
                    expected_claude['permissions'] = {**CLAUDE_CONFIG['permissions'], 'deny': SURVEYOR_CLAUDE_DENY}
                assert json.loads((source_dir / 'agents/claude/settings.json').read_text()) == expected_claude
                for case in cases_for(station, readme):
                    name = f'{station}_{case.label}'
                    kwargs = {'agent': case.agent, 'model': case.model, 'effort': case.effort, 'local': True}
                    kwargs.update(case.node_options)
                    if station == 'surveyor':
                        isolation = {'blind': True, 'sealed': True, 'sync': False,
                                     'max_depth': 0, 'max_children': 0, 'max_descendants': 0}
                        assert all(kwargs.get(key, value) == value for key, value in isolation.items()), (
                            'Documented surveyor flag weakens frozen isolation', case)
                        kwargs.update(pin=sha, base='frozen_subject', blind=True, sealed=True, sync=False,
                                      max_depth=0, max_children=0, max_descendants=0)
                    sets = ['unused_probe="cli-wins"']
                    if case.work_timeout != '6h':
                        sets.append(f'work_timeout="{case.work_timeout}"')
                    stdout = io.StringIO()
                    with redirect_stdout(stdout):
                        log = parent.init(name=name, template=f'{source_dir}@{sha}', values=values,
                                          sets=sets, exclude=list(case.excludes) or None, **kwargs)
                    deployed = Node(fixture / '.worktrees' / f'validation.{name}')
                    if case.agent == 'codex' and kwargs.get('max_cost') is not None:
                        assert deployed.agent().tracks_cost(case.model), (
                            name, 'cost-capped Codex recipe needs model rates in the local pricing cache',
                            str(pricing_cache), 'refresh with fractal.core.pricing.update()')
                    out = work / 'deployments' / name
                    out.mkdir(parents=True)
                    (out / 'init.txt').write_text(log + '\n' + stdout.getvalue())
                    assert deployed.status() == 'idle'
                    assert deployed.config.get('local') is True
                    record = template.read_provenance(deployed.node_dir)
                    expected_values = {'commission': COMMISSION, 'unused_probe': 'cli-wins',
                                       'work_timeout': case.work_timeout}
                    if station == 'surveyor':
                        expected_values['pin'] = sha
                    assert record['path'] == station_path and record['commit'] == sha
                    assert record['values'] == expected_values
                    assert record.get('exclude', []) == list(case.excludes)
                    bundle = template.materialize(worktree=fixture, path=station_path, commit=sha,
                                                  dest=out / 'extracted')
                    sources = template.read_sources(bundle)
                    assert template.read_defaults(bundle, path=station_path) == {'work_timeout': '6h'}
                    template.trim(bundle, exclude=list(case.excludes) or None)
                    template.vet(bundle)
                    template.fill(bundle, sources=sources, path=station_path, values=record['values'])
                    template.vet_steps(bundle, agent=case.agent, provider=None, root=parent.node_dir, detached=False)
                    for key, value in NODE_CONFIG.items():
                        assert deployed.config.get(key) == kwargs.get(key, value), (name, key)
                    for key, value in kwargs.items():
                        if key not in ('pin', 'base'):
                            expected_value = (parse_reserve_budget(value, kwargs.get('max_cost'))
                                              if key == 'reserve_budget' else value)
                            assert deployed.config.get(key) == expected_value, (name, key, expected_value)
                    assert deployed.provider_effective() is None
                    assert COMMISSION in re.sub(r'^> ?', '', (deployed.node_dir / 'NODE.md').read_text(), flags=re.M)
                    for entry in [bundle / 'NODE.md', *(bundle / 'steps').glob('*.md'),
                                  *(bundle / 'scripts').glob('*'), *(bundle / 'agents').rglob('*')]:
                        if not entry.is_file():
                            continue
                        relative = entry.relative_to(bundle)
                        if relative.parts[0] == 'agents':
                            relative = Path('.' + relative.parts[1], *relative.parts[2:])
                        assert entry.read_bytes() == (deployed.node_dir / relative).read_bytes(), (name, relative)
                    for shell in (deployed.node_dir / 'scripts').glob('*.sh'):
                        run(['bash', '-n', str(shell)], cwd=fixture)
                    assert tomllib.loads((deployed.node_dir / '.codex/config.toml').read_text()) == expected_codex
                    assert json.loads((deployed.node_dir / '.claude/settings.json').read_text()) == expected_claude
                    assert (deployed.worktree / 'CLAUDE.md').resolve() == deployed.worktree / 'AGENTS.md'
                    reading = assert_reading_inputs(deployed, before)
                    hook_records = assert_hook_commands(deployed, out) if case.label == 'full' else None
                    if station == 'surveyor':
                        charter = (deployed.node_dir / 'NODE.md').read_text()
                        assert re.findall(r'^pin: (\S+)\s*$', charter, flags=re.M) == [sha]
                        assert deployed.config.get('blind') is True
                        assert deployed.config.get('sealed') is True
                        assert deployed.config.get('sync') is False
                        assert deployed.radio.subs() == []
                        with patch.dict(os.environ, {'_NODE': str(deployed.worktree)}):
                            assert deployed.radio.seal_binds()
                            assert deployed.radio.messages(channel='inbox') == []
                        assert run(['git', 'rev-parse', 'HEAD'], cwd=deployed.worktree).stdout.strip() == sha
                        if case.label == 'full':
                            try:
                                deployed.init(name='forbidden_descendant', agent='codex')
                            except ValueError as error:
                                assert 'Max children' in str(error), str(error)
                                receipt['checks'].append({'surveyor_descendant_rejected': str(error)})
                            else:
                                raise AssertionError('Surveyor unexpectedly admitted a descendant.')
                            assert not (fixture / '.worktrees' / f'{deployed.branch}.forbidden_descendant').exists()
                        surveyors.append(deployed)
                    loop = CaptureLoop(deployed)
                    loop.output = out
                    loop._iter_ref = sha
                    steps = loop._discover_steps()
                    expected = [f for f in full if 'steps/' + f not in case.excludes]
                    assert steps is not None and [step.path.name for step in steps] == expected
                    assert sorted(p.name for p in (deployed.node_dir / 'steps').iterdir()) == expected
                    setup_records = assert_setup_commands(deployed, station, out, steps,
                                                          cache_matrix=case.label == 'full')
                    routes = []
                    for step in steps:
                        front = expected_frontmatter(station, step.name, case)
                        assert_frontmatter_text(step.path.read_text(), front, f'{name}/{step.path.name}')
                        assert step.frontmatter == front, (name, step.path.name, step.frontmatter, front)
                        loop._step_label = step.path.stem
                        with redirect_stdout(stdout):
                            result = loop._run_step(step)
                        assert result.status == 'completed', (name, step.path.name, result)
                        expected_route = (front.get('agent', case.agent), front.get('model', case.model),
                                          front.get('effort', case.effort), front.get('detached') == 'true')
                        actual_route = tuple(loop.captured[k] for k in ('agent', 'model', 'effort', 'detached'))
                        assert actual_route == expected_route, (name, step.path.name, actual_route)
                        duration = (case.work_timeout if step.name in WORK_STEPS[station]
                                    else kwargs.get('step_timeout', NODE_CONFIG['step_timeout']))
                        seconds = parse_duration_seconds(duration)
                        assert seconds is not None and int(seconds) > 0, (name, step.name, duration)
                        assert loop.captured['timeout_seconds'] == int(seconds), (name, step.name, loop.captured)
                        routes.append(loop.captured)
                    (out / 'dispatch.txt').write_text(stdout.getvalue())
                    entry = {'station': station, 'case': case.label, 'exclude': list(case.excludes),
                             'documented_argv': list(case.documented_argv),
                             'fixture_substitutions': dict(case.fixture_substitutions),
                             'init_arguments': kwargs,
                             'inventory': expected, 'routes': routes, 'provenance': record,
                             'node_config': deployed.config.load(), 'node_dir': str(deployed.node_dir),
                             'named_reading_inputs_present': reading, 'hook_calls': hook_records,
                             'setup_cases': setup_records}
                    (out / 'consumer.json').write_text(json.dumps(entry, indent=2) + '\n')
                    receipt['deployments'].append(entry)
                    print(f'PASS {station}/{case.label}: {len(expected)} steps', flush=True)

            effort_checks = []
            for station, case_label, effort in (('librarian', 'full', 'high'),
                                                ('librarian', 'lower_astra_effort', 'high'),
                                                ('surveyor', 'full', 'max')):
                entry = next(entry for entry in receipt['deployments']
                             if (entry['station'], entry['case']) == (station, case_label))
                assert entry['exclude'] == []
                assert all((route['agent'], route['model'], route['effort'], route['detached'])
                           == ('codex', 'gpt-6-astra', effort, False) for route in entry['routes']), entry
                effort_checks.append({'station': station, 'case': case_label,
                                      'node_effort': entry['node_config']['effort'],
                                      'dispatched_effort': effort, 'step_count': len(entry['routes'])})
            receipt['checks'].append({'librarian_and_separate_surveyor_efforts': effort_checks})

            # Upstream movement cannot mutate the explicitly frozen child checkout.
            (fixture / 'upstream-moved.txt').write_text('A later parent revision, outside the frozen subject.\n')
            (fixture / 'frozen-subject.txt').write_text('Changed subject: version B.\n')
            run(['git', 'add', '--', 'upstream-moved.txt', 'frozen-subject.txt'], cwd=fixture)
            run(['git', 'commit', '-m', 'Move fixture parent beyond frozen subject'], cwd=fixture)
            later = run(['git', 'rev-parse', 'HEAD'], cwd=fixture).stdout.strip()
            assert later != sha
            for node in surveyors:
                assert run(['git', 'rev-parse', 'HEAD'], cwd=node.worktree).stdout.strip() == sha
                assert not (node.worktree / 'upstream-moved.txt').exists()
                assert re.findall(r'^pin: (\S+)\s*$', (node.node_dir / 'NODE.md').read_text(), flags=re.M) == [sha]
            receipt['checks'].append({'surveyor_frozen_after_upstream_move': len(surveyors),
                                      'subject': sha, 'parent_after': later,
                                      'checkout_frozen_by': 'base=frozen_subject, a checked-out branch at the subject'})
            source_dir = fixture / 'campaign/stations/surveyor'
            for label, kwargs, expected_error in (
                ('missing_pin', {}, 'pin'),
                ('conflicting_values_pin', {'pin': sha, 'sets': [f'pin="{later}"']}, 'pin'),
                ('unresolvable_pin', {'pin': '0' * 40}, 'pin'),
                ('symbolic_pin', {'pin': 'HEAD'}, 'pin'),
            ):
                name = f'surveyor_{label}'
                try:
                    parent.init(name=name, template=f'{source_dir}@{sha}', values=values,
                                local=True, blind=True, sealed=True, sync=False, **kwargs)
                except ValueError as error:
                    assert expected_error in str(error).lower(), str(error)
                    receipt['checks'].append({'case': label, 'rejected': str(error)})
                else:
                    raise AssertionError(f'Surveyor accepted {label}')
                assert not (fixture / '.worktrees' / f'validation.{name}').exists()
            # The documented pin-only recipe fixes extraction identity, not cwd.
            pin_only_name = 'surveyor_pin_only'
            parent.init(name=pin_only_name, template=f'{source_dir}@{sha}', values=values,
                        pin=sha, local=True, blind=True, sealed=True, sync=False,
                        agent='claude', model='claude-fable-5-1', effort='xhigh')
            pin_only = Node(fixture / '.worktrees' / f'validation.{pin_only_name}')
            assert run(['git', 'rev-parse', 'HEAD'], cwd=pin_only.worktree).stdout.strip() == later
            assert (pin_only.worktree / 'frozen-subject.txt').read_text() == 'Changed subject: version B.\n'
            assert re.findall(r'^pin: (\S+)\s*$', (pin_only.node_dir / 'NODE.md').read_text(), flags=re.M) == [sha]
            extracted = run(['git', 'show', f'{sha}:frozen-subject.txt'], cwd=pin_only.worktree).stdout
            assert extracted == 'Frozen subject: version A.\n'
            (work / 'pin-only-frozen-extraction.txt').write_text(extracted)
            receipt['checks'].append({'pin_only_identity_not_checkout': {
                'pin': sha, 'worktree_head': later, 'extracted_subject': 'version A',
                'worktree_subject': 'version B', 'node_dir': str(pin_only.node_dir),
            }})
            # Required commission errors are exercised independently of pin errors.
            for station in sorted(CHAINS):
                name = f'{station}_missing_commission'
                extra = {'pin': sha} if station == 'surveyor' else {}
                try:
                    parent.init(name=name, template=f'{fixture / "campaign/stations" / station}@{sha}', **extra)
                except ValueError as error:
                    assert 'commission' in str(error).lower(), str(error)
                    receipt['checks'].append({'case': name, 'rejected': str(error)})
                else:
                    raise AssertionError(f'{station}: missing commission accepted')
                assert not (fixture / '.worktrees' / f'validation.{name}').exists()
        assert source_inventory(source) == before, 'Source changed during validation; receipt is not current.'
        assert index_digest(source) == before_index, 'Source index changed during validation.'
        receipt['source_index_sha256_after'] = index_digest(source)
        receipt['deployment_count'] = len(receipt['deployments'])
        receipt['dispatch_count'] = sum(len(entry['routes']) for entry in receipt['deployments'])
        receipt['status'] = 'passed'
    except BaseException as error:
        receipt['status'] = 'failed'
        receipt['error'] = str(error)
        receipt['traceback'] = traceback.format_exc()
        raise
    finally:
        receipt['source_index_sha256_after'] = index_digest(source)
        receipt['source_inventory_sha256_after'] = json_digest(source_inventory(source))
        receipt['source_changed_during_validation'] = receipt['source_inventory_sha256_after'] != json_digest(before)
        receipt['finished_utc'] = datetime.now(timezone.utc).isoformat()
        save_receipt()
        print(f'Receipt: {receipt_path}', flush=True)


if __name__ == '__main__':
    main()
