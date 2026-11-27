"""Finite characteristic-three relation tests for the defining bit sequences."""

from flint import nmod_mat, nmod_poly


def check_bit_relations(checker, bits):
    """Exclude only the declared polynomial shapes on a 512-term prefix."""

    def check(label, condition):
        if not checker.check(label, bool(condition)):
            raise ArithmeticError(label)

    prefix = 512
    check('relation test prefix length', len(bits) >= prefix)
    beta = [1] + [1 - bit for bit in bits[1:prefix]]
    for name, sequence in (('beta', beta), ('depth_bits', bits[:prefix])):
        for depth in (1, 2, 3):
            stride = 3**depth
            words = {
                tuple(sequence[r + stride * k] for k in range(16))
                for r in range(stride)
            }
            check(f'{name} ternary decimation {depth}', len(words) == stride)
        series = nmod_poly(sequence, 3)
        powers = [nmod_poly([1], 3)]
        for _ in range(8):
            product = powers[-1] * series
            powers.append(nmod_poly([int(product[i]) for i in range(prefix)], 3))
        for degree, height in ((2, 8), (2, 32), (3, 16), (4, 16), (8, 8), (8, 16)):
            columns = [(d, h) for d in range(degree + 1) for h in range(height + 1)]
            matrix = nmod_mat(
                [
                    [int(powers[d][i - h]) if i >= h else 0 for d, h in columns]
                    for i in range(prefix)
                ],
                3,
            )
            check(
                f'{name} finite relation rank {degree}/{height}',
                matrix.rref()[1] == len(columns),
            )
        print(f'{name}: six declared algebraic-relation shapes have full column rank')
