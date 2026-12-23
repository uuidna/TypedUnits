import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

export const REPOSITORY = "TypedUnits";

const SRC = fileURLToPath(new URL(".", import.meta.url));

export interface BohrAngstromMolecule {
  repository: string;
  bondLength: { angstrom: number; bohr: number; nanometer: number; picometer: number };
  bohrRadius: { meter: number; angstrom: number };
  typedunits: string;
}

export interface QuantumlibMetadata {
  repository: string;
  upstream: string;
  package: string;
  module: string;
  version: string;
  functions: string[];
}

function runPython<T>(args: string[]): T {
  const python = process.env.PYTHON ?? "python3";
  const run = spawnSync(python, ["-m", "typedunits_qpu", ...args], {
    encoding: "utf8",
    env: { ...process.env, PYTHONPATH: [SRC, process.env.PYTHONPATH].filter(Boolean).join(":") },
  });
  if (run.error) throw run.error;
  const out = JSON.parse(run.stdout || "{}");
  if (run.status !== 0) throw new Error(out.error ?? run.stderr);
  return out as T;
}

export function quantumlibMetadata(): QuantumlibMetadata {
  return runPython<QuantumlibMetadata>(["metadata"]);
}

export function bohrAngstromMolecule(bondLength = 0.7414): BohrAngstromMolecule {
  return runPython<BohrAngstromMolecule>(["bohr_angstrom_molecule", String(bondLength)]);
}
