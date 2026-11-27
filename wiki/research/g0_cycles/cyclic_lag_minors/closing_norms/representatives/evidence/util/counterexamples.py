"""Reconstruct closed-word counterexamples and a compensated positive carry."""
from fractions import Fraction
import json
from arithmetic import ASSETS, OUTPUT, read, field, require
from pattern_carries import pair


def labels(data, c):
    return [Fraction(t, data['D'] * (f // c))
            for t, f in zip(data['theta_numerator'], data['f'])]


def record(w, v, mu=3, c=1):
    source, target = field(w, mu, c, 2), field(v, mu, c, 2)
    result = pair(source, target)
    xs, ys = labels(source, c), labels(target, c)
    result.update(mu=mu, c=c, minimum=str(min(xs)), other_minimum=str(min(ys)),
                  mass=str(Fraction(sum(source['theta_numerator']), source['D'])),
                  other_mass=str(Fraction(sum(target['theta_numerator']), target['D'])))
    return result, xs, ys


def main():
    minimum = []
    for c in (1, 13):
        row, xs, ys = record((4, 1, 1, 1, 1), (2, 2, 2, 1, 1), c=c)
        require(row['Q'] == [c*x for x in (36, 32, 27, 24, 21)], 'positive closed carry')
        require(min(xs) == Fraction(c*211, 13) and min(ys) == Fraction(c*283, 13),
                'minimum increases despite coefficient descent')
        require(Fraction(row['mass']) == Fraction(c*4336, 13) and
                Fraction(row['other_mass']) == Fraction(c*2516, 13), 'mass decreases')
        if c == 13:
            require(all(x.denominator == 1 for x in xs+ys), 'ordinary changed-forcing control')
        minimum.append(row)
    cleared = []
    for data in read(ASSETS/'cleared_word_pairs.json'):
        row, xs, ys = record(data['word'], data['other_word'], data['mu'], data['c'])
        require(all(x.denominator == 1 and x > 0 for x in xs+ys), 'ordinary positive clearing')
        require(min(row['Q']) < 0 < max(row['Q']), 'mixed-sign valid-word carry')
        cleared.append(row)
    require(cleared[0]['Q'] == [12, 9, -5, 8], 'explicit sign-law counterexample')
    row, _, _ = record((6, 2, 1, 1, 1, 1, 1, 1, 1, 2, 1, 2, 1),
                       (2, 2, 3, 1, 1, 2, 1, 1, 3, 1, 2, 1, 1))
    require(row['Q'] == [84, 89, 84, 75, 78, 63, 67, 66, 56, 59, 51, 50, 51],
            'explicit global positive carry')
    require(not row['comparable'] and min(row['Q']) > 0, 'compensation escapes downward-box scope')
    (OUTPUT/'counterexamples.json').write_text(json.dumps(
        dict(minimum=minimum, cleared=cleared, compensated=row), indent=2)+'\n')
    print('two minimum counterexamples, eight cleared sign counterexamples, one compensated pair')


if __name__ == '__main__':
    main()
