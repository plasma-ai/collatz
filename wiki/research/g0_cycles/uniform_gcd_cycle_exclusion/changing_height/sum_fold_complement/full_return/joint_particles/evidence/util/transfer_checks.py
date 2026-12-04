"""First test of exponent transfers on the same complete ordinary sources."""
from itertools import combinations
from math import gcd
from flag_checks import Surgery, probe
from particle_checks import need

def unsigned(word):
    value = total = 0
    for e in word:
        value = 3 * value + (1 << total)
        total += e
    return value

def transfers(source):
    sg = Surgery(source)
    D = sg.X - sg.Y
    qD = D // gcd(D, sg.f * sg.C)
    R = unsigned(sg.word)
    need(R % qD == 0, 'R % qD == 0')
    prefix = 0
    cumulative = [0]
    for i, e in enumerate(sg.word):
        cumulative.append(cumulative[-1] + 3 ** (sg.t - 1 - i) * (1 << prefix))
        prefix += e
    need(cumulative[-1] == R, 'cumulative[-1] == R')
    tested = 0
    passed = []
    for i, j in combinations(range(sg.t), 2):
        U = cumulative[j + 1] - cumulative[i + 1]
        for donor, receiver in ((i, j), (j, i)):
            for amplitude in range(1, sg.word[donor]):
                tested += 1
                reduced = qD // gcd(qD, (1 << amplitude) - 1)
                if U % reduced:
                    continue
                new = sg.word[:]
                new[donor] -= amplitude
                new[receiver] += amplitude
                newR = unsigned(new)
                expected = R - ((1 << amplitude) - 1) * (U >> amplitude) if donor == i else R + ((1 << amplitude) - 1) * U
                need(newR == expected and newR % qD == 0, 'newR == expected and newR % qD == 0')
                passed.append(dict(donor=donor, receiver=receiver, amplitude=amplitude, R=newR))
    need(tested == (sg.t - 1) * (sum(sg.word) - sg.t), 'tested == (sg.t - 1) * (sum(sg.word) - sg.t)')
    return dict(name=source['name'], qD=qD, qM=sg.q, tested=tested, unsigned_passes=passed, scope='all positive two-position exponent transfers, flags unrestricted')

def repeated_repair(source):
    """Change both identical mean blocks; keep the ORIGINAL forcing.

    First test all two-position transfers on that supplied block and all
    one-flag completions. No claim of exhaustive multi-flag rank optimization.
    """
    sg = Surgery(source)
    k = probe.period(sg.word)
    need(2 * k == sg.t, '2 * k == sg.t')
    block = sg.word[:k]
    D = sg.X - sg.Y
    qD = D // gcd(D, sg.f * sg.C)
    original = sg.rank(source['flags'], verify=True)
    tested = passed = ordinary = lower = 0
    best = None
    for donor in range(k):
        for receiver in range(k):
            if donor == receiver:
                continue
            for amplitude in range(1, block[donor]):
                tested += 1
                g = block[:]
                g[donor] -= amplitude
                g[receiver] += amplitude
                word = g + g
                if unsigned(word) % qD:
                    continue
                passed += 1
                for flag, e in enumerate(word):
                    if e <= sg.H:
                        continue
                    fs = {flag}
                    K = probe.signed_num(word, fs)
                    if K % sg.q:
                        continue
                    ordinary += 1
                    S, W = probe.cycle(word, fs, sg.H)[:2]
                    pairs = []
                    for s, w in zip(S, W):
                        l = sg.f * (s + w) / 2
                        small = sg.f * (s - w) / (2 * sg.B)
                        need(l.denominator == small.denominator == 1, 'l.denominator == small.denominator == 1')
                        l, small = (int(l), int(small))
                        need(l > small > 0 and l % 2 and small % 2, 'l > small > 0 and l % 2 and small % 2')
                        pairs.append((l, small))
                    for i, pair in enumerate(pairs):
                        probe.lp.check_step(pair, pairs[(i + 1) % sg.t], word[i], sg.H, i in fs, sg.f)
                    rank = (probe.period(probe.literal_word(sg.H, word, fs)), max((l for l, s in pairs)))
                    if 1 < rank[0] and rank < original['rank']:
                        lower += 1
                        if best is None or rank < tuple(best['rank']):
                            best = dict(donor=donor, receiver=receiver, amplitude=amplitude, word=word, flags=[flag], rank=rank, minimum=min((s for l, s in pairs)), normalized_word_period=probe.period(word), pairs=pairs)
    need(tested == (k - 1) * (sum(block) - k), 'tested == (k - 1) * (sum(block) - k)')
    result = dict(tested=tested, unsigned_passes=passed, ordinary_one_flag=ordinary, lower=lower, original=original, best=best, qD=qD, qM=sg.q, scope='both-block repair at fixed original forcing, not forcing one')
    x, y = (1 << sum(block), 3 ** len(block))
    result['effective_unsigned_modulus'] = qD // gcd(qD, x + y)
    need(result['effective_unsigned_modulus'] == (x - y) // gcd(x - y, sg.f * sg.C), "result['effective_unsigned_modulus'] == (x - y) // gcd(x - y, sg.f * sg.C)")
    if best:
        coordinates = probe.validate(best['pairs'], sg.H, best['word'], set(best['flags']), sg.f, True)
        result['best_actual_coordinates'] = {key: coordinates[key] for key in ('delta', 'ds', 'd', 'all_positive')}
        result['old_max_over_f'] = str(probe.F(original['rank'][1], sg.f))
        result['new_max_over_f'] = str(probe.F(best['rank'][1], sg.f))
    return result

def run(sources, minrows):
    out = []
    for source, row in zip(sources, minrows):
        source = dict(source, flags=row['two'][-1]['flags'])
        result = transfers(source)
        print(source['name'], 'transfer test', result['tested'], 'passes', len(result['unsigned_passes']), 'qD bits', result['qD'].bit_length(), flush=True)
        if source['name'] == 'H8_mixed':
            result['repeated_repair'] = repeated_repair(source)
            repair = result['repeated_repair']
            print('repeated repair', repair['tested'], repair['unsigned_passes'], repair['ordinary_one_flag'], repair['lower'], 'best', None if repair['best'] is None else {k: repair['best'][k] for k in ('donor', 'receiver', 'amplitude', 'flags')}, flush=True)
        out.append(result)
    return out
