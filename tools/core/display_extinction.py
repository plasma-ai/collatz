"""Tree-wide, wrap-aware display-equality extinction gate.

The rational rule covers autonomous integer ``+``, ``-``, ``*``, ``/``
expressions containing ``/`` and followed by one bare ``=`` and a decimal.
Whitespace may cross source lines. Exact arithmetic classifies every display:
``ROUND-UP`` never permits ``=`` (an ellipsis cannot repair it), while a
``ROUND-DOWN`` permits ``=`` only with an ellipsis or explicit truncation
marker. Exact displays always pass.

Markdown-emphasis lead-ins and parenthesized equals are parsed deliberately.
The only exclusions are the two semantic L148 fixture vectors, pinned by path
and display text. Exponent-form displays are outside this rule and disclosed in
``OUT_OF_SCOPE``; the current exact examples are
``27328/2^20 = 0.02606201171875``,
``(3/2)^3 = 3.375``, and ``(347/10) 2^9 - 5 = 17761.4``.

``REGISTERED_IRRATIONAL`` separately pins and certifies the six irrational
site families. Truncation prefixes and one-ulp ``≈`` claims are decided by
exact rational enclosures; no floating-point arithmetic is used. For ``≈``,
the contract is strict nearness within one printed ulp, not a claim that the
printed decimal is the round-to-nearest value.
"""

from __future__ import annotations

import ast
import dataclasses
import math
import pathlib
import re
from fractions import Fraction
from typing import Optional

from tools.constants import LIBRARY_DIR, MATH_DIR
from tools.core.exactlog import log2_enclosure
from tools.core.files import is_library_canonical, readable_files
from tools.typing import PathLike

__all__ = [
    'Diagnostic',
    'DisplayHit',
    'DisplayReport',
    'IrrationalCertificate',
    'REGISTERED_IRRATIONAL',
    'REPAIRED_SITES',
    'audit_display_extinction',
    'certify_irrational',
    'decimal_fraction',
    'eval_expr',
    'regression_errors',
    'scan_text',
]

_SUFFIXES = {'.md', '.py'}

# ------ rational display grammar

_TERM = r'\d+(?:\s*[*/]\s*\d+)*'
_EXPR = rf'{_TERM}(?:\s*[+-]\s*{_TERM})*'
_EQ = r'(?<![<>=!])=(?!=)'
_BARE_EQ = re.compile(
    rf'(?<![\w.^])(?P<expr>{_EXPR})\s*{_EQ}\s*'
    rf'(?P<dec>-?\d+\.\d+)(?!\d)'
    rf'(?!\s*(?:\.\.\.|…)?\s*[eE][+-]?\d)'
    rf'(?P<ellipsis>\s*(?:\.\.\.|…))?'
)
_PAREN_EQ = re.compile(
    rf'(?<![\w.^])(?P<expr>{_EXPR})\s*\(\s*{_EQ}\s*'
    rf'(?P<dec>-?\d+\.\d+)(?!\d)'
    rf'(?!\s*(?:\.\.\.|…)?\s*[eE][+-]?\d)'
    rf'(?P<ellipsis>\s*(?:\.\.\.|…))?'
)

# Suppress a prefix operator only when it genuinely continues arithmetic.
# In particular, the final ``*`` in ``**Bold lead-in.**`` is not enough.
# The sign of an exponent, as in ``10^-4``, continues arithmetic too: the
# number after it is the exponent, not the first term of a display.
_ARITH_CONT = re.compile(r'(?:[\d)\}\w]\s*[+\-*/^]|\^\s*[+\-])\s*$')
# The typographic minus sign is read as the ASCII one.
_MINUS_SIGN = '\N{MINUS SIGN}'
_LOG_PREFIX = re.compile(r'(?:log\d*|log_\d+|ln)\s*$')
_TRUNC_MARKER = re.compile(
    r'\(\s*truncated\s*\)|truncated to|lower bound', re.IGNORECASE
)

FIXTURE_VECTORS = {
    (
        'wiki/theory/g2_divergence/b1/L148_kl_ladder_rung3/evidence/main.py',
        '150/256 = 0.5859',
    ),
    (
        'wiki/theory/g2_divergence/b1/L148_kl_ladder_rung3/evidence/main.py',
        '933/1600 = 0.5831',
    ),
}

