import json
import subprocess
import sys
from pathlib import Path

def block(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    assert lines[0].startswith("```") and lines[-1] == "```"
    return "\n".join(lines[1:-1])

enumerator, counter, data, certificate = sys.argv[1:]
expected = json.loads(block(certificate))
for program in [enumerator, counter]:
    output = subprocess.check_output([sys.executable, "-c", block(program), data], text=True)
    result = json.loads(output)
    if result != expected:
        raise ValueError(f"{program}: {result} differs from {expected}")
print("Independent quorum and lane checks agree.", json.dumps(expected, separators=(",", ":")))
