"""Complete smaller-source bank for the fixed-endpoint inverse repair."""

from .obligations import require


def main():
    r, endpoint, target_time = (448, 1535, 22)
    bank = {}
    for start in range(2, r):
        x, t, word = (start, 0, "")
        seen = set()
        while x not in seen:
            seen.add(x)
            bank.setdefault(x, (start, t, word))
            bit = int(x % 2 == 0)
            x = 3 * x // 2 if bit else (x + 1) // 2
            word += str(bit)
            t += 1
            require(t < 10000, "t < 10000")
        require(x in (2, 3), "x in (2, 3)")
    x, first, source_word = (r, None, "")
    for t in range(10000):
        if t == target_time:
            require(x == endpoint, "x == endpoint")
        if x in bank and first is None:
            first = dict(
                time=t,
                endpoint=x,
                smaller_source=bank[x][0],
                smaller_length=bank[x][1],
                smaller_word=bank[x][2],
                source_word=source_word,
            )
        if t >= target_time and x < r:
            first_descent = t
            break
        bit = int(x % 2 == 0)
        source_word += str(bit)
        x = 3 * x // 2 if bit else (x + 1) // 2
    else:
        raise AssertionError("source cap")
    result = dict(
        r=r,
        tested_sources=r - 2,
        bank_size=len(bank),
        bank_max=max(bank),
        endpoint=endpoint,
        endpoint_in_complete_bank=endpoint in bank,
        endpoint_witness=bank.get(endpoint),
        first_bank_hit=first,
        first_descent=first_descent,
    )
    return result