# Exponent-bearing expressions are deliberately outside the p/q grammar.
OUT_OF_SCOPE = (
    '27328/2^20 = 0.02606201171875',
    '(3/2)^3 = 3.375',
    '(347/10) 2^9 - 5 = 17761.4',
)


@dataclasses.dataclass(frozen=True)
class Diagnostic:
    """A path-and-line gate failure that is not a classified display."""

    path: str
    line: int
    message: str
    display: str = ''


@dataclasses.dataclass(frozen=True)
class DisplayHit:
    """One parsed rational display and its exact classification."""

    path: str
    line: int
    display: str
    exact: Fraction
    printed: Fraction
    ellipsis: bool
    truncation_marker: bool
    fixture: bool

    @property
    def direction(self: DisplayHit) -> str:
        """Return ``EXACT``, ``ROUND-UP``, or ``ROUND-DOWN``."""
        if self.printed == self.exact:
            return 'EXACT'
        if self.printed > self.exact:
            return 'ROUND-UP'
        return 'ROUND-DOWN'

    @property
    def offending(self: DisplayHit) -> bool:
        """Return whether the display violates the extinction rule."""
        if self.fixture or self.direction == 'EXACT':
            return False
        if self.direction == 'ROUND-UP':
            return True
        return not (self.ellipsis or self.truncation_marker)


@dataclasses.dataclass(frozen=True)
class ScanResult:
    """Parsed hits and non-escaping parse diagnostics for one source."""

    hits: tuple[DisplayHit, ...]
    issues: tuple[Diagnostic, ...]


@dataclasses.dataclass(frozen=True)
class DisplayReport:
    """Outcome of one complete tree audit."""

    files_swept: int
    hits: tuple[DisplayHit, ...]
    issues: tuple[Diagnostic, ...]

    @property
    def offending(self: DisplayReport) -> tuple[DisplayHit, ...]:
        """Return every rational display that violates the rule."""
        return tuple(hit for hit in self.hits if hit.offending)

    @property
    def clean(self: DisplayReport) -> bool:
        """Return whether the tree and all registrations pass."""
        return not self.offending and not self.issues


@dataclasses.dataclass(frozen=True)
class SiteExpectation:
    """A required repaired rational site, pinned by path and exact bytes."""

    path: str
    text: str
    expr: str
    decimal: str
    direction: str
    count: int = 1
    parsed_display: Optional[str] = None


@dataclasses.dataclass(frozen=True)
class IrrationalExpectation:
    """A required irrational display and its exact certificate inputs."""

    path: str
    text: str
    kind: str
    decimal: str
    mode: str
    count: int = 1


@dataclasses.dataclass(frozen=True)
class IrrationalCertificate:
    """Exact enclosure decision for one irrational decimal claim."""

    accepted: bool
    lower: Fraction
    upper: Fraction
    precision: int


