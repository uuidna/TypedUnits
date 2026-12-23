"""JSON command line: python -m typedunits_qpu metadata | bohr_angstrom_molecule <bond_length>."""

from __future__ import annotations

import json
import sys

from .adapter import bohr_angstrom_molecule, quantumlib_metadata


def main(argv: list[str]) -> int:
    try:
        if argv[:1] == ["metadata"]:
            result = quantumlib_metadata()
        elif argv[:1] == ["bohr_angstrom_molecule"] and len(argv) == 2:
            result = bohr_angstrom_molecule(float(argv[1]))
        else:
            print(json.dumps({"error": "usage: metadata | bohr_angstrom_molecule <bond_length>"}))
            return 2
    except ValueError as error:
        print(json.dumps({"error": str(error)}))
        return 2
    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
