"""A retained gain witness and a formal modular nonreturn witness."""

from fractions import Fraction as F

from .checks import need
from .words import follow, info, source


def main():
    missing = ''.join('110' if c == 'A' else '101' for c in 'AAABBBA')
    for n, native in ((26369019, 0), (5397499, 1)):
        need(n % 9 == native, 'uncovered-cylinder native residue')
        follow(n, missing)

    blocks = 'AAA' + 'BB' + ('B' + 'A' * 6) * 3 + ('B' + 'A' * 4) * 5
    whole = ''.join('110' if c == 'A' else '101' for c in blocks)
    word = whole[:145]
    head = ('111111111001011011111111111111111111011001100100100000'
            '011011111111111111111111011001100100100111011100011110'
            '011101110001111100011110111000011100')
    n, o, c = info(word)
    nh, oh, ch = info(head)
    need((len(whole), n, o, nh, oh) == (153, 145, 97, 144, 97),
         'complete gain words and odd counts')
    need(c == 3 ** 98 + 2 * ch, 'gain affine constant')
    need(F(3 ** o, 2 ** n) / F(3 ** oh, 2 ** nh) == F(1, 2),
         'gain original price')
    for k in (0, 1, 7):
        x = source(whole) + k * 2 ** len(whole)
        b = F(x + 3, 2)
        need(b.denominator == 1 and 0 < b < x, 'gain donor admission')
        need(follow(int(b), head) == follow(x, word), 'gain literal meeting')

    # q=7 and R=0: y_next = 4*5^d*y+4 modulo 7.
    depths = [6, 10] + [6 * k for k in range(1, 21)]
    residue = 0
    residues = [residue]
    for d in depths:
        residue = (4 * pow(5, d, 7) * residue + 4) % 7
        residues.append(residue)
    need(residues == [0, 4] + [1] * (len(depths) - 1),
         'formal modular nonreturn prefix')
    need(pow(5, 6, 7) == 1 and (4 + 4) % 7 == 1,
         'all later multiples of six preserve residue one')
    prefix = ''.join('1' * d + '0' for d in depths[:8])
    x = source(prefix)
    period = 2 ** len(prefix)
    x += period * ((-1 - x) * pow(period, -1, 7) % 7)
    need(x > 0 and (x + 1) % 7 == 0, 'same ordinary finite CRT source')
    residues = [(x + 1) % 7]
    for d in depths[:8]:
        x = follow(x, '1' * d + '0')
        residues.append((x + 1) % 7)
    need(residues == [0, 4] + [1] * 7, 'literal finite modular trace')
    print('gain head: three complete integer replays; modular nonreturn: '
          'exact recurrence and one complete finite CRT replay')