# Every rational repair-table site, plus the generated L343 ledger echo.
REPAIRED_SITES = (
    SiteExpectation(
        'wiki/theory/g1_tower/L379_break_rewrite_dissolved/break_ledger.md',
        '41/24 = 1.70833...',
        '41/24',
        '1.70833',
        'ROUND-DOWN',
        parsed_display='41/24 = 1.70833...',
    ),
    SiteExpectation(
        'wiki/theory/g0_cycles/L232_corner_harmonic_mean_pin/_proof.md',
        '7708366599/39367553225 =\n  0.195805...',
        '7708366599/39367553225',
        '0.195805',
        'ROUND-DOWN',
        parsed_display='7708366599/39367553225 = 0.195805...',
    ),
    SiteExpectation(
        'wiki/theory/g0_cycles/L232_corner_harmonic_mean_pin/_proof.md',
        '275572872575/7708366599 ≈ 35.75 (35.749839...)',
        '275572872575/7708366599',
        '35.75',
        'ROUND-UP',
    ),
    SiteExpectation(
        'wiki/theory/g0_cycles/L232_corner_harmonic_mean_pin/_proof.md',
        'Sum 1/x_i = 0.195805... <=',
        '7708366599/39367553225',
        '0.195805',
        'ROUND-DOWN',
    ),
    SiteExpectation(
        'wiki/theory/g0_cycles/L232_corner_harmonic_mean_pin/evidence/main.py',
        '7708366599/39367553225 = 0.195805...',
        '7708366599/39367553225',
        '0.195805',
        'ROUND-DOWN',
        parsed_display='7708366599/39367553225 = 0.195805...',
    ),
    SiteExpectation(
        'wiki/theory/g0_cycles/L232_corner_harmonic_mean_pin/evidence/main.py',
        '275572872575/7708366599 ≈ 35.75 (35.749839...)',
        '275572872575/7708366599',
        '35.75',
        'ROUND-UP',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/b1/L104_sharpened_power_floor/_index.md',
        '55/128 = 0.4296875',
        '55/128',
        '0.4296875',
        'EXACT',
        parsed_display='55/128 = 0.4296875',
    ),
    SiteExpectation(
        'wiki/research/g2_divergence/b1/sharpened_power_floor_l104/doors/_index.md',
        '55/128 = 0.4296875',
        '55/128',
        '0.4296875',
        'EXACT',
        parsed_display='55/128 = 0.4296875',
    ),
    SiteExpectation(
        'wiki/research/g2_divergence/b1/sharpened_power_floor_l104/doors/next_rung/_index.md',
        '55/128 = 0.4296875',
        '55/128',
        '0.4296875',
        'EXACT',
        count=2,
        parsed_display='55/128 = 0.4296875',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index.md',
        '273/640 = 0.4265625',
        '273/640',
        '0.4265625',
        'EXACT',
        parsed_display='273/640 = 0.4265625',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_proof.md',
        '273/640 = 0.4265625',
        '273/640',
        '0.4265625',
        'EXACT',
        parsed_display='273/640 = 0.4265625',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/_index.md',
        '273/640 = 0.4265625',
        '273/640',
        '0.4265625',
        'EXACT',
        parsed_display='273/640 = 0.4265625',
    ),
    SiteExpectation(
        'wiki/research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/constant_polish/_index.md',
        '273/640 = 0.4265625',
        '273/640',
        '0.4265625',
        'EXACT',
        parsed_display='273/640 = 0.4265625',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/b1/L52_predecessor_floor_sharpened/evidence/main.py',
        '273/640 = 0.4265625',
        '273/640',
        '0.4265625',
        'EXACT',
        count=2,
        parsed_display='273/640 = 0.4265625',
    ),
    SiteExpectation(
        'wiki/research/g2_divergence/b1/predecessor_floor_sharpened_l52/doors/finer_class_systems/_index.md',
        '149/256 =\n0.58203125',
        '149/256',
        '0.58203125',
        'EXACT',
        parsed_display='149/256 = 0.58203125',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/b1/L54_residue_cutoff_route_nogo/_proof.md',
        '162122/500000 = 0.324244',
        '162122/500000',
        '0.324244',
        'EXACT',
        parsed_display='162122/500000 = 0.324244',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/b1/L54_residue_cutoff_route_nogo/_proof.md',
        '174392/500000 = 0.348784',
        '174392/500000',
        '0.348784',
        'EXACT',
        parsed_display='174392/500000 = 0.348784',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/div/L343_dwell_cap_theorem/_index.md',
        '1385/98 ≈ 14.1327',
        '1385/98',
        '14.1327',
        'ROUND-UP',
    ),
    SiteExpectation(
        'wiki/lemmas.md',
        '1385/98 ≈ 14.1327',
        '1385/98',
        '14.1327',
        'ROUND-UP',
    ),
    SiteExpectation(
        'wiki/research/models_computation/transducer_dk_rederivation_l67/doors/refute_route_a/_index.md',
        '2477/821 ≈\n   3.02',
        '2477/821',
        '3.02',
        'ROUND-UP',
    ),
    SiteExpectation(
        'wiki/research/models_computation/transducer_dk_rederivation_l67/doors/refute_route_a/_index.md',
        '4435/943 = 4.70...',
        '4435/943',
        '4.70',
        'ROUND-DOWN',
        parsed_display='4435/943 = 4.70...',
    ),
    SiteExpectation(
        'wiki/theory/g2_divergence/cyc/L240_one_bit_window_form/evidence/verify/main.py',
        '13*39/256 = 1.98... < 2',
        '13*39/256',
        '1.98',
        'ROUND-DOWN',
        parsed_display='13*39/256 = 1.98...',
    ),
)

