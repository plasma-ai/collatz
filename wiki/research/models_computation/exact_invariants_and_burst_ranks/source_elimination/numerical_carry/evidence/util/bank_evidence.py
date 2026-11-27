"""Exact full-bank language and nonzero-defect calibration checks."""
from pathlib import Path
import json
from . import carry, burst


def run(checker, output: Path, quick: bool = False):
    # Both modes retain the full small domain; no giant integer is expanded.
    parser = carry.check_parser()
    failure = carry.relaxed_failure()
    controls = carry.controls()
    small = carry.base_payer()
    calibrated = [burst.test(7429), burst.test(7429 + 2**2048)]
    checker.check("complete fixed-domain carry parser", parser == {"panels": 11088, "witnesses": 84})
    checker.check("whole resolved smaller bank misses41", all(41 not in path for path in failure["all_small_paths"].values()))
    checker.check("first smaller-bank source meeting", failure["first_merger"] == {"clock": 59, "value": 23})
    checker.check("nonpower paid-original calibration", calibrated[0]["OOE_donor_integral"] and calibrated[0]["c_mod81"] == 13)
    checker.check("distinct original guard fails", not calibrated[1]["OOE_donor_integral"] and calibrated[1]["original_mod9"] == 0)
    checker.check("nonzero literal numerical defect", calibrated[0]["numerical_defect"] == "1529*3^N")
    checker.check("four whole control cycles", len(controls) == 4)
    result = {"parser": parser, "relaxed_failure": failure, "controls": controls,
              "small_calibrations": small, "calibrated_originals": calibrated,
              "scope": "exact finite parser tests, complete resolved bank below27, and two explicitly fixed ordinary originals"}
    output.mkdir(parents=True, exist_ok=True)
    (output / "bank.json").write_text(json.dumps(result, indent=2) + "\n")
    return result
