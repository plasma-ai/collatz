"""Arbitrary-precision verification of the H31 normal cycle totals."""


def verify():
    forcing = 2**31 - 1
    start = -715827883
    value = start
    total = 0
    reversals = 0
    for step in range(23091222):
        numerator = 3 * value - forcing
        if numerator == 0:
            raise RuntimeError('zero normal transition')
        valuation = (abs(numerator) & -abs(numerator)).bit_length() - 1
        total += valuation
        reversals += valuation > 31
        value = numerator // (1 << valuation)
        if value == start and step != 23091221:
            raise RuntimeError('earlier normal return')
    if (value, total, reversals) != (start, 46185374, 1):
        raise RuntimeError('incorrect H31 normal cycle certificate')
    print('H31 normal cycle: period 23091222, exponent total 46185374, one eligible vertex', flush=True)


if __name__ == '__main__':
    verify()