REGISTERED_IRRATIONAL = (
    IrrationalExpectation(
        'wiki/theory/g2_divergence/L417_carry_four_gap_reduction/_index.md',
        'log2 3 - 3/2 = 0.0849625... bits/step',
        'log3_minus_three_halves',
        '0.0849625',
        'prefix',
    ),
    IrrationalExpectation(
        'wiki/theory/g2_divergence/L540_carry_window_trilemma/_index.md',
        'log2(3)-3/2 = 0.0849625... bits/step',
        'log3_minus_three_halves',
        '0.0849625',
        'prefix',
    ),
    IrrationalExpectation(
        'wiki/theory/g2_divergence/_index.md',
        'log2(3)-3/2 = 0.0849625... bits/step',
        'log3_minus_three_halves',
        '0.0849625',
        'prefix',
    ),
    IrrationalExpectation(
        'wiki/theory/g1_tower/L379_break_rewrite_dissolved/_proof.md',
        '2 L3 - 3 = 0.16992...',
        'two_log3_minus_three',
        '0.16992',
        'prefix',
    ),
    IrrationalExpectation(
        'wiki/theory/g2_divergence/z/L346_balanced_word_kill/lemma_package.md',
        '2L3 - 3 ≈ 0.16993',
        'two_log3_minus_three',
        '0.16993',
        'approx',
    ),
    IrrationalExpectation(
        'wiki/theory/g2_divergence/z/L346_balanced_word_kill/_proof.md',
        'log2 5 = 2.3219...',
        'log5',
        '2.3219',
        'prefix',
    ),
    IrrationalExpectation(
        'wiki/theory/g2_divergence/z/L346_balanced_word_kill/_proof.md',
        'phi - L3 = 0.03307...',
        'phi_minus_log3',
        '0.03307',
        'prefix',
    ),
    IrrationalExpectation(
        'wiki/theory/g2_divergence/z/L346_balanced_word_kill/_proof.md',
        '1 + L3 - L3^2 ≈ 0.0728564',
        'one_plus_log3_minus_log3_sq',
        '0.0728564',
        'approx',
    ),
    IrrationalExpectation(
        'wiki/theory/g2_divergence/z/L346_balanced_word_kill/_proof.md',
        'L3 - 1 = 0.58496...',
        'log3_minus_one',
        '0.58496',
        'prefix',
    ),
)

_OLD_IRRATIONAL = (
    (
        'log2(3)-3/2 = 0.0849625',
        re.compile(
            rf'log2\s*\(?\s*3\s*\)?\s*-\s*3\s*/\s*2\s*{_EQ}\s*'
            r'0\.0849625(?!\d|\s*(?:\.\.\.|…))'
        ),
    ),
    (
        '2 L3 - 3 = 0.16992/0.16993',
        re.compile(
            rf'2\s*L3\s*-\s*3\s*{_EQ}\s*'
            r'0\.1699(?:2|3)(?!\d|\s*(?:\.\.\.|…))'
        ),
    ),
    (
        'log2 5 = 2.3219',
        re.compile(
            rf'log2\s*5\s*{_EQ}\s*2\.3219'
            r'(?!\d|\s*(?:\.\.\.|…))'
        ),
    ),
    (
        'phi - L3 = 0.03307',
        re.compile(
            rf'phi\s*-\s*L3\s*{_EQ}\s*0\.03307'
            r'(?!\d|\s*(?:\.\.\.|…))'
        ),
    ),
    (
        '1 + L3 - L3^2 = 0.0728564',
        re.compile(
            rf'1\s*\+\s*L3\s*-\s*L3\s*\^\s*2\s*{_EQ}\s*0\.0728564'
            r'(?!\d|\s*(?:\.\.\.|…))'
        ),
    ),
    (
        'L3 - 1 = 0.58496',
        re.compile(
            rf'L3\s*-\s*1\s*{_EQ}\s*0\.58496'
            r'(?!\d|\s*(?:\.\.\.|…))'
        ),
    ),
)

