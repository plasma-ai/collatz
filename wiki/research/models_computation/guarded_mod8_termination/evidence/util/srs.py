"""String rewriting systems of Yolcu-Aaronson-Heule (YAH 2021) and variants.

Symbols: 'f','t' binary digits 0_2,1_2; '0','1','2' ternary digits;
'L' left marker (constant 1), 'R' right marker (identity).
A string L a1..ak R has value Gamma = a_k(...a_1(1)), with f(x)=2x, t(x)=2x+1,
i(x)=3x+i.  Rules are pairs (lhs, rhs) of tuples of symbols.

Labelled symbols: (sym, q) where q = prefix value mod M before the symbol.
L is unlabelled ('L', None).  R is labelled by its incoming prefix mod M.
"""
from itertools import product
BIN = {'f': 0, 't': 1}
TER = {'0': 0, '1': 1, '2': 2}
QUI = {'a': 0, 'b': 1, 'c': 2, 'd': 3, 'e': 4}

def act(sym, x, base3=3):
    if sym in BIN:
        return 2 * x + BIN[sym]
    if sym in TER:
        return 3 * x + TER[sym]
    if sym in QUI:
        return 5 * x + QUI[sym]
    if sym == 'R':
        return x
    raise ValueError(sym)
A_RULES = [('f0', '0f'), ('f1', '0t'), ('f2', '1f'), ('t0', '1t'), ('t1', '2f'), ('t2', '2t')]
B_RULES = [('L0', 'Lt'), ('L1', 'Lff'), ('L2', 'Lft')]
D = {'T': [('fR', 'R'), ('tR', '2R')], 'TOdd4': [('fR', 'R'), ('ftR', '1fR'), ('ttR', '2tR')], 'CEven4': [('ffR', 'fR'), ('tfR', 'tR'), ('tR', '2fR')], 'TOdd8': [('fR', 'R'), ('fftR', '0tfR'), ('fttR', '1ftR'), ('tftR', '2ffR'), ('tttR', '2ttR')], 'CEven8': [('fffR', 'ffR'), ('ftfR', 'ftR'), ('tffR', 'tfR'), ('ttfR', 'ttR'), ('tR', '2fR')], 'TOdd8_3m1': [('fR', 'R'), ('fftR', '0ftR'), ('fttR', '1ffR'), ('tftR', '1ttR'), ('tttR', '2tfR')]}

def rules_of(spec):
    return [(tuple(l), tuple(r)) for l, r in spec]
A5_RULES = []
for _b, _bs in ((0, 'f'), (1, 't')):
    for _q, _qs in QUI.items():
        _v = 5 * _b + _qs
        A5_RULES.append((_bs + _q, 'abcde'[_v // 2] + 'ft'[_v % 2]))
B5_RULES = [('La', 'Lft'), ('Lb', 'Ltf'), ('Lc', 'Ltt'), ('Ld', 'Lfff'), ('Le', 'Lfft')]
D['TOdd8_5p1'] = [('fR', 'R'), ('fftR', 'attR'), ('fttR', 'cffR'), ('tftR', 'dftR'), ('tttR', 'etfR')]

def system(dname, drop=()):
    """Return dict with keys D, A, B (lists of unlabelled rules)."""
    dr = [r for r in D[dname] if r[0] not in drop]
    if dname.endswith('5p1'):
        return {'D': rules_of(dr), 'A': rules_of(A5_RULES), 'B': rules_of(B5_RULES)}
    return {'D': rules_of(dr), 'A': rules_of(A_RULES), 'B': rules_of(B_RULES)}

def shortcut_T5p1(n):
    return n // 2 if n % 2 == 0 else (5 * n + 1) // 2

def word_value_fn(word):
    """Affine map of a word without markers: returns (a, b) with x -> a x + b."""
    a, b = (1, 0)
    for s in word:
        if s in BIN:
            a, b = (2 * a, 2 * b + BIN[s])
        elif s in TER:
            a, b = (3 * a, 3 * b + TER[s])
        elif s in QUI:
            a, b = (5 * a, 5 * b + QUI[s])
        else:
            raise ValueError(s)
    return (a, b)

def check_value_semantics(sysd, step_map):
    """A and B rules preserve value; D rules realize step_map on the word."""
    for l, r in sysd['A']:
        if not word_value_fn(l) == word_value_fn(r):
            raise RuntimeError((l, r))
    for l, r in sysd['B']:
        al, bl = word_value_fn(l[1:])
        ar, br = word_value_fn(r[1:])
        if not al + bl == ar + br:
            raise RuntimeError((l, r))
    for l, r in sysd['D']:
        if not (l[-1] == 'R' and r[-1] == 'R'):
            raise RuntimeError("Failed mathematical condition: l[-1] == 'R' and r[-1] == 'R'")
        al, bl = word_value_fn(l[:-1])
        ar, br = word_value_fn(r[:-1])
        for x in range(1, 50):
            if not step_map(al * x + bl) == ar * x + br:
                raise RuntimeError((l, r, x))
    return True

def label_word(word, q, M):
    """Label each symbol of word (no L inside) by prefix residue mod M,
    starting from incoming residue q.  Returns (labelled tuple, outgoing q)."""
    out = []
    for s in word:
        if s == 'L':
            out.append(('L', None))
            q = 1 % M
            continue
        out.append((s, q))
        q = 0 if s == 'R' else act(s, q) % M
    return (tuple(out), q)

def label_system(sysd, M):
    """Semantic labelling by prefix value mod M (model: Z/M, L const 1,
    R const).  Returns dict of labelled rules per group."""
    lab = {}
    for g, rules in sysd.items():
        out = []
        for l, r in rules:
            if l[0] == 'L':
                ll, _ = label_word(l, None, M)
                rr, _ = label_word(r, None, M)
                out.append((ll, rr))
            else:
                for q in range(M):
                    ll, _ = label_word(l, q, M)
                    rr, _ = label_word(r, q, M)
                    out.append((ll, rr))
        lab[g] = out
    return lab

def unlabel_system(sysd):
    return {g: [(tuple(((s, None) for s in l)), tuple(((s, None) for s in r))) for l, r in rules] for g, rules in sysd.items()}

def reverse_system(lsys):
    return {g: [(tuple(reversed(l)), tuple(reversed(r))) for l, r in rules] for g, rules in lsys.items()}

def alphabet(lsys):
    al = set()
    for rules in lsys.values():
        for l, r in rules:
            al.update(l)
            al.update(r)
    return sorted(al, key=lambda s: (s[0], -1 if s[1] is None else s[1]))

def shortcut_T(n):
    return n // 2 if n % 2 == 0 else (3 * n + 1) // 2

def collatz_C(n):
    return n // 2 if n % 2 == 0 else 3 * n + 1

def shortcut_T3m1(n):
    return n // 2 if n % 2 == 0 else (3 * n - 1) // 2
if __name__ == '__main__':
    for nm in D:
        sm = shortcut_T3m1 if '3m1' in nm else shortcut_T5p1 if '5p1' in nm else collatz_C if nm.startswith('C') else shortcut_T
        check_value_semantics(system(nm), sm)
        print('ok', nm)
