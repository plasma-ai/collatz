"""Replay odd-debt stages, preserving every native inverse phase choice."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "evidence"))
from util.order_grammar import edges


def main():
    count = 0
    for d in range(1, 26, 2):
        c = 2**d - 1
        for u in range(4, 13):
            # Choose the first four admitted even Q above the positivity floor.
            floor = max(0, (73 * c) // (64 * 3 ** (u - 4)))
            good = 0
            Q = floor
            while good < 4:
                Q += 1
                num = Q * 3**u - 73 * c
                if num <= 0 or num % 17 or (num // 17) % 2 != 1:
                    continue
                M = num // 17
                M4 = (64 * Q * 3 ** (u - 4) - 73 * c) // 17
                if M4 <= 0:
                    raise AssertionError("positive continuing boundary")
                stop = (d, -M4, 0, 0)
                todo = [(d, -M, 0, 0)]
                seen = set()
                while todo:
                    state = todo.pop()
                    if state in seen:
                        continue
                    seen.add(state)
                    if state[0] != d or state[1] >= 0:
                        raise AssertionError(
                            ("unchanged debt and negative carry", state)
                        )
                    if state != stop:
                        todo.extend(t for t, _, _ in edges(state, True))
                    if len(seen) > 16:
                        raise AssertionError("unexpected continuing branch")
                if len(seen) != 16 or stop not in seen:
                    raise AssertionError("complete sixteen-state stage")
                good += 1
                count += 1
    if count != 468:
        raise AssertionError("complete odd-debt sample")
    print(f"Complete odd-debt stage checks: {count}")


if __name__ == "__main__":
    main()