# ------ parser and exact arithmetic


def _normalized_with_offsets(text: str) -> tuple[str, list[int]]:
    """Collapse whitespace runs while retaining one original offset each."""
    output: list[str] = []
    offsets: list[int] = []
    index = 0
    while index < len(text):
        if text[index].isspace():
            start = index
            while index < len(text) and text[index].isspace():
                index += 1
            output.append(' ')
            offsets.append(start)
        else:
            output.append(text[index])
            offsets.append(index)
            index += 1
    return ''.join(output), offsets


def eval_expr(expr: str) -> Fraction:
    """Evaluate the integer ``+ - * /`` grammar with exact fractions."""

    def walk(node: ast.AST) -> Fraction:
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, int):
            return Fraction(node.value)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
            return -walk(node.operand)
        if isinstance(node, ast.BinOp):
            left = walk(node.left)
            right = walk(node.right)
            if isinstance(node.op, ast.Add):
                return left + right
            if isinstance(node.op, ast.Sub):
                return left - right
            if isinstance(node.op, ast.Mult):
                return left * right
            if isinstance(node.op, ast.Div):
                return left / right
        raise ValueError(f'unsupported arithmetic: {expr!r}')

    return walk(ast.parse(expr, mode='eval'))


def decimal_fraction(decimal: str) -> Fraction:
    """Convert an ordinary decimal string to a fraction exactly."""
    sign = -1 if decimal.startswith('-') else 1
    whole, fractional = decimal.removeprefix('-').split('.')
    return sign * Fraction(int(whole + fractional), 10 ** len(fractional))


def _direction(exact: Fraction, printed: Fraction) -> str:
    """Classify a printed rational against its exact value."""
    if printed == exact:
        return 'EXACT'
    if printed > exact:
        return 'ROUND-UP'
    return 'ROUND-DOWN'


def scan_text(relative: str, text: str) -> ScanResult:
    """Parse all in-scope rational displays in one source string."""
    normalized, offsets = _normalized_with_offsets(text)
    # One character replaces one, so the offsets stand.
    normalized = normalized.replace(_MINUS_SIGN, '-')
    hits: list[DisplayHit] = []
    issues: list[Diagnostic] = []
    for pattern in (_BARE_EQ, _PAREN_EQ):
        for match in pattern.finditer(normalized):
            expr = match.group('expr')
            if '/' not in expr:
                continue
            prefix = normalized[max(0, match.start() - 24) : match.start()]
            if _LOG_PREFIX.search(prefix) or _ARITH_CONT.search(prefix):
                continue
            offset = offsets[match.start()]
            line = text.count('\n', 0, offset) + 1
            display = re.sub(r'\s+', ' ', match.group(0)).strip()
            try:
                exact = eval_expr(expr)
                printed = decimal_fraction(match.group('dec'))
            except (SyntaxError, ValueError, ZeroDivisionError) as error:
                issues.append(
                    Diagnostic(
                        relative,
                        line,
                        f'unexplained display parse: {error}',
                        display,
                    )
                )
                continue
            end_offset = offsets[match.end() - 1] + 1
            line_end = text.find('\n', end_offset)
            if line_end == -1:
                line_end = len(text)
            # A marker belongs to this display only on its physical tail.
            # Looking through normalized newlines lets the next display's
            # ``(truncated)`` marker silently discharge this one.
            tail = text[end_offset:line_end]
            hits.append(
                DisplayHit(
                    path=relative,
                    line=line,
                    display=display,
                    exact=exact,
                    printed=printed,
                    ellipsis=bool(match.group('ellipsis')),
                    truncation_marker=bool(_TRUNC_MARKER.search(tail)),
                    fixture=(relative, display) in FIXTURE_VECTORS,
                )
            )
    return ScanResult(
        hits=tuple(sorted(hits, key=lambda hit: (hit.line, hit.display))),
        issues=tuple(issues),
    )


