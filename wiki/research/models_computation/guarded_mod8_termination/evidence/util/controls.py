"""Exact cycle, semantic-label, exit-rank and rejection controls; no solver."""
import check
import srs


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def labelled(word, modulus):
    if modulus == 1:
        return tuple((letter, None) for letter in word)
    return srs.label_word(word, 0, modulus)[0]


def edge(left, right, rules):
    for lhs, rhs in rules:
        for position in range(len(left) - len(lhs) + 1):
            if left[position:position + len(lhs)] == lhs:
                if left[:position] + rhs + left[position + len(lhs):] == right:
                    return True
    return False


def check_cycle(words, groups, modulus):
    require(words[0] == words[-1], 'the proposed control is not a cycle')
    rules = [rule for group in groups.values() for rule in group]
    for left, right in zip(words, words[1:]):
        require(edge(labelled(left, modulus), labelled(right, modulus), rules),
                ('missing control edge', modulus, left, right))


minus = {'A': srs.rules_of(srs.A_RULES),
         'B': srs.rules_of(srs.B_RULES),
         'D': srs.rules_of([('fR', 'R'), ('tR', '1R')])}
minus_cycle = ['LftR', 'Lf1R', 'L0tR', 'LttR', 'Lt1R', 'L2fR', 'LftfR', 'LftR']
for modulus in (4, 8, 16):
    groups = srs.label_system(minus, modulus)
    groups['D'] = [rule for rule in groups['D']
                   if rule[0][0][0] != 't' or (2 * rule[0][0][1] + 1) % 8 != 1]
    check_cycle(minus_cycle, groups, modulus)
print('PASS: the seven-edge guarded 3x-1 cycle at moduli 4,8,16.')


def numeral(n):
    return 'L' + ''.join('ft'[int(bit)] for bit in bin(n)[3:]) + 'R'


five = srs.system('TOdd8_5p1', drop=('tttR',))
five_cycle = [numeral(17)]
for source in (17, 43, 108, 54, 27, 68, 34):
    current = tuple(five_cycle[-1])
    require(''.join(current) == numeral(source), ('wrong source', source))
    selected = [(lhs, rhs) for lhs, rhs in five['D'] if current[-len(lhs):] == lhs]
    require(len(selected) == 1, ('dynamic rule count', source))
    lhs, rhs = selected[0]
    current = current[:-len(lhs)] + rhs
    five_cycle.append(''.join(current))
    for _ in range(1000):
        next_word = None
        for left, right in five['A'] + five['B']:
            for position in range(len(current) - len(left) + 1):
                if current[position:position + len(left)] == left:
                    next_word = current[:position] + right + current[position + len(left):]
                    break
            if next_word is not None:
                break
        if next_word is None:
            break
        current = next_word
        five_cycle.append(''.join(current))
    else:
        raise RuntimeError('finite control normalization bound exhausted')
    require(''.join(current) == numeral(srs.shortcut_T5p1(source)), ('wrong target', source))
for modulus in (1, 16):
    groups = srs.unlabel_system(five) if modulus == 1 else srs.label_system(five, modulus)
    check_cycle(five_cycle, groups, modulus)
print(f'PASS: the {len(five_cycle)-1}-edge 5x+1 cycle, unlabelled and modulo 16.')

base = srs.system('TOdd8', drop=('tttR',))
groups = srs.label_system(base, 16)
require({name: len(rules) for name, rules in groups.items()} == {'A': 96, 'B': 3, 'D': 64},
        'wrong exact labelled system')
require(len(srs.alphabet(groups)) == 97, 'wrong alphabet size')
for group in base.values():
    for left, right in group:
        residues = (0,) if left[0] == 'L' else range(16)
        for residue in residues:
            require(srs.label_word(left, residue, 16)[1] == srs.label_word(right, residue, 16)[1],
                    ('semantic model does not preserve outgoing state', left, right, residue))
print('PASS: 163 rules, 97 symbols, and equal outgoing semantic residues.')

for reversed_system in (False, True):
    current = srs.reverse_system(groups) if reversed_system else groups
    rules = [rule for group in current.values() for rule in group]
    for kind in ('arctic', 'natural'):
        interpretation = {}
        for symbol in srs.alphabet(current):
            letter, residue = symbol
            weight = int(letter == 'R' and residue % 8 != 7)
            interpretation[symbol] = ([[weight, None], [None, 0]] if kind == 'arctic'
                                      else [[1, weight], [0, 1]])
        checker = check.check_arctic if kind == 'arctic' else check.check_natural
        ok, strict = checker(interpretation, rules, rules, 'top')
        expected = [rule for rule in groups['D']
                    if len(rule[0]) == 2 and rule[0][0] in (('f', 7), ('f', 15))]
        if reversed_system:
            expected = [(tuple(reversed(left)), tuple(reversed(right))) for left, right in expected]
        require(ok and set(strict) == set(expected), ('exit rank', kind, reversed_system, ok, strict))
        malformed = {symbol: [row[:] for row in matrix] for symbol, matrix in interpretation.items()}
        malformed[next(iter(malformed))][0][0] = -1
        require(not checker(malformed, rules, [], 'top')[0], 'negative entry accepted')
print('PASS: exactly two exit rules are strict in both semirings and orientations; negative entries rejected.')

zero = {symbol: [[0, None], [None, 0]] for symbol in srs.alphabet(groups)}
ok, strict = check.check_arctic(zero, [rule for group in groups.values() for rule in group], groups['B'], 'top')
require(ok and not strict, 'weak identity matrices unexpectedly make a B rule strict')
print('PASS: a weak identity interpretation supplies no strict B certificate.')
