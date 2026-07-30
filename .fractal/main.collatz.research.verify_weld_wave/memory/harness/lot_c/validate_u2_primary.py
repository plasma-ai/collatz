#!/usr/bin/env python3
"""Parse Ivanov's U2 appendix independently and compare every row to the asset.

Input is `pdftotext -layout` output from Ivanov's primary 2015 thesis,
HAL identifier tel-01272318.  This parser was written for the verification leg;
it shares neither code nor a transcription capsule with the frozen evidence.
"""

import argparse
import json
import re
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--text", type=Path, required=True)
    parser.add_argument("--asset", type=Path, required=True)
    args = parser.parse_args()

    raw_text = args.text.read_text(encoding="utf-8")
    start_marker = "The following is the program of the weakly universal 2-register machine U2"
    end_marker = "The following is the program of the strongly universal 3-register machine U3"
    assert raw_text.count(start_marker) == 1
    assert raw_text.count(end_marker) == 1
    section = raw_text.split(start_marker, 1)[1].split(end_marker, 1)[0]

    token = re.compile(
        r"\(q(?P<state>\d+)\s*,\s*"
        r"(?:(?P<stop>Stop)|"
        r"A\((?P<acounter>[01])\)\s*,\s*q(?P<atarget>\d+)|"
        r"S\((?P<scounter>[01])\)\s*,\s*q(?P<snz>\d+)\s*,\s*q(?P<szero>\d+))"
        r"\s*\)"
    )
    parsed: dict[int, dict] = {}
    for match in token.finditer(section):
        state = int(match.group("state"))
        assert state not in parsed
        if match.group("stop") is not None:
            row = {"state": state, "op": "H"}
        elif match.group("acounter") is not None:
            row = {
                "state": state,
                "op": "I",
                "counter": int(match.group("acounter")),
                "target": int(match.group("atarget")),
            }
        else:
            row = {
                "state": state,
                "op": "D",
                "counter": int(match.group("scounter")),
                "nonzero": int(match.group("snz")),
                "zero": int(match.group("szero")),
            }
        parsed[state] = row

    asset_rows = json.loads(args.asset.read_text(encoding="utf-8"))
    asset = {
        int(row["state"]): {key: value for key, value in row.items() if key != "block"}
        for row in asset_rows
    }
    assert sorted(parsed) == list(range(1, 279)), sorted(
        set(range(1, 279)) - set(parsed)
    )
    assert sorted(asset) == list(range(1, 279))
    mismatches = [
        (state, parsed[state], asset[state])
        for state in range(1, 279)
        if parsed[state] != asset[state]
    ]
    assert not mismatches, mismatches[:10]

    census = {"I": 0, "D": 0, "H": 0}
    for row in parsed.values():
        census[row["op"]] += 1
    assert census == {"I": 165, "D": 112, "H": 1}
    print(
        "PASS primary U2 transcription:",
        {
            "rows": len(parsed),
            "census": census,
            "row_mismatches": len(mismatches),
            "source": "Ivanov 2015, tel-01272318, Appendix",
        },
    )


if __name__ == "__main__":
    main()
