"""One-off report-only audits of corpus metadata.

The lead audit reads every lead page -- the ``_index.md`` of a folder directly
under a ``leads/`` folder anywhere under the mathematics root, outside
dot-folders, among the tracked and non-ignored untracked files; the ``leads/``
folder's own index and any deeper index are not lead pages -- and reports each
frontmatter defect against the lead metadata vocabulary. It checks keys and
vocabulary only: a closed page's outcome is read from the ``Closed
(<outcome>): `` prefix of its ``desc``, and the prose rules (a deferred page
records its reason) are not checked. It writes nothing and gates nothing: no
gate leg, hook, or merge step calls it.
"""

from __future__ import annotations

import datetime as dt
import pathlib
import re
from typing import Any

import tools.core.files
from tools.constants import LEAD_FORBIDDEN_KEYS, LEAD_TARGET_FIELDS, MATH_DIR

__all__ = ['RESEARCH_STATES', 'REVIEW_STATUSES', 'CLOSED_OUTCOMES', 'audit_lead_pages']

#: the research_state vocabulary of a lead page
RESEARCH_STATES = ('candidate', 'ready', 'blocked', 'deferred', 'closed')
#: the review_status vocabulary of a lead page
REVIEW_STATUSES = ('unreviewed', 'reviewed', 'needs_update')
#: the outcomes a closed lead's desc prefix names
CLOSED_OUTCOMES = ('resolved', 'refuted', 'superseded', 'no longer applicable')

# the folder whose direct children's indexes are lead pages
_LEADS_DIR = 'leads'
# the page carrying a folder's metadata
_INDEX = '_index.md'
# the text shape of a calendar date
_DATE = re.compile(r'[0-9]{4}-[0-9]{2}-[0-9]{2}')
# the shape each target field must take, named in its findings
_TARGETS = 'a nonempty list of distinct positive integers'
# the prefix a closed lead's desc begins with, and its spelling in findings
_CLOSED = re.compile(
    rf'Closed \(({"|".join(re.escape(outcome) for outcome in CLOSED_OUTCOMES)})\): '
)
_CLOSED_PREFIX = "'Closed (<outcome>): '"


def audit_lead_pages(
    root: pathlib.Path,
    *,
    target_fields: tuple[str, ...] = LEAD_TARGET_FIELDS,
    forbidden_keys: tuple[str, ...] = LEAD_FORBIDDEN_KEYS,
) -> tuple[list[str], list[str]]:
    """Return lead metadata findings and the nonpromoting count summary.

    One finding per defect, each naming its page: a missing or unknown
    ``research_state`` or ``review_status``, a closed lead whose ``desc`` does
    not begin with ``Closed (<outcome>): `` or an unclosed lead whose ``desc``
    does, a ``last_reviewed`` that is not a calendar date ``YYYY-MM-DD``, a
    target field missing or not a nonempty list of distinct positive integers,
    a forbidden key, or frontmatter that is missing or invalid (a duplicate key
    included), which ends that page's checks. Nothing is written.

    Raises:
        NotADirectoryError: If ``root`` is not a directory.
        FileNotFoundError: If ``root`` holds no mathematics root.
        RuntimeError: If ``root`` is not a Git checkout or Git cannot list it.

    """
    # require the mathematics root
    root = root.expanduser().resolve()
    if not root.is_dir():
        raise NotADirectoryError(f'No repository at {str(root)!r}.')
    if not (root / MATH_DIR).is_dir():
        raise FileNotFoundError(f'No {MATH_DIR}/ root at {str(root)!r}.')
    # collect the lead pages Git knows under it, outside dot-folders
    pages = []
    for path in tools.core.files.repository_files(root):
        relative = path.relative_to(root)
        parts = relative.parts
        if parts[0] != MATH_DIR or parts[-1] != _INDEX:
            continue
        if any(part.startswith('.') for part in parts[:-1]):
            continue
        if len(parts) < 3 or parts[-3] != _LEADS_DIR:
            continue
        pages.append(relative)
    # check each page's keys and vocabulary without reading its prose
    findings = []
    for relative in pages:
        where = relative.as_posix()
        try:
            metadata = _metadata(root / relative)
        except ValueError as error:
            findings.append(f'{where}: {error}')
            continue
        issues = _issues(metadata, target_fields, forbidden_keys)
        findings.extend(f'{where}: {issue}' for issue in issues)
    notes = [f'lead audit: {len(pages)} lead page(s), {len(findings)} finding(s)']
    return findings, notes


