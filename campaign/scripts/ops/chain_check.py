#!/usr/bin/env python3
"""The pre-start chain check of a rendered node (campaign/guides/captain.md
"Each launch" item 4, run by inspect_node.sh after the `_template.toml` dump,
and campaign/guides/commissioning.md "Render and launch one leaf"): the
deployed chain against the station rules the validator applies to the
documented recipes, printed with each step's route and ceiling so the captain
can paste it into the disposition and the ledger row.

The node dir is `<clone>/.worktrees/<node>/.fractal/<node>`. The station is
read from `_template.toml` (the last component of `path`), the chain from the
deployed `steps/`, the limits from `config.json` (`max_iters`, `max_depth`,
`max_children`, `max_descendants`, `sync`, `effort`, `step_timeout`) and the
substantive ceiling from `[values] work_timeout`. CHAINS, CORE and WORK_STEPS
are imported from campaign/scripts/validate_stations.py beside this script's
own directory, so the two never disagree about a station.

Refusals (exit 7, one line each):
  a core step of the station is missing;
  CHALLENGE without RESOLVE, or RESOLVE without CHALLENGE;
  an optional MANAGE or INTEGRATE deployed on a node whose max_children and
    max_descendants are both 0 (admiral's core MANAGE and librarian's core
    INTEGRATE are exempt; --continuation skips this rule alone, for a
    continued node that already has children);
  MANAGE or INTEGRATE absent with a positive child grant;
  max_iters 1 with a positive child grant, or with an optional MANAGE or
    INTEGRATE;
  sync true.
Warnings (printed, exit 0): PLAN, ADVANCE, CHALLENGE or RESOLVE deployed with
max_iters 1; effort max with max_iters 1.

Usage: chain_check.py <node dir> [--continuation]

Exit codes:
  0  the chain passes (warnings, if any, are printed)
  2  bad arguments, or the node dir lacks a readable record
  7  the chain is refused; the launch is refused with it
"""

import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import tomllib

OPS = os.path.dirname(os.path.abspath(__file__))
VALIDATOR = os.path.join(os.path.dirname(OPS), 'validate_stations.py')

parser = argparse.ArgumentParser(add_help=True)
parser.add_argument(
    'node_dir',
    help='the node data directory, <clone>/.worktrees/<node>/.fractal/<node>',
)
parser.add_argument(
    '--continuation',
    action='store_true',
    help='a continued node that already has children: skip the zero-grant rule for MANAGE and INTEGRATE',
)
args = parser.parse_args()


def load_validator():
    """CHAINS, CORE and WORK_STEPS from the station validator beside this directory."""
    spec = importlib.util.spec_from_file_location('validate_stations', VALIDATOR)
    module = importlib.util.module_from_spec(spec)
    # The validator's dataclasses resolve their annotations through sys.modules.
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module.CHAINS, module.CORE, module.WORK_STEPS


def seconds(duration):
    """A Fractal duration such as 6h, 90m or 1h30m in seconds; None when unreadable."""
    if not isinstance(duration, str) or not re.fullmatch(r'(\d+[hms])+', duration):
        return None
    units = {'h': 3600, 'm': 60, 's': 1}
    return sum(
        int(count) * units[unit]
        for count, unit in re.findall(r'(\d+)([hms])', duration)
    )


def hours(total):
    """Seconds as a plain hours-and-minutes figure for the printed line."""
    whole, rest = divmod(total, 3600)
    return f'{whole}h' if rest == 0 else f'{whole}h{rest // 60:02d}m'


def frontmatter(path):
    """The `key: value` scalars of a step file's initial frontmatter."""
    with open(path) as handle:
        text = handle.read()
    match = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
    if match is None:
        return {}
    pairs = (line.partition(':') for line in match.group(1).splitlines() if ':' in line)
    return {key.strip(): value.strip() for key, _, value in pairs}


node_dir = os.path.abspath(args.node_dir)
record_path = os.path.join(node_dir, '_template.toml')
config_path = os.path.join(node_dir, 'config.json')
steps_dir = os.path.join(node_dir, 'steps')
for required in (record_path, config_path, steps_dir):
    if not os.path.exists(required):
        print(
            f'chain_check: {required} does not exist; is this a node data directory?',
            file=sys.stderr,
        )
        sys.exit(2)
with open(record_path, 'rb') as handle:
    record = tomllib.load(handle)
with open(config_path) as handle:
    config = json.load(handle)
CHAINS, CORE, WORK_STEPS = load_validator()

station = str(record.get('path', '')).rstrip('/').rsplit('/', 1)[-1]
if station not in CHAINS:
    print(
        f'chain_check: {record_path} records the template path {record.get("path")!r}, not a station',
        file=sys.stderr,
    )
    sys.exit(2)
