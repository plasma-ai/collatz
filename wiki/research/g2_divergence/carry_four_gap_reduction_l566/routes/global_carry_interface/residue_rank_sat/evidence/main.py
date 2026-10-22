"""Exact certificates and finite controls for the positive-word SAT route.

Run from the repository root with uv run --no-sync python and this path.
Dependencies: stdlib and tools. No files are written; --quick and default
perform the same checks. Expected runtime: a few seconds. The simulation
proof covers all B; this driver checks the B=1,2 rule catalogues, every valid mixed word
of length at most four, and a finite actual-step grid. It also replays
rational obstructions and complete local/graph certificates. It proves neither
depth-two termination nor all-depth divergence exclusion.
"""

from __future__ import annotations

import json
from fractions import Fraction
from itertools import product
from pathlib import Path

from util.affine_cost import inequalities
from util.binary_window import window_identity
from util.rewrites import (
    BASE,
    LEFT,
    LETTERS,
    RIGHT,
    affine,
    annotate,
    applications,
    binary,
    macro_step,
    rank_one,
    rules,
    valid,
    value,
)
from util.terminal_cost import target_rows, terminal_dual_valid, terminal_inequalities
from util.transducer import (
    Envelope,
    advance,
    bits,
    envelope_errors,
    graph,
    odd_output,
    start,
)
from util.typed_bounds import (
    AffineMap,
    check_interpretation,
    rank as typed_rank,
    scalar_bound,
    strict_calibration,
)

from tools import Checker, evidence_parser


def step(n: int) -> int:
    """Shortcut +1 map, including signed controls."""
    return (3 * n + 1) // 2 if n % 2 else n // 2


def depth(n: int) -> int:
    """Valuation of a nonzero n+1."""
    y = n + 1
    if not y:
        raise ValueError('infinite valuation')
    return (y & -y).bit_length() - 1


def dual_valid(data: dict) -> bool:
    """Replay the rational identity from its rows; no solver is used."""
    rows = {row.name: row for row in inequalities(2)}
    expected = {
        name
        for name in rows
        if name.startswith(('left_', 'odd_', 'even_', 'exchange_'))
    }
    if data.get('bound') != 2 or data.get('kind') != 'relative_cone':
        return False
    if (
        len(data['productive_rows']) != len(expected)
        or set(data['productive_rows']) != expected
    ):
        return False
    total: dict[str, Fraction] = {}
    for name in data['productive_rows']:
        for key, coefficient in rows[name].coefficients.items():
            total[key] = total.get(key, Fraction(0)) + coefficient
    for name, text in data['multipliers'].items():
        if name not in rows:
            return False
        multiplier = Fraction(text)
        if multiplier < 0:
            return False
        for key, coefficient in rows[name].coefficients.items():
            total[key] = total.get(key, Fraction(0)) + multiplier * coefficient
    return bool(expected) and all(coefficient == 0 for coefficient in total.values())


def affine_parity(word: str) -> tuple[int, int, int]:
    """Return k,h,c with T_word(x)=(3**k*x+c)/2**h."""
    ones = carry = 0
    for t, bit in enumerate(word):
        if bit == '1':
            ones += 1
            carry = 3 * carry + 2**t
    return ones, len(word), carry


def capped(word: str, bound: int) -> bool:
    """Every odd run has length at most bound."""
    return '1' * (bound + 1) not in word


