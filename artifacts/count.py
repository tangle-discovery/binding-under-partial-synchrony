import json
import sys
from math import comb

with open(sys.argv[1], encoding="utf-8") as stream:
    config = json.loads("\n".join(stream.read().splitlines()[1:-1]))
rows = []
for n, f in config["parameters"]:
    q = n - f
    # The two complements can be disjoint and all f faults can lie in the intersection.
    low = max(0, 2 * q - n - f)
    experiments = sum(comb(n, b) for b in range(f + 1)) * comb(n, q) ** 2
    rows.append([n, f, experiments, low, 1])
# With matching nonempty order and reservation a differing valid final value
# must be empty and must carry release. There is one such row for each command.
print(json.dumps({"quorums": rows, "lane": [0, 0, len(config["commands"])]},
                 separators=(",", ":")))
