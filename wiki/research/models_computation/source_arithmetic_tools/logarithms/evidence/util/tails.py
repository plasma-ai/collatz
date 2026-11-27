from checks import require
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
import json
from forms import word_inputs
p, q, R = (243, 128, 115)
beta = F(q, p)

def e_interval(word, start, length=80):
    """Enclose every infinite positive-gap continuation of this prefix."""
    total, power, sign = (F(0), F(1), 1)
    for gap in word[start:start + length]:
        total += sign * power
        power *= beta ** gap
        sign *= -1
    require(len(word[start:start + length]) == length, 'len(word[start:start + length]) == length')
    return (total, total + power) if sign == 1 else (total - power, total)

def linear_interval(terms):
    lo = hi = F(0)
    for scalar, (a, b) in terms:
        if scalar < 0:
            a, b = (b, a)
        lo += scalar * a
        hi += scalar * b
    return (lo, hi)

def main():
    counts = Counter()
    for root, ys, word, back in word_inputs():
        counts['complete_words'] += 1
        B = len(word)
        tails = [F(0)] * (B + 1)
        for j in range(B - 1, -1, -1):
            tails[j] = (1 - beta) * word[j] + beta * tails[j + 1]
        xi = ys[0] + tails[0]
        require(xi > 0 and 0 <= xi - ys[0] < 1, 'xi > 0 and 0 <= xi - ys[0] < 1')
        for j in range(B + 1):
            require(xi / beta ** j - ys[j] == tails[j], 'xi / beta ** j - ys[j] == tails[j]')
            counts['source_endpoint_identities'] += 1
        U = V = F(0)
        for j in range(B, 0, -1):
            current = word[j] if j < B else 0
            previous = word[j - 1]
            U = current - previous + beta * U
            if j == B:
                V = -1 / (1 - beta)
            V = current + previous - 1 + beta * V
            require(U == tails[j] - previous, 'U == tails[j] - previous')
            require((1 - beta) * V == (1 + beta) * U + 2 * previous - 1, '(1 - beta) * V == (1 + beta) * U + 2 * previous - 1')
            require(abs(U) <= 1, 'abs(U) <= 1')
            counts['shifted_switch_identities'] += 1
    older, newer = ([2], [2, 1, 1])
    for _ in range(10):
        older, newer = (newer, newer + older + older)
    gaps = newer
    Es = [F(1)] * (len(gaps) + 1)
    for j in range(len(gaps) - 1, -1, -1):
        Es[j] = 1 - beta ** gaps[j] * Es[j + 1]
    for i in range(1, 65):
        k = next((j + 1 for j in range(len(gaps) - i) if gaps[j] != gaps[i + j]))
        a, b = (sum(gaps[:k]), sum(gaps[i:i + k]))
        correct = (-1) ** k * (beta ** a * Es[k] - beta ** b * Es[i + k])
        require(Es[0] - Es[i] == correct, 'Es[0] - Es[i] == correct')
        counts['corrected_prefix_identities'] += 1
    E0, E1, E2 = (e_interval(gaps, j) for j in range(3))
    candidate_residual = linear_interval([(1 + beta ** 2, E0), (-(1 + beta), E1)])
    corrected_residual = linear_interval([(1, E0), (beta ** 2 - 1, E1), (-beta, E2)])
    require(candidate_residual[0] * candidate_residual[1] > 0, 'candidate_residual[0] * candidate_residual[1] > 0')
    require(corrected_residual[0] <= 0 <= corrected_residual[1], 'corrected_residual[0] <= 0 <= corrected_residual[1]')
    prod = F(1)
    for j in range(7):
        prod *= 1 - beta ** 2 ** j
    u = beta ** 128
    Elo = (1 - (1 - beta) * prod) / (2 * beta)
    Ehi = (1 - (1 - beta) * prod * (1 - u / (1 - u))) / (2 * beta)
    require(Ehi < 1 / (1 + beta ** 3), 'Ehi < 1 / (1 + beta ** 3)')
    require(1 / (1 + beta) < Elo, '1 / (1 + beta) < Elo')
    require(1 / (1 + beta ** 2) < Elo, '1 / (1 + beta ** 2) < Elo')
    result = dict(counts=dict(counts), candidate_lemma6_i1_residual_interval=[str(v) for v in candidate_residual], candidate_residual_diagnostic=[float(v) for v in candidate_residual], corrected_lemma6_i1_residual_interval=[str(v) for v in corrected_residual], gap3_lower=str(1 / (1 + beta ** 3)), E_diagnostic=[float(Elo), float(Ehi)], scope='Exact algebra and a supplied-display index diagnostic only; no infinite positive source or uniform arithmetic estimate constructed.')
    return result