# ------ helper functions


def _metadata(path: pathlib.Path) -> dict[str, Any]:
    """Read a safe YAML mapping with unique string keys from a page."""
    import yaml
    from wiki.core import format

    text = path.read_text(encoding='utf-8')
    frontmatter, _ = format.extract_frontmatter(text.split('\n'))
    if not frontmatter:
        raise ValueError('missing or unclosed frontmatter')
    body = '\n'.join(frontmatter.splitlines()[1:-1])
    try:
        node = yaml.compose(body, Loader=yaml.SafeLoader)
        if not isinstance(node, yaml.MappingNode):
            raise ValueError('frontmatter must be a YAML mapping')
        keys = set()
        for key, _ in node.value:
            if (
                not isinstance(key, yaml.ScalarNode)
                or key.tag != 'tag:yaml.org,2002:str'
            ):
                raise ValueError('frontmatter keys must be strings')
            if key.value in keys:
                raise ValueError(f'duplicate YAML key {key.value!r}')
            keys.add(key.value)
        return yaml.safe_load(body)
    except yaml.YAMLError as e:
        raise ValueError(f'invalid YAML frontmatter: {e}') from e


def _issues(
    metadata: dict[str, Any],
    target_fields: tuple[str, ...],
    forbidden_keys: tuple[str, ...],
) -> list[str]:
    """Return one issue per defect in a lead page's metadata."""
    issues = []
    # the two lead states, each from its closed vocabulary
    vocabularies = (
        ('research_state', RESEARCH_STATES),
        ('review_status', REVIEW_STATUSES),
    )
    for key, vocabulary in vocabularies:
        words = ', '.join(vocabulary)
        if key not in metadata:
            issues.append(f'missing {key} (one of {words})')
        elif metadata[key] not in vocabulary:
            issues.append(f'{key} {metadata[key]!r} is not one of {words}')
    # the closed outcome, named by the desc prefix of exactly the closed leads
    desc = metadata.get('desc')
    prefixed = isinstance(desc, str) and _CLOSED.match(desc) is not None
    if metadata.get('research_state') == 'closed' and not prefixed:
        outcomes = ', '.join(CLOSED_OUTCOMES)
        issues.append(
            f'desc must begin with {_CLOSED_PREFIX} while research_state is closed'
            f' (outcome one of {outcomes})'
        )
    elif prefixed and metadata.get('research_state') != 'closed':
        issues.append(
            f'desc begins with {_CLOSED_PREFIX} while research_state is not closed'
        )
    # the optional review date, a calendar date and never a timestamp
    if 'last_reviewed' in metadata and not _calendar_date(metadata['last_reviewed']):
        issues.append('last_reviewed must be a calendar date YYYY-MM-DD')
    # each target field, the identifiers of the targets the lead attacks
    for field in target_fields:
        if field not in metadata:
            issues.append(f'missing {field} ({_TARGETS})')
        elif not _targets(metadata[field]):
            issues.append(f'{field} must be {_TARGETS}')
    # the keys the lead metadata replaces
    for key in forbidden_keys:
        if key in metadata:
            issues.append(f'forbidden key {key!r}')
    return issues


def _calendar_date(value: Any) -> bool:
    """Return whether a frontmatter value is a calendar date ``YYYY-MM-DD``.

    YAML reads an unquoted ``YYYY-MM-DD`` as a date and a timestamp as a
    datetime; a quoted date stays a string and is read here.
    """
    if isinstance(value, dt.datetime):
        return False
    if isinstance(value, dt.date):
        return True
    if isinstance(value, str) and _DATE.fullmatch(value):
        try:
            dt.date.fromisoformat(value)
        except ValueError:
            return False
        return True
    return False


def _targets(value: Any) -> bool:
    """Return whether a target field is a nonempty list of distinct positive integers."""
    return (
        isinstance(value, list)
        and len(value) > 0
        and all(
            isinstance(item, int) and not isinstance(item, bool) and item > 0
            for item in value
        )
        and len(set(value)) == len(value)
    )
