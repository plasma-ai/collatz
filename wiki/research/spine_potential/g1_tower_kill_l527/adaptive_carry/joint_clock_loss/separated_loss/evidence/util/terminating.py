"""Terminating integer lifts of arbitrarily long constant-depth pd chains."""
import bootstrap
from checks import require
import json

def log2_mod_power3(target, n):
    e = 0 if target % 3 == 1 else 1
    modulus = 3
    order = 2
    for _ in range(1, n):
        modulus *= 3
        e = next((e + j * order for j in range(3) if pow(2, e + j * order, modulus) == target % modulus))
        order *= 3
    require(pow(2, e, modulus) == target % modulus, 'pow(2, e, modulus) == target % modulus')
    return (e, order)

def lift(theta, k):
    a = 3 ** theta
    b = 1 << theta + 1
    E = sum((a ** (k - 1 - i) * b ** i for i in range(k)))
    mod = a ** (k + 1)
    target = (a * E * pow(b ** k, -1, mod) - 1) % mod
    G, order = log2_mod_power3(target, theta * (k + 1))
    while G < 3 or b ** k * ((1 << G) + 1) <= a * E:
        G += order
    num = b ** k * ((1 << G) + 1) - a * E
    require(num % mod == 0, 'num % mod == 0')
    M = num // mod
    require(M > 0 and M % 2 == 1, 'M > 0 and M % 2 == 1')
    m = M
    banks = [M]
    x = (M << theta) - 1
    for i in range(k + 1):
        require(x == (m << theta) - 1, 'x == (m << theta) - 1')
        for j in range(theta):
            require(x % 2 == 1, 'x % 2 == 1')
            x = (3 * x + 1) // 2
        require(x == a * m - 1 and x % 2 == 0, 'x == a * m - 1 and x % 2 == 0')
        if i < k:
            x //= 2
            require((a * m + 1) % b == 0, '(a * m + 1) % b == 0')
            m = (a * m + 1) // b
            require(m % 2 == 1, 'm % 2 == 1')
            banks.append(m)
    require(x == 1 << G, 'x == 1 << G')
    for i in range(k):
        c = i * (theta + 1)
        next_score = 3 * theta - 2 * (c + theta + 1)
        require(3 * theta - 2 * c > next_score > -2 * (c + theta), '3 * theta - 2 * c > next_score > -2 * (c + theta)')
        for j in range(theta):
            score = 3 * (theta - j) - 2 * (c + j)
            is_pd = score >= next_score
            require(is_pd == (5 * j <= 2 * theta + 2), 'is_pd == (5 * j <= 2 * theta + 2)')
    last_c = k * (theta + 1)
    last_score = 3 * theta - 2 * last_c
    first_tail_score = -2 * (last_c + theta)
    cycle_max = 3 - 2 * (last_c + theta + G)
    require(first_tail_score < last_score and cycle_max < first_tail_score, 'first_tail_score < last_score and cycle_max < first_tail_score')
    K = k * (theta + 1)
    require(b ** k * banks[-1] == a ** k * M + E, 'b ** k * banks[-1] == a ** k * M + E')
    return dict(theta=theta, resets=k, terminal_halvings=G, source_bits=M.bit_length(), joint_clock=K, min_pd_depth_before_final_run=theta - (2 * theta + 2) // 5, discrete_log_modulus_exponent=theta * (k + 1), all_checks=True)
if __name__ == '__main__':
    for theta, k in [(2, 1), (2, 2), (2, 3), (2, 4), (3, 1), (3, 2), (3, 3), (4, 1), (4, 2)]:
        print(json.dumps(lift(theta, k)), flush=True)
