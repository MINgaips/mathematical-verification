"""Check Lean axiom reports for the two trusted public examples.

Vérifie les rapports d'axiomes des deux exemples publics de confiance.
This is not a sandbox or a validator for arbitrary untrusted Lean code.
"""
import re
import sys
from pathlib import Path

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
EXPECTED = {"algebra_smoke", "rational_smoke"}
REPORT = re.compile(r"^'([^']+)' depends on axioms: \[(.*?)\]$")
NO_AXIOMS = re.compile(r"^'([^']+)' does not depend on any axioms$")

def check(log: str) -> None:
    seen = set()
    for line in log.splitlines():
        match = REPORT.fullmatch(line.strip())
        empty = NO_AXIOMS.fullmatch(line.strip())
        if not (match or empty):
            continue
        name = (match or empty).group(1)
        if name not in EXPECTED or name in seen:
            raise ValueError(f"Unexpected or duplicate theorem: {name}")
        axioms = {a.strip() for a in match.group(2).split(",") if a.strip()} if match else set()
        if axioms - ALLOWED:
            raise ValueError(f"{name}: unexpected axioms {sorted(axioms - ALLOWED)}")
        seen.add(name)
    if seen != EXPECTED:
        raise ValueError(f"Missing reports: {sorted(EXPECTED - seen)}")

if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]).read_text(encoding="utf-8"))
    except (OSError, ValueError, IndexError) as error:
        sys.exit(f"Axiom check failed: {error}")
    print("Axiom check passed for both public examples.")
