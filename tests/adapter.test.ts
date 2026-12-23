import test from "node:test";
import assert from "node:assert/strict";
import { bohrAngstromMolecule, quantumlibMetadata, REPOSITORY } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter computes locally through upstream TypedUnits`, () => {
  assert.equal(quantumlibMetadata().module, "tunits");
  const r = bohrAngstromMolecule(0.7414);
  assert.equal(r.bondLength.angstrom, 0.7414);
  assert.ok(Math.abs(r.bondLength.bohr * r.bohrRadius.angstrom - 0.7414) < 1e-12);
  assert.throws(() => bohrAngstromMolecule(0), /positive/);
});
