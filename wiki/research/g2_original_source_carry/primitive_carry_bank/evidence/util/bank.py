"""Three unchanged paid originals on exact positive cycle-completion inputs."""
from .core import require
from fractions import Fraction as F
from .tiles import I, iterate_z, J_z, full_D, depth_z, lift
from .affine import verify_transition

def fast_D(z):
    """Exact full D; jump literal odd runs and even runs, use the same tail bound."""
    limit = 15 * z.bit_length()
    clock = 0
    answer = 0
    while clock <= limit:
        if z == 2:
            return max(answer, 3 - 2 * clock)
        if z & 1:
            h = depth_z(z - 1)
            z = (z - 1 >> h) + 1
            clock += h
        else:
            d = depth_z(z)
            answer = max(answer, 3 * d - 2 * clock)
            z = (z >> d) * 3 ** d
            clock += d
    return answer

def main():
    for d in range(6,25):
        z=lift(I*3+'1'*d+'0'+I*6)
        xd=iterate_z(z,I*3)
        y=F(657,512)*(z+4)-4
        require(y.denominator == 1 and y > 1, 'deep binary original acquisition')
        require(y == F(73,81)*(xd+4)-4, 'deep acquired state')
        require(depth_z(z)==2 and depth_z(int(y))==5, 'deep acquired source depth five')
        require(J_z(int(y))*2**15 < J_z(z), 'deep acquisition strict price margin')
    verify_transition(F(1, 2), F(-2), F(1, 27), F(0), '1111', '100')
    verify_transition(F(1, 27), F(0), F(1, 36), F(10, 9), '0', '001')
    verify_transition(F(3, 4), F(-1), F(1, 9), F(0), '111', '0')
    verify_transition(F(1, 9), F(0), F(1, 9), F(4, 9), '0', '0')
    require(73 ** 9 < 2 ** 62, 'bank: 73 ** 9 < 2 ** 62')
    for ztest in range(2, 1000):
        require(fast_D(ztest) == full_D(ztest), 'bank: fast_D(ztest) == full_D(ztest)')
    for d, p, k in ((7, 3, 19008), (8, 3, 67878)):
        r = k - 1
        xd = 2 ** d * (8 ** k - 1) // 3 ** (d - 2)
        require(3 ** (d - 2) * xd == 2 ** d * (8 ** k - 1), 'bank: 3 ** (d - 2) * xd == 2 ** d * (8 ** k - 1)')
        require((xd + 4) % 9 ** p == 0, 'bank: (xd + 4) % 9 ** p == 0')
        z = F(8 ** p, 9 ** p) * (xd + 4) - 4
        require(z.denominator == 1, 'bank: z.denominator == 1')
        z = int(z)
        require(iterate_z(z, I * p) == xd and depth_z(z) == 2, 'bank: iterate_z(z, I * p) == xd and depth_z(z) == 2')
        originals = [F(1, 2) * (z + 4) - 4, F(3, 4) * (z + 4) - 4, F(73, 81) * (xd + 4) - 4]
        require(all((m.denominator == 1 and m > 1 and (J_z(int(m)) < J_z(z)) for m in originals)), 'bank: all((m.denominator == 1 and m > 1 and (J_z(int(m)) < J_z(z)) for m in originals))')
        ma, mb, mc = map(int, originals)
        require(depth_z(mc) >= 3, 'bank: depth_z(mc) >= 3')
        x0 = iterate_z(xd, '1' * d + '0')
        require(x0 + 4 == 4 * 9 * 8 ** r, 'bank: x0 + 4 == 4 * 9 * 8 ** r')
        x_end = F(9 ** r, 8 ** r) * (x0 + 4) - 4
        require(x_end == 4 * 9 ** k - 4 and x_end.denominator == 1, 'bank: x_end == 4 * 9 ** k - 4 and x_end.denominator == 1')
        ya = iterate_z(ma, I * p + '100' + '1' * (d - 4) + '001')
        require(ya - 1 == 8 ** r, 'bank: ya - 1 == 8 ** r')
        require((ya - 1) // 2 ** (3 * r) + 1 == 2, 'bank: (ya - 1) // 2 ** (3 * r) + 1 == 2')
        yb = iterate_z(mb, I * p + '0' + '1' * (d - 3) + '0')
        require(yb == 4 * 8 ** r and depth_z(yb) == 3 * r + 2, 'bank: yb == 4 * 8 ** r and depth_z(yb) == 3 * r + 2')
        yb_end = F(3 ** (3 * r), 2 ** (3 * r)) * yb
        require(yb_end == 4 * 3 ** (3 * r), 'bank: yb_end == 4 * 3 ** (3 * r)')
        yc = iterate_z(mc, '1111100' + '1' * (d - 7) + '01100011')
        require(yc - 2 == F(73, 32) * 8 ** r, 'bank: yc - 2 == F(73, 32) * 8 ** r')
        yc_end = 2 + F(3 ** r, 4 ** r) * (yc - 2)
        require(yc_end == 2 + F(73, 32) * 6 ** r and yc_end.denominator == 1, 'bank: yc_end == 2 + F(73, 32) * 6 ** r and yc_end.denominator == 1')
        print('checking complete depths', d, p, k, flush=True)
        ds = [fast_D(t) for t in (z, ma, mb, mc)]
        print('depth results', ds, flush=True)
        require(ds == ([6,6,171039,15] if d==7 else [6,6,610867,15]), 'four exact full-depth certificates')
        spike_time = 3 * p + d - 1
        require(ds[2] >= 3 * (3 * r + 2) - 2 * spike_time, 'bank: ds[2] >= 3 * (3 * r + 2) - 2 * spike_time')
        input_cut = 3 * p + d + 1 + 3 * r
        clocks = (3 * p + d + 2 + 3 * r, 3 * p + d - 1 + 3 * r, d + 8 + 2 * r)
        print('FAMILY d,p,k', d, p, k, 'original bit lengths', [v.bit_length() for v in (z, ma, mb, mc)], 'original depths', [depth_z(v) for v in (z, ma, mb, mc)], 'full D', ds, 'input cut', input_cut, 'source cuts', clocks, 'cycle source z=2', '73 output bits', int(yc_end).bit_length(), 'three-quarter spike', 3 * r + 2, flush=True)
        x = int(x_end)
        future_depths = []
        for j in range(20):
            e = depth_z(x)
            future_depths.append(e)
            if e < 2:
                break
            x = iterate_z(x, '1' * e + '0')
        print('actual later unit-gap depths', future_depths, flush=True)
    print('ALL THREE-ORIGINAL GUARDS, PRICES, CYCLE COMPLETIONS AND FULL-D CHECKS PASS.')
