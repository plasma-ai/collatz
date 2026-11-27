"""Exact finite test of the native local image congruence and index."""

from flint import fmpz_mat
from .checks import require
from .window_relations import realized, rank_mod


def check(word, k, R):
    p, q, a, ho = 243, 128, 115, 9
    ys = realized(p, q, word, (115, 251, 36))
    n = R + 1
    prefix = [sum(word[:r]) for r in range(n)]
    HH = [[word[r + i] for i in range(k)] for r in range(n)]
    five = [row + [1, prefix[r]] for r, row in enumerate(HH)]
    two = [row + [ys[r + k] % 2, int(r == R)] for r, row in enumerate(HH)]
    if rank_mod(five, 5) < k + 2 or rank_mod(two, 2) < k + 2:
        return None
    HH = fmpz_mat(HH)
    T, U = HH.hnf(transform=True)
    require(T == U * HH and abs(int(U.det())) == 1, 'saturated integral kernel')
    B = [
        [int(U[i, j]) for j in range(n)]
        for i in range(n)
        if all(T[i, j] == 0 for j in range(k))
    ]
    slope = [a * p**r * q ** (R - r) for r in range(n)]
    images = []
    for lam in B:
        phi = sum(x * y for x, y in zip(lam, ys))
        require(phi % q**k == 0, 'ordinary kernel value divisibility')
        images.append([sum(x * y for x, y in zip(lam, slope)), ho * phi // q**k])
    image_hnf = fmpz_mat(images).hnf()
    jj = [
        [int(image_hnf[i, j]) for j in range(2)]
        for i in range(len(B))
        if any(image_hnf[i, j] for j in range(2))
    ]
    require(len(jj) == 2, 'full image rank')
    determinant = abs(jj[0][0] * jj[1][1] - jj[0][1] * jj[1][0])
    require(
        determinant % 2 and determinant % 25 == 0 and determinant % 125,
        'exact local index 25',
    )
    gamma = 115 * pow(q, R + k, 25) * pow(ho * ys[0], -1, 25) % 25
    require(
        all((u - gamma * v) % 25 == 0 for u, v in images),
        'fixed native image congruence',
    )
    return {
        'k': k,
        'R': R,
        'n_over_k': n / k,
        'gamma': gamma,
        'image_hnf': jj,
        'determinant': str(determinant),
        'native_local_index': 25,
    }
