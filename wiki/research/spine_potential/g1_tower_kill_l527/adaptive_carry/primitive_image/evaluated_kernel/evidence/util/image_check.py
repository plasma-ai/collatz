"""Rebuild the complete saturated kernel and its full evaluated image."""
from math import gcd, lcm

from flint import fmpq, fmpq_mat, fmpz_mat

from exact import require
from source_check import depths


def reconstruct(item):
    N, c, D = item["N"], item["c"], item["D"]
    ds, anchor = depths(item["family"], D)
    exponents = [0]
    for k in range(1, N + c + 1):
        exponents.append(exponents[-1] + ds[anchor + k] - D)
    phi = [fmpq(2, 3) ** x for x in exponents]
    contacts = []
    for k in range(N + 1, N + c + 1):
        row = [phi[k - i] for i in range(N + 1)]
        denominator = lcm(*(int(x.q) for x in row))
        integers = [int(x * denominator) for x in row]
        content = gcd(*integers)
        contacts.append([x // content for x in integers])
    matrix = fmpz_mat(contacts).transpose()
    h, t = matrix.hnf(transform=True)
    require(t * matrix == h, "complete contact HNF transform")
    rank = sum(any(row) for row in h.tolist())
    # The huge transformation determinant is unnecessary: H=T*C supplies
    # rank independent contact combinations, while a primitive null module
    # of complementary dimension certifies the complete integer kernel.
    pivots = [next(i for i, x in enumerate(row) if x)
              for row in h.tolist() if any(row)]
    require(pivots == sorted(set(pivots)), "independent echelon contact rows")
    kernel = fmpz_mat(t.tolist()[rank:])
    require(N + 1 - rank == item["nullity"], "complete kernel dimension")
    require(not any(x for row in (kernel * matrix).tolist() for x in row),
            "all contact equations")
    kh = kernel.transpose().hnf()
    require(all(int(kh[i, j]) == int(i == j)
                for i in range(kernel.nrows()) for j in range(kernel.nrows())),
            "saturated integer kernel")

    z = 2 * fmpq(2, 3) ** D
    powers = [z ** i for i in range(N + 1)]
    # Evaluate linear rows once; every kernel row uses the same moment map.
    b_row = powers
    a_row = [-sum(phi[k - i] * powers[k] for k in range(i, N + 1))
             for i in range(N + 1)]
    evaluation = fmpq_mat([[b_row[i], a_row[i]] for i in range(N + 1)])
    pairs = (fmpq_mat(kernel) * evaluation).tolist()
    denominator = lcm(*(int(x.q) for row in pairs for x in row))
    require(denominator == int(item["clearing"]), "least full image clearing")
    integral = fmpz_mat([[int(x * denominator) for x in row] for row in pairs])
    image = integral.hnf()
    rows = [[int(x) for x in row] for row in image.tolist() if any(row)]
    require(len(rows) == 2, "rank-two evaluated image")
    require(rows == [[int(x) for x in row] for row in item["image_hnf"]],
            "retained full image equals reconstruction")
    return rows
