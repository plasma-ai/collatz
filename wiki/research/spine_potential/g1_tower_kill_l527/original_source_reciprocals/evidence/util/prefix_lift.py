"""The complete source-27 prefix lift, retaining the original odd clock."""

from .checking import require

def v2(n):
    require(n > 0, 'prefix_lift.v2: n > 0')
    return (n & -n).bit_length()-1


def run():
    source = 27
    y_source = source + 1
    orbit = [source]
    while orbit[-1] != 1:
        x = orbit[-1]
        orbit.append((3 * x + 1) // 2 if x % 2 else x // 2)
    orbit.extend([2, 1, 2, 1])
    a = u = carry = odd = 0
    states = [(a, u, carry, odd)]
    for t, x in enumerate(orbit[:-1]):
        even_y = x % 2 == 1
        wanted_y_parity = 0 if even_y else 1
        epsilon = (wanted_y_parity - u) % 2
        a += 2 ** t * epsilon
        z = u + 3 ** odd * epsilon
        if even_y:
            require(z % 2 == 0, 'prefix_lift.run: z % 2 == 0')
            u = 3 * z // 2
            odd += 1
            carry *= 3
        else:
            require(z % 2 == 1, 'prefix_lift.run: z % 2 == 1')
            u = (z + 1) // 2
            carry += 2 ** t
        require(a == y_source % 2 ** (t + 1), 'prefix_lift.run: a == y_source % 2 ** (t + 1)')
        require(2 ** (t + 1) * u == 3 ** odd * a + carry, 'prefix_lift.run: 2 ** (t + 1) * u == 3 ** odd * a + carry')
        states.append((a, u, carry, odd))
    require(orbit[32] == 638 and orbit[33] == 319 and (orbit[39] == 3644), 'prefix_lift.run: orbit[32] == 638 and orbit[33] == 319 and (orbit[39] == 3644)')
    require(v2(orbit[33] + 1) == 6, 'prefix_lift.run: v2(orbit[33] + 1) == 6')
    require(max((v2(x + 1) for x in orbit[39:])) <= 4, 'prefix_lift.run: max((v2(x + 1) for x in orbit[39:])) <= 4')
    require(all((3 * v2(x + 1) - 2 * t <= -48 for t, x in enumerate(orbit) if t >= 33)), 'prefix_lift.run: all((3 * v2(x + 1) - 2 * t <= -48 for t, x in enumerate(orbit) if t >= 33))')
    a32, u32, _, odd32 = states[32]
    require(a32 == 28 and u32 == 639, 'prefix_lift.run: a32 == 28 and u32 == 639')
    J = -(u32 + 1) * pow(3 ** odd32, -1, 2 ** 7) % 2 ** 7
    require(J == 0 and states[39][0] == states[32][0], 'prefix_lift.run: J == 0 and states[39][0] == states[32][0]')
    require(u32 + 1 == 2 ** 7 * 5, 'prefix_lift.run: u32 + 1 == 2 ** 7 * 5')
    require(all((a == 28 for a, _, _, _ in states[5:])), 'prefix_lift.run: all((a == 28 for a, _, _, _ in states[5:]))')
    return dict(source=source, original_source=y_source,
                lift_steps=len(states)-1, odd_clock_at_32=odd32,
                anchor=33, anchor_depth=v2(orbit[33]+1), J=J,
                orbit=orbit, states=states)
