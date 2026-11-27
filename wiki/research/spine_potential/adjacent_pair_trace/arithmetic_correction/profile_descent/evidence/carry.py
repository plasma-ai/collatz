"""Exhaust all possible better-clock sources for the fixed carry witness."""

from fractions import Fraction as Q

from util import require


def run():
    source, length = 28923, 64
    endpoint = source
    odds = 0
    word = []
    for time in range(1, length + 1):
        bit = endpoint % 2
        word.append(str(bit))
        odds += bit
        endpoint = (3 * endpoint + 1) // 2 if bit else endpoint // 2
        require(3**odds > 2**time, "all nonempty prefix clocks exceed one")
    require((endpoint, odds) == (171584, 42), "witness endpoint and odd count")
    clock = Q(3**odds, 2**length)
    height = endpoint / clock
    normalized_carry = height - source
    require(normalized_carry == Q(440712492647739077837, 109418989131512359209)
            and normalized_carry > 4, "carry exceeds four")
    cutoff = height.numerator // height.denominator
    require(cutoff == 28927, "complete source cutoff")
    hits = []
    maximum_steps = maximum_state = 0
    for seed in range(1, cutoff + 1):
        x, p = seed, 0
        seen = {}
        for t in range(10000):
            if x in seen:
                old_t, old_p = seen[x]
                require(3 ** (p - old_p) < 2 ** (t - old_t), "every eventual cycle contracts")
                maximum_steps = max(maximum_steps, t)
                break
            seen[x] = (t, p)
            maximum_state = max(maximum_state, x)
            if x == endpoint:
                candidate = Q(3**p, 2**t)
                require(candidate <= clock, "no better hit before first repetition")
                hits.append((seed, t, p))
            if x % 2:
                x = (3 * x + 1) // 2
                p += 1
            else:
                x //= 2
        else:
            raise ValueError(f"uncertified source {seed}: no repeat within the declared cap")
    require(hits == [(28923, 64, 42)], "complete list of possible improving-source hits")
    require(maximum_steps == 195 and maximum_state == 53179010,
            "exhaustion bounds reproduced")
    return {"source": source, "endpoint": endpoint, "length": length, "odd_count": odds,
            "word": "".join(word), "clock": str(clock), "physical_height": str(height),
            "normalized_carry": str(normalized_carry), "source_cutoff": cutoff,
            "hits": hits, "maximum_steps_to_repeat": maximum_steps,
            "maximum_state": maximum_state}
