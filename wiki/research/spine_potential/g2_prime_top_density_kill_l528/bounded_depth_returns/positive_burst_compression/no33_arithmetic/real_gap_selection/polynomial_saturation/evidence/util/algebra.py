"""Exact local polynomial equations; no discovery or cached rank assumptions."""

from flint import fmpz_mat, fmpz_poly

Y = fmpz_poly([0, 1])
ZERO = fmpz_poly([])
ONE = fmpz_poly([1])


def require(ok, message):
    if not ok:
        raise ValueError(message)


def phi_table(word, n):
    require(len(word) == 3*n-1 and set(word) <= {0, 1}, 'Binary local word')
    bits = dict(enumerate(word, start=6*n+1))
    out = {}
    for m in range(1-2*n, n+1):
        delta = (sum(bits[8*n+a] for a in range(m)) if m >= 0
                 else -sum(bits[8*n+a] for a in range(m, 0)))
        out[m] = m*(m-1)//2+delta
    require(min(out.values()) >= 0, 'Nonnegative normalized exponents')
    return out


def coefficient_matrix(word, n, degree):
    phi = phi_table(word, n)
    width = (2*n+1)*(degree+1)
    rows = []
    for i in range(1, n+1):
        exponents = [phi[i-k] for k in range(2*n+1)]
        for e in range(max(exponents)+degree+1):
            row = [0]*width
            for k, exponent in enumerate(exponents):
                j = e-exponent
                if 0 <= j <= degree:
                    row[k*(degree+1)+j] = 1
            if any(row):
                rows.append(row)
    return fmpz_mat(rows)


def integer_matrix(word, n):
    phi = phi_table(word, n)
    rows = []
    for i in range(1, n+1):
        exponents = [phi[i-k] for k in range(2*n+1)]
        top = max(exponents)
        rows.append([8**e*9**(top-e) for e in exponents])
    return fmpz_mat(rows)


def saturated_kernel(matrix):
    """Zero rows of an exact unimodular HNF transformation span the kernel."""
    transpose = matrix.transpose()
    hnf, transform = transpose.hnf(transform=True)
    require(transform*transpose == hnf, 'Exact HNF transformation')
    require(abs(int(transform.det())) == 1, 'Unimodular HNF transformation')
    rows = [[int(transform[i, j]) for j in range(transform.ncols())]
            for i in range(hnf.nrows())
            if not any(hnf[i, j] for j in range(hnf.ncols()))]
    require(bool(rows), 'Nonempty kernel')
    out = fmpz_mat(rows)
    require(not any((matrix*out.transpose()).entries()), 'Integral kernel residual')
    return out


def row_lattice(matrix):
    hnf = matrix.hnf()
    return fmpz_mat([[int(hnf[i, j]) for j in range(hnf.ncols())]
                     for i in range(hnf.nrows())
                     if any(hnf[i, j] for j in range(hnf.ncols()))])


def specialization_lattice(word, n, degree):
    kernel = saturated_kernel(coefficient_matrix(word, n, degree))
    weights = [8**j*9**(degree-j) for j in range(degree+1)]
    rows = [[sum(int(kernel[i, k*(degree+1)+j])*weights[j]
                 for j in range(degree+1)) for k in range(2*n+1)]
            for i in range(kernel.nrows())]
    return row_lattice(fmpz_mat([row for row in rows if any(row)]))


def homogeneous_evaluate(row, degree=None):
    if degree is None:
        degree = max(f.degree() for f in row)
    require(degree >= 0, 'Nonzero polynomial row')
    require(all(f.degree() <= degree for f in row), 'Complete denominator degree')
    weights = [8**j*9**(degree-j) for j in range(degree+1)]
    return [sum(int(c)*weights[j] for j, c in enumerate(f)) for f in row]


def residuals(row, word, n):
    phi = phi_table(word, n)
    return [sum((row[k]*Y**phi[i-k] for k in range(2*n+1)), ZERO)
            for i in range(1, n+1)]


def gaussian(n):
    out = [ONE]
    for m in range(1, n+1):
        out = [(out[j] if j < len(out) else ZERO)
               + (Y**(m-j)*out[j-1] if j else ZERO) for j in range(m+1)]
    return out


def ramp_family(n):
    coeffs = gaussian(n)
    family = []
    for h in range(n+1):
        row = [ZERO for _ in range(2*n+1)]
        for j in range(n+1):
            row[h+j] = (-1)**j*Y**(h*(n-j))*coeffs[j]
        family.append(row)
    return family


def edge_family(n):
    family = ramp_family(n)
    coeffs = gaussian(n-1)
    u = [ZERO for _ in range(2*n+1)]
    for j in range(n):
        u[n+j] = (-1)**j*Y**((n-1)*(n-1-j))*coeffs[j]
    product = ONE
    for a in range(2, n):
        product *= 1-Y**a
    shift = (n*n+3*n-4)//2
    family[-1] = [product*v-(-1)**n*Y**shift*x
                  for v, x in zip(family[-1], u, strict=True)]
    return family


def digit_coefficients(degree):
    value = 1
    coeffs = [0]*(degree+1)
    for j in range(degree, 0, -1):
        digit = value*pow(pow(8, j, 9), -1, 9) % 9
        if digit > 4:
            digit -= 9
        require((value-digit*8**j) % 9 == 0, 'Exact balanced digit division')
        value = (value-digit*8**j)//9
        coeffs[j] = digit
    coeffs[0] = value
    return coeffs