chain = CHAINS[station].split()
core = CORE[station]
work_steps = WORK_STEPS[station]
files = sorted(
    name for name in os.listdir(steps_dir) if re.fullmatch(r'\d{2}-[A-Z_]+\.md', name)
)
deployed = [name[3:-3] for name in files]
kept = set(deployed)
values = record.get('values', {})
work_timeout = values.get('work_timeout')
if work_timeout is None:
    # The template default is filled into the record at init; a hand-edited
    # record without it falls back to what the rendered main step carries.
    for name, step in zip(files, deployed):
        if step in work_steps:
            work_timeout = frontmatter(os.path.join(steps_dir, name)).get('timeout')
            break
step_timeout = config.get('step_timeout')
max_iters = config.get('max_iters')
caps = {
    key: config.get(key, 0) or 0
    for key in ('max_depth', 'max_children', 'max_descendants')
}
grant = any(value > 0 for value in caps.values())
zero_children = caps['max_children'] == 0 and caps['max_descendants'] == 0
optional_managers = {
    step for step in ('MANAGE', 'INTEGRATE') if step in chain and step not in core
}

stamp = subprocess.run(['date', '-u'], capture_output=True, text=True).stdout.strip()
print(f'== chain check of {os.path.basename(node_dir)} ({station}), {stamp}')

refusals = []
warnings = []
missing_core = [step for step in chain if step in core and step not in kept]
for step in missing_core:
    refusals.append(f'core step {step} is missing from the deployed chain')
unknown = kept - set(chain)
for step in sorted(unknown):
    refusals.append(f'deployed step {step} is not in the {station} chain')
if 'CHALLENGE' in chain and ('CHALLENGE' in kept) != ('RESOLVE' in kept):
    present, absent = (
        ('CHALLENGE', 'RESOLVE') if 'CHALLENGE' in kept else ('RESOLVE', 'CHALLENGE')
    )
    refusals.append(
        f'{present} is deployed without {absent}; the pair is kept or dropped together'
    )
for step in sorted(optional_managers & kept):
    if zero_children and not args.continuation:
        refusals.append(
            f'optional {step} is deployed on a node with max_children 0 and max_descendants 0 '
            '(pass --continuation for a continued node that already has children)'
        )
    if max_iters == 1:
        refusals.append(
            f'optional {step} is deployed on a one-iteration node (max_iters 1)'
        )
if grant:
    for step in ('MANAGE', 'INTEGRATE'):
        if step not in kept:
            refusals.append(f'{step} is absent with a positive child grant {caps}')
    if max_iters == 1:
        refusals.append(
            f'a one-iteration node (max_iters 1) carries a child grant {caps}'
        )
if config.get('sync') is True:
    refusals.append('sync is true; a campaign node runs with sync false')
if max_iters == 1:
    for step in ('PLAN', 'ADVANCE', 'CHALLENGE', 'RESOLVE'):
        if step in kept:
            warnings.append(
                f'{step} is deployed on a one-iteration node; it pays for itself only when the '
                'commission names the question it answers'
            )
    if config.get('effort') == 'max':
        warnings.append(
            'effort max on a one-iteration node; a bounded child usually takes --effort=high'
        )
if seconds(work_timeout) is None:
    refusals.append(
        f'work_timeout {work_timeout!r} is not a duration (recorded under [values] or in the main step)'
    )
if seconds(step_timeout) is None:
    refusals.append(f'step_timeout {step_timeout!r} in config.json is not a duration')

print(f'station {station}; deployed chain: {" ".join(deployed) or "(none)"}')
total = 0
for name, step in zip(files, deployed):
    front = frontmatter(os.path.join(steps_dir, name))
    agent = front.get('agent', config.get('agent', '?'))
    model = front.get('model', config.get('model', '?'))
    effort = front.get('effort', config.get('effort', '?'))
    ceiling = work_timeout if step in work_steps else step_timeout
    kind = 'core' if step in core else 'optional'
    total += seconds(ceiling) or 0
    print(
        f'  {name}: {kind}; route {agent} {model} {effort}; ceiling {ceiling}'
        f'{" (work_timeout)" if step in work_steps else " (step_timeout)"}'
    )
print(
    f'ceiling sum {hours(total)} over {len(deployed)} steps; work_timeout {work_timeout}; '
    f'step_timeout {step_timeout}; effort {config.get("effort")}; max_iters {max_iters}; '
    f'max_depth {caps["max_depth"]}; max_children {caps["max_children"]}; '
    f'max_descendants {caps["max_descendants"]}; sync {config.get("sync")}'
)
for line in warnings:
    print(f'warning: {line}')
for line in refusals:
    print(f'refused: {line}')
if refusals:
    print(f'chain check: {len(refusals)} refusal(s); LAUNCH REFUSED (exit 7)')
    sys.exit(7)
print(f'chain check: pass with {len(warnings)} warning(s)')
sys.exit(0)