def _forbidden_irrational(relative: str, text: str) -> list[Diagnostic]:
    """Locate every forbidden old bare irrational equality."""
    normalized, offsets = _normalized_with_offsets(text)
    issues = []
    for label, pattern in _OLD_IRRATIONAL:
        for match in pattern.finditer(normalized):
            offset = offsets[match.start()]
            issues.append(
                Diagnostic(
                    relative,
                    text.count('\n', 0, offset) + 1,
                    f'forbidden bare irrational display ({label})',
                    match.group(0),
                )
            )
    return issues


# ------ irrational certificates


def _sqrt5_enclosure(precision: int) -> tuple[Fraction, Fraction]:
    """Enclose sqrt(5) by integer-square comparison at dyadic precision."""
    denominator = 1 << precision
    numerator = math.isqrt(5 * denominator * denominator)
    lower = Fraction(numerator, denominator)
    upper = Fraction(numerator + 1, denominator)
    if not lower * lower < 5 < upper * upper:
        raise RuntimeError('sqrt(5) integer-square enclosure failed')
    return lower, upper


def _irrational_enclosure(kind: str, precision: int) -> tuple[Fraction, Fraction]:
    """Return an exact rational enclosure for a registered expression."""
    log3_lower, log3_upper = log2_enclosure(3, precision)
    if kind == 'log3_minus_three_halves':
        shift = Fraction(3, 2)
        return log3_lower - shift, log3_upper - shift
    if kind == 'two_log3_minus_three':
        return 2 * log3_lower - 3, 2 * log3_upper - 3
    if kind == 'log5':
        return log2_enclosure(5, precision)
    if kind == 'phi_minus_log3':
        sqrt_lower, sqrt_upper = _sqrt5_enclosure(precision)
        phi_lower = (1 + sqrt_lower) / 2
        phi_upper = (1 + sqrt_upper) / 2
        return phi_lower - log3_upper, phi_upper - log3_lower
    if kind == 'one_plus_log3_minus_log3_sq':
        # f(x) = 1 + x - x^2 is decreasing throughout the L3 interval.
        lower = 1 + log3_upper - log3_upper * log3_upper
        upper = 1 + log3_lower - log3_lower * log3_lower
        return lower, upper
    if kind == 'log3_minus_one':
        return log3_lower - 1, log3_upper - 1
    raise ValueError(f'unknown irrational expression: {kind!r}')


def certify_irrational(kind: str, decimal: str, mode: str) -> IrrationalCertificate:
    """Certify a truncation prefix or strict one-ulp approximation."""
    printed = decimal_fraction(decimal)
    digits = len(decimal.split('.')[1])
    ulp = Fraction(1, 10**digits)
    lower = upper = Fraction(0)
    for precision in (32, 64, 128, 256):
        lower, upper = _irrational_enclosure(kind, precision)
        if mode == 'prefix':
            accepted = lower >= printed and upper < printed + ulp
        elif mode == 'approx':
            accepted = lower > printed - ulp and upper < printed + ulp
        else:
            raise ValueError(f'unknown irrational display mode: {mode!r}')
        if accepted:
            return IrrationalCertificate(True, lower, upper, precision)
    return IrrationalCertificate(False, lower, upper, 256)


# ------ registrations and regression

_OLD_FORMS = (
    ('41/24 = 1.70833', 'ROUND-DOWN'),
    ('7708366599/39367553225 = 0.195805', 'ROUND-DOWN'),
    ('275572872575/7708366599 = 35.75', 'ROUND-UP'),
    ('55/128 = 0.4297', 'ROUND-UP'),
    ('273/640 = 0.4266', 'ROUND-UP'),
    ('149/256 = 0.582', 'ROUND-DOWN'),
    ('174392/500000 = 0.349', 'ROUND-UP'),
    ('162122/500000 = 0.324', 'ROUND-DOWN'),
    ('1385/98 = 14.1327', 'ROUND-UP'),
    ('787/98 = 8.0306', 'ROUND-DOWN'),
    ('2477/821 = 3.02', 'ROUND-UP'),
    ('4435/943 = 4.70', 'ROUND-DOWN'),
    ('13*39/256 = 1.98', 'ROUND-DOWN'),
    ('55\n/128 = 0.4297', 'ROUND-UP'),
    ('55/\n128 = 0.4297', 'ROUND-UP'),
    ('55/128\n= 0.4297', 'ROUND-UP'),
    ('55/128 =\n0.4297', 'ROUND-UP'),
    ('**Bold lead-in.** 55/128 = 0.4297', 'ROUND-UP'),
    ('25167/25000 (= 1.00669', 'ROUND-UP'),
)

