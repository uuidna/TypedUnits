"""TypedUnits adapter backed by https://qpu.uuidna.com/api/mcp."""

from __future__ import annotations

from typing import Any
from .mcp_client import call_tool

REPOSITORY = "TypedUnits"


def quantumlib_metadata(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("quantumlib", {"repository": REPOSITORY, "documentation": True}, endpoint=endpoint)


def bohr_angstrom_molecule(bond_length: float = 0.7414, endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("chemistry-simulation", {"bond_length": bond_length}, endpoint=endpoint)


def willow_specs(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("processor", {"name": "Willow"}, endpoint=endpoint)


def quantum_echoes_benchmark(endpoint: str | None = None) -> dict[str, Any]:
    return call_tool("echo_benchmark", {}, endpoint=endpoint)
