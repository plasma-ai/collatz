"""Fixed original integer, zero ternary refinement, and bounded-price tests.

No changing CRT representatives: every row uses the same ordinary n.
The growing inverse branch is deliberately not a contraction certificate.
"""
from fractions import Fraction as F

def T(x, sign=1):
    return (3 * x + sign) // 2 if x % 2 else x // 2

def require(ok, message):
    if not ok:
        raise AssertionError(message)

def run():
    n = 1339440543
    x, P, Q = (n, F(1), F(0))
    incoming = []
    for _ in range(9):
        b = x % 2
        incoming.append(b)
        x = T(x)
        P, Q = (F(3 ** b, 2) * P, F(3 ** b, 2) * Q + F(b, 2))
    require(x == P * n + Q and x % 8 == 3, 'literal B depth-two entry')
    z = (17 * x - 75) // 32
    require(32 * z == 17 * x - 75 and z == 3039493405, 'original B target')
    M = 729 * 2 ** 64
    c = F(17, 32) * P * M
    require(c.denominator == 1 and M > n and (z > n), 'initial fixed progression')
    c = int(c)
    rows = []
    refining = 0
    derivative = F(1)
    inverse_deposit = F(0)
    target = z
    initial_price = F(c, M)
    initial_normalized_value = F(z) / initial_price
    odd_charge = F(0)
    all_charge = F(0)
    for block in range(80):
        k = next((k for k in range(3, 7) if (2 ** k * z - 1) % 3 == 0 and (2 ** k * z - 1) // 3 % 3 != 0))
        t = k - 1
        old_z, old_M, old_c = (z, M, c)
        old_price = F(c, M)
        all_charge += sum((1 / (old_price * 2 ** i) for i in range(1, t + 1)), F(0))
        z *= 2 ** t
        c *= 2 ** t
        derivative *= 2 ** t
        inverse_deposit *= 2 ** t
        if c % 3:
            digit = (2 - z) * pow(c, -1, 3) % 3
            require(digit == 0, 'same original n forces the zero digit')
            M *= 3
            c *= 2
            refining += 1
        else:
            require(z % 3 == 2, 'uniform integral odd inverse')
            c = 2 * c // 3
        z = (2 * z - 1) // 3
        derivative *= F(2, 3)
        inverse_deposit = F(2, 3) * inverse_deposit + F(1, 3)
        require(z == derivative * target - inverse_deposit, 'positive inverse carry formula')
        require(z > old_z > n and z % 3 != 0, 'growing actual positive branch')
        require(F(c, M) == F(old_c, old_M) * F(2 ** k, 3), 'affine price update')
        odd_charge += 1 / F(c, M)
        all_charge += 1 / F(c, M)
        require(F(z) / F(c, M) == initial_normalized_value - odd_charge / 3, 'exact price-weighted inverse carry telescope')
        require(all_charge == F(4 * target + 1) / initial_price - F(4 * z + 1) / F(c, M), 'exact all-step inverse price telescope')
        require(all_charge < 6 * initial_normalized_value + 1 / initial_price, 'all inverse steps have a finite reciprocal-price budget')
        require(F(c, M) > 1, 'no contraction acceptance on this branch')
        y = T(z)
        for _ in range(t):
            require(y % 2 == 0, 'literal even suffix')
            y = T(y)
        require(y == old_z, 'literal inverse block returns to previous target')
        if block < 5 or block in (12, 13, 14, 39, 79):
            rows.append(dict(block=block + 1, n=n, inverse_even_steps=t, ancestor=str(z), modulus=str(M), coefficient=str(c), normalized_slope=str(F(c, M)), zero_refinements=refining))
    signed = [5]
    for _ in range(3):
        signed.append(T(signed[-1], -1))
    require(signed == [5, 7, 10, 5], 'signed positive cycle')
    require(F(8, 9) * 5 + F(5, 9) == 5, 'signed inverse positive deposit')
    paid_word = '111111101101110001011110010'
    v, price = (target, F(17, 32) * P)
    prices = [price]
    inverse_values = [v]
    for bit in reversed(paid_word):
        if bit == '1':
            require(v % 3 == 2, 'actual paid odd inverse')
            v = (2 * v - 1) // 3
            price *= F(2, 3)
        else:
            v *= 2
            price *= 2
        prices.append(price)
        inverse_values.append(v)
    require(v == 1053000319 < n, 'known original descent')
    require(price == F(139264, 177147) < 1, 'known final price')
    require(max(prices) == F(51, 2), 'necessary excursion on this paid path')
    paid_excursion = dict(original=n, paid=v, word=paid_word, initial_price=str(prices[0]), peak_price=str(max(prices)), peak_inverse_value=max(inverse_values), final_price=str(price))
    cyclic_price = F(1)
    cyclic_odd_charge = F(0)
    cyclic_all_charge = F(0)
    for _ in range(40):
        cyclic_price *= 2
        cyclic_all_charge += 1 / cyclic_price
        cyclic_price *= F(2, 3)
        cyclic_all_charge += 1 / cyclic_price
        cyclic_odd_charge += 1 / cyclic_price
    require(cyclic_price == F(4, 3) ** 40, 'fixed integer cycle has growing price')
    require(cyclic_odd_charge == 3 * (1 - F(3, 4) ** 40), 'cycle odd-charge telescope')
    require(cyclic_all_charge == 5 * (1 - F(3, 4) ** 40), 'cycle full-charge sum')
    require(F(17 * 59 - 75, 32) == 29 and T(58) == 29 < 58 < 59, 'source 58 pays n=59 through B(59)')
    require(F(17, 16) * 59 > 59 and F(17, 16) * 59 - F(75, 16) == 58, 'negative carry can pay a source even at price greater than one')
    input_word = [1] * 5 + [0] + [1, 1, 0] * 14
    carry, odds = (0, 0)
    for i, bit in enumerate(input_word):
        if bit:
            carry = 3 * carry + 2 ** i
            odds += 1
    mod2 = 2 ** len(input_word)
    residue = -carry * pow(3 ** odds, -1, mod2) % mod2
    nn = residue + mod2 * ((32076 - residue) * pow(mod2, -1, 177147) % 177147)
    nn += 64 * mod2 * 177147
    mm = F(139264 * nn - 270459, 177147)
    require(mm.denominator == 1 and 0 < mm < nn, 'one paid ordinary source')
    mm = int(mm)
    word = paid_word
    xx, yy, px, py = (nn, mm, F(1), F(1))
    for _ in range(9):
        px *= F(3 if xx % 2 else 1, 2)
        xx = T(xx)
    for bit in word:
        require(yy % 2 == int(bit), 'paid original output word')
        py *= F(3 if yy % 2 else 1, 2)
        yy = T(yy)
    price_rows = []
    for j in range(10):
        require(32 * yy == 17 * xx - 75, 'later B endpoint')
        price = F(17, 32) * px / py
        require(price == F(139264, 177147), 'intrinsic price unchanged')
        kappa_t = F(xx, 1) / px
        require(mm < price * kappa_t < nn, 'finite completion bound already pays n')
        k_input, k_output = (F(xx + 1) / px, F(yy + 1) / py)
        require(mm + 1 <= k_output <= price * k_input < F(9, 10) * k_input, 'strict completion cap on the same paid integer and original clocks')
        price_rows.append(dict(target=j, original=str(nn), paid=str(mm), input_state=str(xx), target_state=str(yy), input_clock=9 + 3 * j, output_clock=len(word) + 3 * j, lambda_value=str(price), finite_bound=str(price * kappa_t), source_completion=str(k_output), input_completion=str(k_input), cap='9/10'))
        for expected in (1, 1, 0):
            require(xx % 2 == yy % 2 == expected, 'next literal B code')
            px *= F(3 if xx % 2 else 1, 2)
            py *= F(3 if yy % 2 else 1, 2)
            xx, yy = (T(xx), T(yy))
    out = dict(original=n, input_prefix=''.join(map(str, incoming)), original_target=target, blocks=80, zero_refinements=refining, rows=rows, paid_excursion=paid_excursion, price_only_nonconverse=dict(original=59, paid=58, target=29, price='17/16', carry_credit='75/16'), inverse_charge=dict(initial_normalized_value=str(initial_normalized_value), odd_sum=str(odd_charge), all_sum=str(all_charge), positive_cycle_rounds=40), same_price_fixture=price_rows, signed_cycle=signed, scope='Infinite legal zero-tail branch; not a source-price-admissible descent.')
    return out