_EXACT_FORMS = (
    '1 - 7/4000 = 0.99825',
    '899*64/128000 = 0.4495',
    '4*41/10 = 16.4',
    '149/256 = 0.58203125',
    '**Bold lead-in.** 27/64 = 0.421875',
    '25167/25000 (= 1.00668',
)

_OLD_IRRATIONAL_FORMS = (
    'log2 3 - 3/2 = 0.0849625 bits/step',
    'log2(3)-3/2 = 0.0849625 bits/step',
    '2 L3 - 3 = 0.16992',
    '2 L3 - 3 = 0.16993',
    'log2 5 = 2.3219',
    'phi - L3 = 0.03307',
    '1 + L3 - L3^2 = 0.0728564',
    'L3 - 1 = 0.58496',
)


def regression_errors() -> tuple[str, ...]:
    """Return self-test failures for all parser and exclusion fixtures."""
    errors: list[str] = []
    for needle, expected in _OLD_FORMS:
        result = scan_text('<fixture>', needle)
        hits = [hit for hit in result.hits if not hit.fixture]
        if result.issues:
            errors.append(f'old form raised parse issue: {needle!r}')
        elif len(hits) != 1:
            errors.append(f'old form seen {len(hits)} times: {needle!r}')
        elif hits[0].direction != expected:
            errors.append(
                f'old form {needle!r}: {hits[0].direction}, expected {expected}'
            )
        elif not hits[0].offending:
            errors.append(f'old form would not fail: {needle!r}')
    for needle in _EXACT_FORMS:
        result = scan_text('<fixture>', needle)
        if len(result.hits) != 1 or result.hits[0].direction != 'EXACT':
            errors.append(f'exact nondefect not parsed exactly once: {needle!r}')
        elif result.hits[0].offending:
            errors.append(f'exact nondefect would fail: {needle!r}')
    for needle in OUT_OF_SCOPE:
        if scan_text('<fixture>', needle).hits:
            errors.append(f'out-of-scope form unexpectedly parsed: {needle!r}')
    owner = 'wiki/theory/g2_divergence/b1/L148_kl_ladder_rung3/evidence/main.py'
    for _, label in FIXTURE_VECTORS:
        owner_hits = scan_text(owner, label).hits
        if not owner_hits or not all(hit.fixture for hit in owner_hits):
            errors.append(f'L148 fixture vector not excluded: {label!r}')
        if any(hit.fixture for hit in scan_text('elsewhere.md', label).hits):
            errors.append(f'fixture exclusion leaked off owner path: {label!r}')
    for needle in _OLD_IRRATIONAL_FORMS:
        if not _forbidden_irrational('<fixture>', needle):
            errors.append(f'old irrational form would not fail: {needle!r}')
    for site in REGISTERED_IRRATIONAL:
        certificate = certify_irrational(site.kind, site.decimal, site.mode)
        if not certificate.accepted:
            errors.append(f'irrational certificate failed: {site.text!r}')
    return tuple(errors)


def _verify_repaired_sites(
    root: pathlib.Path, hits: tuple[DisplayHit, ...]
) -> list[Diagnostic]:
    """Verify byte presence, exact direction, and parser visibility."""
    issues: list[Diagnostic] = []
    for site in REPAIRED_SITES:
        path = root / site.path
        if not path.is_file():
            issues.append(Diagnostic(site.path, 0, 'registered site file missing'))
            continue
        text = path.read_text(encoding='utf-8')
        actual = text.count(site.text)
        if actual != site.count:
            issues.append(
                Diagnostic(
                    site.path,
                    0,
                    f'repaired bytes occur {actual} times, expected {site.count}',
                    site.text,
                )
            )
        try:
            direction = _direction(eval_expr(site.expr), decimal_fraction(site.decimal))
        except (SyntaxError, ValueError, ZeroDivisionError) as error:
            issues.append(
                Diagnostic(site.path, 0, f'register arithmetic failed: {error}')
            )
            continue
        if direction != site.direction:
            issues.append(
                Diagnostic(
                    site.path,
                    0,
                    f'register says {site.direction}, arithmetic says {direction}',
                    site.text,
                )
            )
        if site.parsed_display is not None:
            parsed = sum(
                hit.path == site.path and hit.display == site.parsed_display
                for hit in hits
            )
            if parsed != site.count:
                issues.append(
                    Diagnostic(
                        site.path,
                        0,
                        f'parser sees repaired display {parsed} times, '
                        f'expected {site.count}',
                        site.parsed_display,
                    )
                )
    return issues


