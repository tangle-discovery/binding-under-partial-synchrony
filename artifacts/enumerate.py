import itertools
import json
import sys

def read_page(path):
    with open(path, encoding="utf-8") as stream:
        lines = stream.read().splitlines()
    return json.loads("\n".join(lines[1:-1]))

def subsets(universe, size):
    return [frozenset(group) for group in itertools.combinations(universe, size)]

def inspect_quorums(n, f):
    nodes = range(n)
    q = n - f
    quorums = subsets(nodes, q)
    committees = subsets(nodes, f + 1)
    worst_intersection = n
    smallest_committee_witness = n
    cases = 0
    for b in range(f + 1):
        for faulty in subsets(nodes, b):
            for left, right in itertools.product(quorums, repeat=2):
                common_honest = (left & right) - faulty
                worst_intersection = min(worst_intersection, len(common_honest))
                cases += 1
            for committee in committees:
                smallest_committee_witness = min(smallest_committee_witness, len(committee - faulty))
            assert any(committee.isdisjoint(faulty) for committee in committees)
    return [n, f, cases, worst_intersection, smallest_committee_witness]

def inspect_lane(commands):
    empty = None
    fills = [empty] + commands
    honest_violations = 0
    inconsistent_evidence = 0
    valid_abort_examples = 0
    for reserve, order, released, final in itertools.product(fills, fills, [False, True], fills):
        valid_block = final == reserve or (final is empty and released)
        honest_signatures = ((order is empty or order == reserve)
                             and (order is empty or not released))
        if not valid_block:
            continue
        # Model an authentic ORDER and ACK for 'order', if present.
        singleton_proof = order is not empty and final != order
        honest_violations += int(singleton_proof and honest_signatures)
        if singleton_proof:
            inconsistent_evidence += int(order == reserve and not released)
            valid_abort_examples += int(order == reserve and released)
    return [honest_violations, inconsistent_evidence, valid_abort_examples]

cases = read_page(sys.argv[1])
print(json.dumps({"quorums": [inspect_quorums(*case) for case in cases["parameters"]],
                  "lane": inspect_lane(cases["commands"])}, separators=(",", ":")))
