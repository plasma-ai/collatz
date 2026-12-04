"""Small exact witnesses for Green domination and the completion-window repair."""
from fractions import Fraction


def require(condition, detail):
    if not condition:
        raise RuntimeError(detail)


def odd_prefix(y, n, sign=1, multiplier=3):
    x, A, B = y, 0, 0
    vals, xs = [], [y]
    for k in range(n):
        t = multiplier * x + sign
        a = (t & -t).bit_length() - 1
        B = multiplier * B + (1 << A)
        x = t >> a
        A += a
        vals.append(a)
        xs.append(x)
        require((x << A) == multiplier ** (k + 1) * y + sign * B, '(x << A) == multiplier ** (k + 1) * y + sign * B')
    return dict(y=y, n=n, x=x, A=A, B=B, valuations=vals, states=xs)


def completion_window(y, n, cap):
    row = odd_prefix(y, n)
    x, A, B = row['x'], row['A'], row['B']
    q, modulus = 3**n, 1 << (A + 1)
    D = q * cap - (x << A)
    width = q * (cap - y)
    residue = (q * cap - (1 << A)) % modulus
    occupancy = (width - residue) // modulus - (-1 - residue) // modulus
    require(0 <= D <= width, '0 <= D <= width')
    require((D - residue) % modulus == 0, '(D - residue) % modulus == 0')
    require(D == q * (cap - y) - B, 'D == q * (cap - y) - B')
    row.update(cap=cap, D=D, width=width, modulus=modulus,
               residue=residue, occupancy=occupancy,
               normalized=str(Fraction(x << A, q)),
               shadow=str(Fraction(D, 1 << A)))
    return row


def controls():
    minus = odd_prefix(5, 20, -1)
    require(minus['x'] == 5 and minus['A'] == 30, "minus['x'] == 5 and minus['A'] == 30")
    require(Fraction(5 << 30, 3**20) == 5 * Fraction(8, 9)**10, 'Fraction(5 << 30, 3**20) == 5 * Fraction(8, 9)**10')
    five = odd_prefix(1, 2, 1, 5)
    require(five['states'] == [1, 3, 1], "five['states'] == [1, 3, 1]")
    require(Fraction(5**2, 1 << five['A']) == Fraction(25, 32), "Fraction(5**2, 1 << five['A']) == Fraction(25, 32)")
    require(Fraction(1, 4) + Fraction(25, 4) / 5 == Fraction(3, 2), 'Fraction(1, 4) + Fraction(25, 4) / 5 == Fraction(3, 2)')
    pair_paths = []
    for y in (19, 56):
        x, c = y, Fraction(1)
        path = [x]
        for _ in range(4):
            odd = x % 2
            x = (3 * x + 1) // 2 if odd else x // 2
            c *= Fraction(3 if odd else 1, 2)
            path.append(x)
        require(x == 11, 'x == 11')
        pair_paths.append(dict(y=y, path=path, clock=str(c)))
    overlap_length = min(Fraction(14, 16), Fraction(11, 16)) - max(Fraction(5, 16), Fraction(8, 16))
    require(overlap_length / 9 == Fraction(1, 48), 'overlap_length / 9 == Fraction(1, 48)')
    for y in (1, 3, 27, 703):
        # Explicit distinct forward paths with their own clocks.
        left, right = y, 3 * y + 1
        cl, cr = Fraction(1), Fraction(1)
        for _ in range(12):
            for label in ('left', 'right'):
                x = left if label == 'left' else right
                odd = x % 2
                z = (3*x+1)//2 if odd else x//2
                if label == 'left':
                    left, cl = z, cl * Fraction(3 if odd else 1, 2)
                else:
                    right, cr = z, cr * Fraction(3 if odd else 1, 2)
            require(left == right and cl == 3 * cr, 'left == right and cl == 3 * cr')
    return dict(minus_cycle=minus, minus_completion=str(Fraction(5 << 30, 3**20)),
                five_cycle=five, five_diagonal='3/2', overlap='1/48', pair_paths=pair_paths)


def exact_checks():
    windows = [completion_window(3, 1, 4), completion_window(3, 2, 4),
               completion_window(27, 5, 32), completion_window(665215, 60, 2**20)]
    family = []
    for k in range(1, 31):
        row = completion_window(2**(k+1)-1, k, 2**(k+1))
        require(row['valuations'] == [1] * k, "row['valuations'] == [1] * k")
        require(row['x'] == 2 * 3**k - 1, "row['x'] == 2 * 3**k - 1")
        require(row['D'] == 2**k, "row['D'] == 2**k")
        require(row['occupancy'] == (3**k + 2**k) // 2**(k+1), "row['occupancy'] == (3**k + 2**k) // 2**(k+1)")
        family.append({key: row[key] for key in ('y', 'n', 'x', 'A', 'D', 'occupancy')})
    # A strict positive defect can be created by changing the reward, even
    # when the Green account with the OLD reward has infinite total cost.
    toy = []
    for y in range(1, 32, 2):
        coefficient = 1 - Fraction(1, (y+1)**2)
        undiscounted = 1 / (1-coefficient)
        V, defect = Fraction(1), 1-coefficient
        require(V - coefficient*V == defect > 0, 'V - coefficient*V == defect > 0')
        require(defect * undiscounted == V, 'defect * undiscounted == V')
        toy.append(dict(y=y, coefficient=str(coefficient),
                        old_reward_green=str(undiscounted),
                        discounted_account='1', new_defect=str(defect)))
    require(1 / (1 - Fraction(9, 16)) == Fraction(16, 7), '1 / (1 - Fraction(9, 16)) == Fraction(16, 7)')
    result = dict(windows=windows, growing_occupancy_family=family,
                  controls=controls(), reward_change_toy=toy,
                  stopped_occupation_at_one='0', full_lifetime_at_one='16/7')
    return result
