"""Check actual rewrite cycles in both named controls; no solver or search grid."""
import srs
import check

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def label(word, modulus):
    return srs.label_word(tuple(word), 1, modulus)[0]

def one_step(left, right, groups):
    matches = []
    for group, rules in groups.items():
        for a, b in rules:
            for offset in range(len(left) - len(a) + 1):
                if left[offset:offset + len(a)] == a:
                    if left[:offset] + b + left[offset + len(a):] == right:
                        matches.append(group)
    require(bool(matches), ('missing control rewrite', left, right))
    return set(matches)

def canonical(number):
    return 'L' + ''.join(('ft'[int(b)] for b in bin(number)[3:])) + 'R'

def rewritten(word, rules):
    for a, b in rules:
        for offset in range(len(word) - len(a) + 1):
            if word[offset:offset + len(a)] == a:
                return word[:offset] + b + word[offset + len(a):]
    return None

def run():
    base = {'A': srs.rules_of(srs.A_RULES), 'B': srs.rules_of(srs.B_RULES), 'D': srs.rules_of([('fR', 'R'), ('tR', '1R')])}
    words = ('LftR', 'Lf1R', 'L0tR', 'LttR', 'Lt1R', 'L2fR', 'LftfR', 'LftR')
    for modulus in (4, 8, 16):
        groups = srs.label_system(base, modulus)
        groups['D'] = [r for r in groups['D'] if not (r[0][0][0] == 't' and r[0][0][1] % 4 == 0)]
        used = set()
        for left, right in zip(words, words[1:]):
            used |= one_step(label(left, modulus), label(right, modulus), groups)
        require({'B', 'D'} <= used, 'control cycle must use both removal groups')
        print(f'3x-1: M={modulus}, 7 exact labelled rewrites close the cycle: PASS')
    require([srs.shortcut_T3m1(n) for n in (5, 7, 10)] == [7, 10, 5], '3x-1 values')
    cycle = (17, 43, 108, 54, 27, 68, 34, 17)
    require([srs.shortcut_T5p1(n) for n in cycle[:-1]] == list(cycle[1:]), '5x+1 values')
    base5 = srs.system('TOdd8_5p1', drop=('tttR',))
    for modulus in (1, 16):
        groups = srs.unlabel_system(base5) if modulus == 1 else srs.label_system(base5, modulus)

        def encode(word):
            return tuple(((s, None) for s in word)) if modulus == 1 else label(word, modulus)
        edges = 0
        used_b = False
        for start, stop in zip(cycle, cycle[1:]):
            current = encode(canonical(start))
            target = encode(canonical(stop))
            current = rewritten(current, groups['D'])
            require(current is not None, 'missing 5x+1 dynamic rule')
            edges += 1
            for _ in range(1000):
                if current == target:
                    break
                nxt = rewritten(current, groups['A'])
                if nxt is None:
                    nxt = rewritten(current, groups['B'])
                    used_b = True
                require(nxt is not None, '5x+1 normalization stuck')
                current = nxt
                edges += 1
            require(current == target, '5x+1 normalization cap exhausted')
        require(used_b, '5x+1 cycle must use B')
        print(f'5x+1: M={modulus}, {edges} exact rewrites close the cycle: PASS')
    groups = srs.label_system(srs.system('TOdd8', drop=('tttR',)), 16)
    interpretation = {s: [[0, 0, 0], [0, 0, 0], [None, None, 0]] for s in srs.alphabet(groups)}
    ok, done = check.check_arctic(interpretation, [r for rr in groups.values() for r in rr], groups['B'], 'top')
    require(ok and (not done), 'equal finite matrices must not satisfy strict B removal')
    print('Negative checker case: weak zero matrices rejected as strict all-B witness: PASS')
if __name__ == '__main__':
    run()
