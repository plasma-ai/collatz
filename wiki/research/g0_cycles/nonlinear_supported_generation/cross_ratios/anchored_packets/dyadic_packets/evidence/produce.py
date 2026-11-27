"""Optional finite discovery panels; output alone is not claim evidence.

Run from the repository root with the repository Python environment. Optional
positional modes select panels; with no modes all are regenerated. Memory may
reach a few hundred MiB, runtime is normally a few minutes. Exact ranges and
scope are stated on the owning research page. All output goes to output/.
"""

import argparse
import json

from util import attack_tests, carry_triplets, doubled_packets, press_tests, translation_triplets


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("modes",nargs="*",choices=["half","pairs","binary","double",
                                                 "symmetric","translations","packets"])
    args = parser.parse_args()
    modes = args.modes or ["half","pairs","binary","double","symmetric",
                           "translations","packets"]
    data = {}
    for mode in modes:
        if mode == "half":
            data[mode] = attack_tests.n1()
        elif mode == "pairs":
            data[mode] = attack_tests.n2()
        elif mode == "binary":
            data[mode] = press_tests.p5_binary()
        elif mode == "double":
            data[mode] = [press_tests.doubled(*p) for p in
                          [(3,2,3),(3,3,5),(3,4,7),(3,5,8),(3,6,10),(3,7,12),(5,3,7)]]
        elif mode == "symmetric":
            data[mode] = [carry_triplets.panel(l,(3**l).bit_length()) for l in range(3,16)]
        elif mode == "translations":
            data[mode] = translation_triplets.search()
        elif mode == "packets":
            data[mode] = [doubled_packets.panel(l,(3**l).bit_length()) for l in range(7,11)]
    (attack_tests.OUT/"diagnostics.json").write_text(json.dumps(data,indent=2)+"\n")


if __name__ == "__main__":
    main()