def inverse_surgery_checks(checks: Checker) -> None:
    """Small exhaustive slope grids and an arbitrarily extendable integer family."""
    maximal = positive = True
    tested = 0
    for bound, repetitions in ((2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1)):
        word = ('1' * bound + '0') * repetitions
        k, horizon, carry = affine_parity(word)
        slope = Fraction(3**k, 2**horizon)
        # Actual prefix cylinder: the complete affine integrality congruence
        # forces every preceding parity by reducing modulo smaller powers of 2.
        residue = (-carry * pow(3**k, -1, 2**horizon)) % 2**horizon
        n = 6**horizon + (residue - 6**horizon) % 2**horizon
        y = (3**k * n + carry) // 2**horizon
        actual = n
        for bit in word:
            positive &= actual % 2 == int(bit) and depth(actual) <= bound
            actual = step(actual)
        positive &= actual == y and y % 3 == 1
        for length in range(1, horizon + 1):
            for bits in product('01', repeat=length - 1):
                candidate = ''.join(bits) + '0'
                if not capped(candidate, bound):
                    continue
                ell, h, c = affine_parity(candidate)
                gain = Fraction(3**ell, 2**h)
                maximal &= gain <= slope and ((gain == slope) == (candidate == word))
                predecessor = Fraction(2**h * y - c, 3**ell)
                positive &= predecessor >= n
                tested += 1
    checks.check(
        'inverse surgery: maximal capped growth over each complete finite grid',
        maximal and tested == 652,
    )
    checks.check(
        'inverse surgery: actual positive cylinders have no smaller same-horizon predecessor',
        positive,
    )
    print(f'  inverse surgery: {tested} capped endpoint-zero words')

    completions = True
    for repetitions in range(1, 4):
        word = '110' * repetitions
        k, horizon, carry = affine_parity(word)
        period = 2 * 3 ** (k - 1)
        # A complete unit-group search at these small k only. The prose gives
        # the elementary existence argument for every k, with no search bound.
        exponents = [
            e for e in range(period) if (pow(2, horizon + e, 3**k) - carry) % 3**k == 0
        ]
        completions &= len(exponents) == 1
        if not exponents:
            continue
        e = exponents[0] + period
        n = (2 ** (horizon + e) - carry) // 3**k
        while n < 6**horizon:
            e += period
            n = (2 ** (horizon + e) - carry) // 3**k
        actual = n
        for bit in word:
            completions &= actual % 2 == int(bit) and depth(actual) <= 2
            actual = step(actual)
        completions &= actual == 2**e and n >= 6**horizon
        # The rest is the explicit halving tail, then the cycle 1,2.
        completions &= e >= 2
    checks.check(
        'inverse surgery: positive whole-survivor completions, r=1..3', completions
    )


