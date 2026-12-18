import unittest
from typedunits_qpu.mcp_client import call_tool
from typedunits_qpu import bohr_angstrom_molecule, quantum_echoes_benchmark, quantumlib_metadata, willow_specs


class TypedUnitsAdapterTests(unittest.TestCase):
    def test_units_across_qpu(self) -> None:
        repo = quantumlib_metadata()["structuredContent"]["repositories"][0]
        self.assertEqual(repo["name"], "TypedUnits")
        self.assertTrue(repo["sealed"])
        chem = bohr_angstrom_molecule()["structuredContent"]
        self.assertAlmostEqual(chem["molecule"]["bondLength"], 0.7414, places=4)
        willow = willow_specs()["structuredContent"]
        self.assertEqual(willow["qubits"], 105)
        echo = quantum_echoes_benchmark()["structuredContent"]
        self.assertEqual(echo["speedup"], 13000)


    def test_full_use_cases(self) -> None:
        from typedunits_qpu.mcp_client import assert_proof_receipt
        assert_proof_receipt(call_tool("echo_benchmark", {}))
        with self.assertRaises(RuntimeError):
            call_tool("processor", {"name": "NoSuchProcessor"})


if __name__ == "__main__":
    unittest.main()
