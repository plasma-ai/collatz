"""Check four rational certificates and reproduce the finite projection census."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from tools import Checker, evidence_parser

CHECK = Checker(quiet=True)
HERE = Path(__file__).parent


def require(condition, label):
    if not CHECK.check(label, bool(condition)):
        raise ValueError(label)


def digit(e, k):
    return (-k * pow(2**e, -1, 3)) % 3


def update(row):
    result = []
    for left, right in zip(row, row[1:]):
        e, k = right
        numerator = k + 2**e * digit(e, k)
        require(numerator % 3 == 0, 'exact transition division')
        result.append((e, numerator // 3 - digit(*left)))
    return tuple(result)


def initial(word):
    return tuple((e, 2 ** (e - 1) - 2) for e in word)


def window(word, i, length):
    return tuple(word[(i + j) % len(word)] for j in range(length))


def primitive(word):
    return all(word != word[j:] + word[:j] for j in range(1, len(word)))


def numerators(word):
    result = []
    for i in range(len(word)):
        numerator = 0
        exponent = 0
        for j in range(len(word)):
            numerator += 3 ** (len(word) - 1 - j) * 2**exponent
            exponent += word[(i + j) % len(word)]
        result.append(numerator)
    return result


def rows(word, depth):
    denominator = 2 ** sum(word) - 3 ** len(word)
    require(denominator > 0, 'positive full conductor')
    nums = numerators(word)
    result = []
    for t in range(depth + 1):
        modulus = 3**t
        reps = [n * pow(denominator, -1, modulus) % modulus for n in nums]
        reps = [r if r % 2 else r + modulus for r in reps]
        row = []
        for i, e in enumerate(word):
            num = 2**e * reps[(i + 1) % len(word)] - 3 * reps[i] - 1
            require(num % (2 * modulus) == 0, 'exact residue carry')
            row.append(num // (2 * modulus))
        result.append(tuple(row))
    return denominator, nums, result


def closure(length):
    language = {initial(w) for w in product((1, 2), repeat=length)}
    while True:
        follow = defaultdict(list)
        for block in language:
            follow[block[:-1]].append(block[-1])
        extensions = {b + (s,) for b in language for s in follow[b[1:]]}
        enlarged = language | {update(r) for r in extensions}
        if enlarged == language:
            return extensions
        language = enlarged


def verify_certificates():
    specs = [
        ('dual_2_closure_12_8', 2, None, (1, 2), 8, 149),
        ('dual_2_actual_123_8', 2, None, (1, 2, 3), 8, 587),
        ('dual_3_actual_12_8', 3, None, (1, 2), 8, 940),
        ('ssp_2_closure_12_100', 2, 9, (1, 2), 41, 681),
    ]
    for name, length, scale, alphabet, limit, count in specs:
        data = json.loads((HERE / 'assets' / (name + '.json')).read_text())
        require(
            (data['L'], data['S'], len(data['certificate'])) == (length, scale, count),
            'specified system and certificate size',
        )
        used = {
            tuple(map(tuple, x['row'])) for x in data['certificate'] if x['kind'] == 'T'
        }
        if 'actual' in name:
            memberships = json.loads(
                (HERE / 'assets' / (name + '_memberships.json')).read_text()
            )
            found = set()
            cache = {}
            for entry in memberships:
                row = tuple(map(tuple, entry['row']))
                word = tuple(entry['word'])
                t, i = entry['time'], entry['site']
                require(
                    1 <= len(word) <= 8
                    and set(word) <= set(alphabet)
                    and primitive(word),
                    'actual witness word domain',
                )
                require(
                    0 <= t <= 31 and 0 <= i < len(word), 'actual witness time and site'
                )
                if (word, t) not in cache:
                    cache[word, t] = rows(word, t)[2][t]
                state = tuple(zip(word, cache[word, t], strict=True))
                require(
                    row == window(state, i, length + 1) and row in used,
                    'exact full-word membership',
                )
                found.add(row)
            require(found == used, 'every used actual row has a witness')
        else:
            require(used <= closure(length), 'all used rows in least overlap closure')
        total = defaultdict(Fraction)
        rhs = Fraction(0)

        def add(key, value):
            if key[0] == 'h' and all(k == 0 for _, k in key[-1]):
                return
            total[key] += value

        for entry in data['certificate']:
            weight = Fraction(entry['weight'])
            require(weight > 0, 'positive rational weight')
            if entry['kind'] == 'I':
                word = tuple(entry['word'])
                denominator = 2 ** sum(word) - 3 ** len(word)
                require(
                    1 <= len(word) <= limit and set(word) <= set(alphabet),
                    'initial word domain',
                )
                require(
                    denominator > 0 and primitive(word) and word != (2,),
                    'nonterminal primitive positive initial word',
                )
                if scale is not None:
                    height = 0
                    maximum = max(numerators(word))
                    while 2 * 3**height * denominator <= maximum:
                        height += 1
                    require(
                        height == entry['scale'] and height <= scale,
                        'exact initial height clock',
                    )
                for i in range(len(word)):
                    block = window(initial(word), i, length)
                    add(
                        ('h', entry['scale'], block)
                        if scale is not None
                        else ('h', block),
                        weight,
                    )
                rhs += weight
            else:
                require(entry['kind'] == 'T', 'known inequality type')
                row = tuple(map(tuple, entry['row']))
                image = update(row)
                if scale is not None:
                    s = entry['scale']
                    require(1 <= s <= scale, 'transition clock domain')
                    add(('f', s, row[:-1]), -weight)
                    add(('f', s, row[1:]), weight)
                    add(('h', s - 1, image), weight)
                    add(('h', s, row[1:]), -weight)
                else:
                    add(('f', row[:-1]), -weight)
                    add(('f', row[1:]), weight)
                    add(('h', image), weight)
                    add(('h', row[1:]), -weight)
        require(
            rhs == 1 and all(v == 0 for v in total.values()),
            'exact contradiction 0 >= 1',
        )
        print(name, count, 'inequalities: exact 0 >= 1')


def census():
    records = []
    for size in range(1, 9):
        for word in product((1, 2, 3), repeat=size):
            if not all(word < word[j:] + word[:j] for j in range(1, size)):
                continue
            if 2 ** sum(word) <= 3**size:
                continue
            denominator, nums, rr = rows(word, 32)
            require(
                rr[0] == tuple(k for _, k in initial(word)),
                'census prescribed initial row',
            )
            for t in range(32):
                state = tuple(zip(word, rr[t], strict=True))
                shifted = (state[-1],) + state
                require(
                    update(shifted) == tuple(zip(word, rr[t + 1], strict=True)),
                    'census complete synchronized update',
                )
            records.append(
                dict(
                    word=word,
                    denominator=denominator,
                    numerators=nums,
                    xmin=str(Fraction(min(nums), denominator)),
                    xmax=str(Fraction(max(nums), denominator)),
                    rows=rr,
                )
            )
    require(len(records) == 1206, 'complete primitive positive census size')
    zero_words = [
        r['word'] for r in records if any(all(k == 0 for k in row) for row in r['rows'])
    ]
    require(
        zero_words == [(2,)], 'only terminal word reaches zero in stated finite census'
    )
    source = (
        HERE.parents[1]
        / 'L5531_local_carry_potential_obstruction/evidence/assets/dual_certificates.json'
    )
    prior = json.loads(source.read_text())
    expected = [(6, 1), (26, 0), (4, 1), (103, 9), (201, 16)]
    projections = []
    expected_means = [
        Fraction(1),
        Fraction(1),
        Fraction(3, 2),
        Fraction(5029, 3684),
        Fraction(604, 443),
    ]
    for case, counts, expected_mean in zip(
        prior, expected, expected_means, strict=True
    ):
        length = case['length']
        forbidden = [tuple(w) for w in case['forbidden']]
        initial_terms = [e for e in case['certificate'] if e['type'] == 'initial']
        mass = sum(Fraction(e['weight']) for e in initial_terms)
        exponent_mass = sum(
            Fraction(e['weight']) * e['exponents'][0] for e in initial_terms
        )
        require(
            exponent_mass / mass == expected_mean and expected_mean <= Fraction(3, 2),
            'comparison initial circulation has nonpositive-conductor exponent mean',
        )
        results = []
        for alphabet, missing in zip(((1, 2), (1, 2, 3)), counts, strict=True):
            observed = set()
            initial_blocks = set()
            for record in records:
                word = record['word']
                if not set(word) <= set(alphabet):
                    continue
                if any(
                    window(word, i, len(f)) == f
                    for i in range(len(word))
                    for f in forbidden
                ):
                    continue
                initial_blocks.update(window(word, i, length) for i in range(len(word)))
                for row in record['rows'][:32]:
                    states = tuple(zip(word, row, strict=True))
                    observed.update(
                        window(states, i, length + 1) for i in range(len(word))
                    )
            absent = [
                entry['row']
                for entry in case['certificate']
                if entry['type'] == 'transition'
                and tuple(map(tuple, entry['row'])) not in observed
            ]
            require(len(absent) == missing, 'specified projection missing-row count')
            absent_initial = [
                e['exponents']
                for e in case['certificate']
                if e['type'] == 'initial'
                and tuple(e['exponents']) not in initial_blocks
            ]
            expected_initial = 2 if alphabet == (1, 2) and len(forbidden) == 2 else 0
            require(
                len(absent_initial) == expected_initial,
                'specified initial-block projection count',
            )
            results.append(
                dict(
                    alphabet=alphabet,
                    missing_rows=absent,
                    missing_initial=absent_initial,
                )
            )
        projections.append(
            dict(
                length=length,
                forbidden=forbidden,
                initial_exponent_mean=str(expected_mean),
                results=results,
            )
        )
    output = HERE / 'output'
    output.mkdir(exist_ok=True)
    (output / 'census.json').write_text(
        json.dumps(records, separators=(',', ':')) + '\n'
    )
    (output / 'projections.json').write_text(json.dumps(projections, indent=2) + '\n')
    print(
        '1206 words, all rows through depth 32 and five certificate projections reconstructed'
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    verify_certificates()
    census()
    return CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
