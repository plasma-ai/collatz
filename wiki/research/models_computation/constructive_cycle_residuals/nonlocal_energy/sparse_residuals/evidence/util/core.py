from checks import require
import itertools

'Exact sparse odd-sum certificate test; no floating point in predicates.'


def source(w, p=3, c=1):
    K = len(w)
    A = sum(w)
    D = (1 << A) - p**K
    r = sum((p ** (K - 1 - j) << sum(w[:j]) for j in range(K))) * c
    rs = []
    for e in w:
        rs.append(r)
        require((p * r + c * D) % (1 << e) == 0, '(p * r + c * D) % (1 << e) == 0')
        r = p * r + c * D >> e
    require(r == rs[0], 'r == rs[0]')
    nums = list(rs)
    labs = [f'x{i}' for i in range(K)]
    for i in range(K):
        if w[(i - 1) % K] > 1:
            k = 1
            while w[(i + k - 1) % K] == 1:
                k += 1
            v = (p - 2) * rs[i] + c * D
            require(v % (1 << k) == 0, 'v % (1 << k) == 0')
            nums.append(v >> k)
            labs.append(f'q{i}')
    require(all((n % 2 for n in nums)), 'all((n % 2 for n in nums))')
    if D < 0:
        D = -D
        nums = [-n for n in nums]
    return (D, nums, labs)


P3 = [3**b for b in range(1000)]
V3 = []
for a in range(3**8):
    b = 0
    if a:
        while a % 3 == 0:
            a //= 3
            b += 1
    V3.append(b)


def free3(N):
    N = abs(N)
    require(N, 'N')
    while N % 6561 == 0:
        N //= 6561
    return N // P3[V3[N % 6561]]


def sparse(nums, D, limit=3, early=None):
    """All support<=limit and nonzero entries ±1,±2 with odd sum.
    Return actual minimum, unless early finds a value < early*D.
    Enumerate up to overall sign via position of unique odd coefficient,
    or all-odd triples. Input odd ensures exact nonzero numerator.
    """
    best = None
    witness = None
    count = 0

    def consider(N, terms):
        nonlocal best, witness, count
        s = free3(N)
        if s < D:
            count += 1
        if best is None or s < best:
            best, witness = (s, terms)
        return early is not None and s < early * D

    for i, x in enumerate(nums):
        if consider(x, [(1, i)]):
            return (best, witness, count, False)
    if limit >= 2:
        for i, x in enumerate(nums):
            for j, y in enumerate(nums):
                if i == j:
                    continue
                if consider(x + 2 * y, [(1, i), (2, j)]):
                    return (best, witness, count, False)
                if consider(x - 2 * y, [(1, i), (-2, j)]):
                    return (best, witness, count, False)
    if limit >= 3:
        for i, j, k in itertools.combinations(range(len(nums)), 3):
            x, y, z = (nums[i], nums[j], nums[k])
            for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                if consider(x + a * y + b * z, [(1, i), (a, j), (b, k)]):
                    return (best, witness, count, False)
            for oi, oj, ok in ((i, j, k), (j, i, k), (k, i, j)):
                x, y, z = (nums[oi], 2 * nums[oj], 2 * nums[ok])
                for a, b in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
                    if consider(x + a * y + b * z, [(1, oi), (2 * a, oj), (2 * b, ok)]):
                        return (best, witness, count, False)
    return (best, witness, count, True)