def _verify_irrational_sites(root: pathlib.Path) -> list[Diagnostic]:
    """Verify all registered irrational bytes and exact certificates."""
    issues: list[Diagnostic] = []
    for site in REGISTERED_IRRATIONAL:
        path = root / site.path
        if not path.is_file():
            issues.append(Diagnostic(site.path, 0, 'irrational site file missing'))
            continue
        text = path.read_text(encoding='utf-8')
        actual = text.count(site.text)
        if actual != site.count:
            issues.append(
                Diagnostic(
                    site.path,
                    0,
                    f'irrational bytes occur {actual} times, expected {site.count}',
                    site.text,
                )
            )
        certificate = certify_irrational(site.kind, site.decimal, site.mode)
        if not certificate.accepted:
            issues.append(
                Diagnostic(
                    site.path, 0, 'irrational digit certificate failed', site.text
                )
            )
    return issues


def audit_display_extinction(
    root: PathLike, *, require_registered: bool = True
) -> DisplayReport:
    """Audit every ``.md`` and ``.py`` byte below the mathematics root and the library root.

    A library canonical -- the ``.md`` at a held PDF's stem in its
    ``library/<folder>/``, the paper's own words in full -- is not
    swept, nor is any path with a dot-directory part, such as the
    converter's record files under ``.convert/``. Nor is an evidence
    asset, any file under an ``assets`` folder below an ``evidence``
    folder, an input or a byte-exact copy the wiki's settings also leave out.
    """
    repository = pathlib.Path(root).expanduser().resolve()
    math_root = repository / MATH_DIR
    if not math_root.is_dir():
        return DisplayReport(
            0,
            (),
            (Diagnostic(MATH_DIR, 0, f'No corpus root at: {math_root}'),),
        )
    library_root = repository / LIBRARY_DIR
    hits: list[DisplayHit] = []
    issues: list[Diagnostic] = []
    files = 0
    for path in readable_files(repository):
        if path.suffix not in _SUFFIXES or not (
            path.is_relative_to(math_root) or path.is_relative_to(library_root)
        ):
            continue
        # a dot directory holds tool records (the converter's .convert/), not pages
        if any(part.startswith('.') for part in path.relative_to(repository).parts):
            continue
        # an evidence asset is an input or a byte-exact copy, not a page
        parts = path.relative_to(repository).parts
        if 'evidence' in parts and 'assets' in parts[parts.index('evidence') + 1 : -1]:
            continue
        # a library canonical is the paper's own text, not a page
        if is_library_canonical(repository, path):
            continue
        files += 1
        relative = path.relative_to(repository).as_posix()
        try:
            text = path.read_text(encoding='utf-8')
        except UnicodeDecodeError as error:
            issues.append(Diagnostic(relative, 0, f'UTF-8 decode failed: {error}'))
            continue
        result = scan_text(relative, text)
        hits.extend(result.hits)
        issues.extend(result.issues)
        issues.extend(_forbidden_irrational(relative, text))
    for error in regression_errors():
        issues.append(Diagnostic('<regression>', 0, error))
    ordered_hits = tuple(
        sorted(hits, key=lambda hit: (hit.path, hit.line, hit.display))
    )
    if require_registered:
        issues.extend(_verify_repaired_sites(repository, ordered_hits))
        issues.extend(_verify_irrational_sites(repository))
    return DisplayReport(
        files_swept=files,
        hits=ordered_hits,
        issues=tuple(
            sorted(issues, key=lambda issue: (issue.path, issue.line, issue.message))
        ),
    )
