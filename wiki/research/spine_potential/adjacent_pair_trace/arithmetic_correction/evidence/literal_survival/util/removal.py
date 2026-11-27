from fractions import Fraction as F


def step(x):
    return (3*x+1)//2 if x&1 else x//2


def v2(x):
    return (x & -x).bit_length()-1


def stopped_energy(N, H):
    values = {m: m for m in range(N, 2*N+1)}
    odds = {m: 0 for m in values}
    alive = set(range(N+1, 2*N+1))
    energies = []
    deaths = []

    def e(m):
        d = odds[m-1]-odds[m]
        r = v2(values[m-1]+1)-v2(values[m]+1)
        return d*d+d*r+F(r*r, 2)

    energies.append(sum((e(m) for m in alive), F(0))/N)
    for t in range(H):
        for m in values:
            odds[m] += values[m] & 1
            values[m] = step(values[m])
        leaving = {m for m in alive if values[m] < m}
        deaths.append(sum((e(m) for m in leaving), F(0))/N)
        alive -= leaving
        energies.append(sum((e(m) for m in alive), F(0))/N)
    return energies, deaths