def word_checks(checks: Checker, bound: int) -> None:
    """Exhaust literal rules on every small mixed word, not just binaries."""
    modulus = 2 ** (bound + 1)
    catalogue = rules(bound)
    checks.check(
        f'B={bound}: distinct rule count 8M+1', len(set(catalogue)) == 8 * modulus + 1
    )
    algebra = label = guard = True
    for rule in catalogue:
        lhs = ''.join(c for _, c in rule.lhs if c not in '<>')
        rhs = ''.join(c for _, c in rule.rhs if c not in '<>')
        if rule.kind == 'exchange':
            q = rule.lhs[0][0]
            algebra &= affine(lhs) == affine(rhs)
            label &= rule.lhs == annotate(lhs, modulus, q)
            label &= rule.rhs == annotate(rhs, modulus, q)
        elif rule.kind == 'left':
            algebra &= value(rule.lhs[1:]) == value(rule.rhs[1:])
            label &= rule.lhs == (LEFT, *annotate(lhs, modulus))
            label &= rule.rhs == (LEFT, *annotate(rhs, modulus))
        else:
            q = rule.lhs[0][0]
            guard &= rule.lhs[-1] == RIGHT and rule.rhs[-1] == RIGHT
            if rule.kind == 'odd':
                guard &= (2 * q + 1) % modulus != modulus - 1
                label &= rule.rhs == ((q, '2'), RIGHT)
            else:
                guard &= rule.lhs == ((q, 'f'), RIGHT) and rule.rhs == (RIGHT,)
    checks.check(f'B={bound}: affine exchange identities and exact left value', algebra)
    checks.check(f'B={bound}: incoming/internal labels and boundaries', label)
    retained = {r.lhs[0][0] for r in catalogue if r.kind == 'odd'}
    checks.check(
        f'B={bound}: terminal guard excludes exactly two incoming labels',
        guard and retained == set(range(modulus)) - {modulus // 2 - 1, modulus - 1},
    )

    count = rewrites = 0
    local = calibrated = simulated = True
    for length in range(5):
        for letters in product(LETTERS, repeat=length):
            word = annotate(''.join(letters), modulus)
            count += 1
            n = value(word)
            for rule, new in applications(word, catalogue):
                rewrites += 1
                local &= valid(new, modulus)
                local &= value(new) == (step(n) if rule.kind in ('odd', 'even') else n)
                if bound == 1:
                    calibrated &= rank_one(new) < rank_one(word)
            successor, trace = macro_step(word, bound)
            forbidden = n == 1 or (n % modulus == modulus - 1)
            simulated &= (successor is None) == forbidden
            if successor is not None:
                simulated &= value(successor) == step(n) and valid(successor, modulus)
            simulated &= all(valid(w, modulus) for _, w in trace)
    checks.check(
        f'B={bound}: complete mixed-word grid through length four', count == 781
    )
    checks.check(
        f'B={bound}: every local rewrite projects and preserves valid labels', local
    )
    checks.check(
        f'B={bound}: auxiliary preparation gives exactly the guarded T step', simulated
    )
    if bound == 1:
        checks.check(
            'B=1: lexicographic N^3 rank decreases on every tested rewrite', calibrated
        )
    print(f'  B={bound}: {count} words, {rewrites} literal applications')


def typed_bound_checks(checks: Checker) -> None:
    """Check complete local certificates, their formulas, and boundary failures."""
    maps, right = scalar_bound(1)
    checks.check(
        'typed B=1: every scalar coercive certificate inequality',
        not check_interpretation(1, maps, right, coercive=True),
    )
    strict_maps, strict_right = strict_calibration()
    checks.check(
        'typed B=1: every two-coordinate strict-left certificate inequality',
        not check_interpretation(1, strict_maps, strict_right, coercive=False),
    )
    formula = weak = strict_formula = True
    count = applications_count = 0
    for length in range(5):
        for letters in product(LETTERS, repeat=length):
            word = annotate(''.join(letters), 4)
            count += 1
            n = value(word)
            trits = sum(BASE[c] == 3 for _, c in word)
            binaries = len(word) - trits
            rank = typed_rank(word, maps, right, 4)
            formula &= rank == binaries + 2 * trits + n % 2
            strict_formula &= typed_rank(word, strict_maps, strict_right, 4) == (
                (5 if n % 2 else 3) * n + trits
            )
            for _, successor in applications(word, rules(1)):
                applications_count += 1
                weak &= typed_rank(successor, maps, right, 4) <= rank
    checks.check(
        'typed B=1: both exact rank formulas on 781 mixed words',
        formula and strict_formula and count == 781,
    )
    checks.check(
        'typed B=1: all 1216 mixed-word applications weakly decrease',
        weak and applications_count == 1216,
    )
    binary_growth = True
    for n in range(1, 513):
        word = binary(n, 4)
        rank = typed_rank(word, maps, right, 4)
        binary_growth &= rank >= len(word) and n <= 2 ** (rank + 1) - 1
    checks.check('typed B=1: binary coercivity on n=1..512', binary_growth)
    maps2, right2 = scalar_bound(2)
    checks.check(
        'typed B=2: scalar extension fails at the actual step 3 to 5',
        bool(check_interpretation(2, maps2, right2, coercive=True))
        and typed_rank(annotate('t', 8), maps2, right2, 8) == 2
        and typed_rank(annotate('2', 8), maps2, right2, 8) == 3,
    )
    checks.check(
        'typed boundary negative control: erasing right charges is rejected',
        bool(
            check_interpretation(1, maps, dict.fromkeys(range(4), (0,)), coercive=True)
        ),
    )
    zero = {(q, c): AffineMap(((1,),), (0,)) for q in range(4) for c in LETTERS}
    checks.check(
        'typed coercivity negative control: a constant weak rank is rejected',
        bool(
            check_interpretation(1, zero, dict.fromkeys(range(4), (0,)), coercive=True)
        ),
    )


def terminal_charge_checks(checks: Checker) -> None:
    """Replay the terminal-charge dual and separate it from full invariance."""
    path = Path(__file__).resolve().parents[8] / (
        'wiki/theory/g2_divergence/L921_terminal_affine_prefix_rank_obstruction/'
        'evidence/assets/terminal_affine_dual.json'
    )
    data = json.loads(path.read_text())
    rows = terminal_inequalities(2)
    checks.check(
        'terminal-affine cone: 96 variables, 223 rows, 43 exact targets',
        len(rows) == 223
        and len({k for r in rows for k in r.coefficients}) == 96
        and len(target_rows(rows)) == 43,
    )
    checks.check(
        'terminal-affine cone: exact nonnegative rational identity',
        terminal_dual_valid(data),
    )
    altered = json.loads(json.dumps(data))
    first = next(iter(altered['multipliers']))
    altered['multipliers'][first] = str(Fraction(altered['multipliers'][first]) + 1)
    checks.check(
        'terminal-affine dual: changed multiplier rejected',
        not terminal_dual_valid(altered),
    )
    altered = json.loads(json.dumps(data))
    altered['target_rows'].pop()
    checks.check(
        'terminal-affine dual: missing target row rejected',
        not terminal_dual_valid(altered),
    )
    indicator = {f'h_b_{q}': int(q != 7) for q in range(8)}
    weak = all(
        sum(c * indicator.get(k, 0) for k, c in r.coefficients.items()) >= 0
        for r in rows
    )
    checks.check(
        'terminal-affine cone does not force all drops zero: 14 to 7 indicator',
        weak and indicator['h_b_6'] == 1 and indicator['h_b_7'] == 0 and step(14) == 7,
    )
    print(
        f'  terminal-affine dual: {len(data["multipliers"])} nonzero rational weights'
    )


def canonical_checks(checks: Checker) -> None:
    """Exact actual-step identities and a complete signed-envelope certificate."""
    root = Path(__file__).resolve().parents[8]
    window_assets = root / (
        'wiki/theory/g2_divergence/L923_canonical_binary_window_rank_obstruction/'
        'evidence/assets'
    )
    for memory, label in ((3, 'three'), (4, 'four')):
        data = json.loads((window_assets / f'window_{label}.json').read_text())
        checks.check(
            f'canonical binary costs: exact signed-window identity at memory {label}',
            data.get('memory') == memory and window_identity(data),
        )
    changed = json.loads(json.dumps(data))
    changed['step_multipliers']['2'] = str(
        Fraction(changed['step_multipliers']['2']) + 1
    )
    checks.check(
        'canonical binary dual: changed multiplier rejected',
        not window_identity(changed),
    )
    path = root / (
        'wiki/theory/g2_divergence/L924_signed_binary_envelope_bound/'
        'evidence/assets/depth_one_envelope.json'
    )
    data = json.loads(path.read_text())
    model = Envelope.read(data)
    errors = envelope_errors(data)
    checks.check(
        'signed B=1 envelope: every exact graph inequality',
        (model.bound, model.memory, model.dimension, model.prefix_length)
        == (1, 1, 2, 2)
        and not errors,
        str(errors[:3]),
    )
    checks.check(
        'signed B=1 envelope: exact formula and coercivity on n=1..4096',
        all(
            model.component_rank(1, n) == n.bit_length() - 1 + 2 * (n % 2)
            and model.rank(n) == n.bit_length() + n % 2
            for n in range(1, 4097)
        ),
    )
    checks.check(
        'signed envelope coupling: each component alone fails on an actual B=1 step',
        model.component_rank(0, 5) < model.component_rank(0, 8)
        and model.component_rank(1, 2) < model.component_rank(1, 1),
    )
    arithmetic = all(
        sum(b * 2**i for i, b in enumerate(odd_output(n))) == step(n)
        and odd_output(n)[-1] == 1
        for n in range(1, 2048, 2)
    )
    for bound in (1, 2, 3):
        prefix_length, memory = bound + 1, bound
        modulus = 2**prefix_length
        for n in range(2 ** (prefix_length - 1) + 1, 2048, 2):
            if n % modulus == modulus - 1:
                continue
            _, output, state = start(n % modulus, memory, prefix_length)
            root_state, states, _ = graph(n % modulus, memory, prefix_length)
            arithmetic &= state == root_state
            emitted = list(output)
            for digit in bits(n)[prefix_length:]:
                b, state = advance(state, digit, memory)
                emitted.append(b)
                arithmetic &= state in states
            arithmetic &= state[0] % 2 == 1 and state[2] in (1, 2)
            emitted.extend(bits(state[2]))
            arithmetic &= sum(b * 2**i for i, b in enumerate(emitted)) == step(n)
    checks.check(
        'canonical carry transducer: exact odd outputs below 2048 and B=1..3 graphs',
        arithmetic,
    )
    changed = json.loads(json.dumps(data))
    key = next(iter(changed['potentials']['1:0']))
    changed['potentials']['1:0'][key] = str(
        Fraction(changed['potentials']['1:0'][key]) + 1000
    )
    checks.check(
        'signed envelope: changed potential rejected', bool(envelope_errors(changed))
    )
    changed = json.loads(json.dumps(data))
    changed['potentials']['1:0'].pop(key)
    checks.check(
        'signed envelope: missing reachable state rejected',
        bool(envelope_errors(changed)),
    )
    changed = json.loads(json.dumps(data))
    changed['cost'][0][0][0] = '0'
    checks.check(
        'signed envelope: absent baseline growth rejected',
        bool(envelope_errors(changed)),
    )
    rejected = False
    try:
        model.finish(0, 0, (0, 0, 0))
    except ValueError:
        rejected = True
    checks.check('canonical positive boundary: a zero final bit is rejected', rejected)


def main() -> int:
    """Check each declared finite obligation and propagate failure."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    for bound in (1, 2):
        word_checks(checks, bound)
    simulated = True
    for bound in (1, 2, 3):
        modulus = 2 ** (bound + 1)
        for n in range(1, 513):
            successor, trace = macro_step(binary(n, modulus), bound)
            stopped = n == 1 or n % modulus == modulus - 1
            simulated &= (successor is None) == stopped
            simulated &= all(valid(w, modulus) for _, w in trace)
            if successor is not None:
                simulated &= value(successor) == step(n)
    checks.check(
        'actual binary inputs 1..512, B=1..3: exact step or correct guard', simulated
    )

    cycle = [5, 7, 10]
    signed = [-5, -7, -10]
    checks.check(
        'sign boundary: +3x-1 positive cycle and negative +1 conjugate',
        [(3 * x - 1) // 2 if x % 2 else x // 2 for x in cycle] == cycle[1:] + cycle[:1]
        and [step(x) for x in signed] == signed[1:] + signed[:1],
    )
    checks.check(
        'sign boundary: conjugate depth uses x-1; unchanged x+1 fails at 7',
        [depth(x - 2) for x in (5, 7)] == [2, 1] and depth(7) == 3,
    )
    pump = True
    for k in range(3, 13):
        for m in range(1, 9):
            x = 2 ** (k + 3) * m - 5
            trajectory = [x]
            for _ in range(3):
                trajectory.append(step(trajectory[-1]))
            pump &= trajectory == [
                x,
                3 * 2 ** (k + 2) * m - 7,
                9 * 2 ** (k + 1) * m - 10,
                9 * 2**k * m - 5,
            ]
            pump &= [a % 2 for a in trajectory[:3]] == [1, 1, 0]
            pump &= max(depth(a) for a in trajectory[:3]) <= 2
            pump &= trajectory[-1] > x and trajectory[-1] % 2**k == x % 2**k
    checks.check(
        'positive 110 pump: growing endpoint with identical fixed residue', pump
    )
    checks.check(
        'empty word is the sole word for 1; no rule applies',
        value(()) == 1 and not applications((), rules(2)),
    )
    checks.check(
        'all digit functions strictly increase a positive prefix',
        all(BASE[c] >= 2 for c in LETTERS),
    )
    data = json.loads(
        (
            Path(__file__).resolve().parents[8]
            / 'wiki/theory/g2_divergence/L919_affine_prefix_rank_rigidity'
            / 'evidence/assets/affine_prefix_dual.json'
        ).read_text()
    )
    checks.check(
        'depth-two affine-prefix costs: exact dual identity and complete rule scope',
        dual_valid(data),
    )
    checks.check(
        'dual identity dimensions: 80 variables, 207 rows, 127 rule slacks',
        len({name for row in inequalities(2) for name in row.coefficients}) == 80
        and len(inequalities(2)) == 207
        and len(data['productive_rows']) == 127,
    )
    altered = json.loads(json.dumps(data))
    first = next(iter(altered['multipliers']))
    altered['multipliers'][first] = str(Fraction(altered['multipliers'][first]) + 1)
    checks.check(
        'dual negative control: a changed multiplier is rejected',
        not dual_valid(altered),
    )
    inverse_surgery_checks(checks)
    typed_bound_checks(checks)
    terminal_charge_checks(checks)
    canonical_checks(checks)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
