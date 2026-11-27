"""Reconstruct disc-box controls and exact overlapping-window diagnostics."""

from util.windows import C, check, disc_tests, run_windows
from util.splice import splice_test


def main():
    disc_tests()
    controls = [('seed-seven', 3, 1, 27, -1),
                ('minus fixed point', 3, -1, 1, 0),
                ('five cycle', 5, 1, 1, 0)]
    for label, multiplier, sign, slope, constant in controls:
        data = C.samples(19, 7, multiplier, sign, slope, constant, check)
        run_windows(label, data, 1, cyclic=True)
    for label, depth in [('h3', lambda j: 1+(j+2)//3),
                         ('automatic', lambda j: 1+j+j.bit_count()%2)]:
        data = C.formal_samples(depth, 19, 7)
        precision = max(C.products(12, 3, data[i:i+14])[0] for i in range(6))+256
        bank = C.formal_seed(depth, precision)
        run_windows(label, data, bank)
    splice_test()
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
