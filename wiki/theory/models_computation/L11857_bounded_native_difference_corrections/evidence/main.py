"""L11857: eight exact correction games and positive native witnesses.

Default and --quick have identical coverage. Python integers and fractions;
tools.Checker and evidence_parser are the only non-stdlib dependencies.
No files or network. About a second, one thread. The analytic proof supplies
the all-budget statement; this does not test all positive native sources.
"""

from fractions import Fraction

from tools import Checker, evidence_parser


def need(ok, reason):
    if not ok:
        raise ArithmeticError(reason)


def check_budget(bound):
    length = 1
    while 9 ** (length - 1) <= 17 * (bound + 1) * 8 ** (length - 1):
        length += 1
    states = set(range(-bound, bound + 1))
    first_empty = None
    for n in range(length):
        difference = 1 if n % 2 == 0 else -1
        next_states = set()
        for b in states:
            for digit in (0, 1):
                numerator = 9 * b + digit - difference
                if numerator % 8 == 0 and -bound <= numerator // 8 <= bound:
                    next_states.add(numerator // 8)
        states = next_states
        if not states and first_empty is None:
            first_empty = n + 1
    need(not states, 'no bounded integer correction survives the proof window')
    word = [n % 2 for n in range(length + 1)]
    offset, power9, power8 = 0, 1, 1
    for digit in word:
        offset = 9 * offset + digit * power8
        power9 *= 9
        power8 *= 8
    source = (-offset * pow(power9, -1, power8)) % power8 or power8
    g = source
    increments = []
    for digit in word:
        need((9 * g + digit) % 8 == 0 and g > 0, 'same positive native source')
        increments.append((g + digit) // 8)
        g = (9 * g + digit) // 8
    for n in range(length):
        difference = 1 if n % 2 == 0 else -1
        need(
            8 * increments[n + 1] - 9 * increments[n] == difference,
            'actual alternating first differences',
        )
        x = Fraction(-difference, 17)
        need(8 * (-x) - 9 * x == difference, 'rational comparison only')
    need(
        all((1 - 9 * e - 8 * f) % 17 != 0 for e in (0, 1) for f in (0, 1)),
        'two-phase context obstruction',
    )
    return length, first_empty


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    budgets = (0, 1, 4, 16, 64, 256, 1024, 4096)
    expected = ((26, 2), (31, 2), (39, 2), (50, 3), (61, 3), (73, 4), (84, 6), (96, 8))
    for bound, result in zip(budgets, expected):
        try:
            actual = check_budget(bound)
            need(actual == result, 'exact proof and first-empty lengths')
        except Exception as error:
            checker.check(f'B={bound}', False, repr(error))
        else:
            checker.check(f'B={bound}', True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
