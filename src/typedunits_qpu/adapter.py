"""TypedUnits conversions computed locally with the upstream typedunits (tunits) package."""

from __future__ import annotations

from importlib.metadata import version
from typing import Any

REPOSITORY = "TypedUnits"
UPSTREAM = "https://github.com/quantumlib/TypedUnits"
FUNCTIONS = ("bohr_angstrom_molecule",)


def bohr_angstrom_molecule(bond_length: float = 0.7414) -> dict[str, Any]:
    """A bond length given in angstrom, expressed in bohr, nm and pm by tunits."""
    if not bond_length > 0:
        raise ValueError(f"bond_length must be positive, got {bond_length}")
    import tunits

    length = bond_length * tunits.angstrom
    if not isinstance(length, tunits.Length):
        raise TypeError(f"tunits did not type {length!r} as a Length")
    return {
        "repository": REPOSITORY,
        "bondLength": {
            "angstrom": float(length["Ang"]),
            "bohr": float(length / tunits.bohr_radius),
            "nanometer": float(length["nm"]),
            "picometer": float(length["pm"]),
        },
        "bohrRadius": {
            "meter": float(tunits.bohr_radius["m"]),
            "angstrom": float(tunits.bohr_radius["Ang"]),
        },
        "typedunits": version("typedunits"),
    }


def quantumlib_metadata() -> dict[str, Any]:
    return {
        "repository": REPOSITORY,
        "upstream": UPSTREAM,
        "package": "typedunits",
        "module": "tunits",
        "version": version("typedunits"),
        "functions": list(FUNCTIONS),
    }
