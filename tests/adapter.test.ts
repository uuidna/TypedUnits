import test from "node:test";
import assert from "node:assert/strict";
import { assertProofReceipt, callQpuTool, callQpuToolExpectError, getQuantumlibEntry, listQpuTools, REPOSITORY, runModelProbe } from "../src/index.ts";

test(`${REPOSITORY} TypeScript adapter connects cleanly and tests all mapped tools`, async () => {
  const { tools } = await listQpuTools();
  for (const reqTool of ["chemistry-simulation", "processor", "echo_benchmark"]) assert.ok(tools.some((t) => t.name === reqTool));
  const meta = await getQuantumlibEntry();
  assert.equal(meta.structuredContent.repositories[0].sealed, true);
  assertProofReceipt(meta);

  const probe = await runModelProbe();
  assertProofReceipt(probe);
  assert.equal(probe.structuredContent.qubits, 105);

  const chem = await callQpuTool("chemistry-simulation", { bond_length: 0.7414 });
  assertProofReceipt(chem);
  assert.ok("units" in chem.structuredContent);

  const echo = await callQpuTool("echo_benchmark", {});
  assertProofReceipt(echo);
  assert.equal(echo.structuredContent.speedup, 13000);

  await callQpuToolExpectError("processor", { name: "NoSuchProcessor" });
});
