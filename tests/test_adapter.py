import unittest

from typedunits_qpu import bohr_angstrom_molecule, quantumlib_metadata


class TypedUnitsAdapterTests(unittest.TestCase):
    def test_metadata_names_upstream_package(self) -> None:
        meta = quantumlib_metadata()
        self.assertEqual(meta["repository"], "TypedUnits")
        self.assertEqual(meta["package"], "typedunits")
        self.assertEqual(meta["module"], "tunits")

    def test_bond_length_converts_through_tunits(self) -> None:
        import tunits

        r = bohr_angstrom_molecule(0.7414)
        self.assertAlmostEqual(r["bondLength"]["angstrom"], 0.7414)
        self.assertAlmostEqual(r["bondLength"]["nanometer"], 0.07414)
        self.assertAlmostEqual(r["bondLength"]["picometer"], 74.14)
        a0 = tunits.bohr_radius["Ang"]
        self.assertAlmostEqual(r["bohrRadius"]["angstrom"], a0)
        self.assertAlmostEqual(r["bondLength"]["bohr"] * a0, 0.7414)
        self.assertGreater(r["bondLength"]["bohr"], r["bondLength"]["angstrom"])

    def test_bohr_is_linear_in_bond_length(self) -> None:
        one = bohr_angstrom_molecule(1.0)["bondLength"]["bohr"]
        two = bohr_angstrom_molecule(2.0)["bondLength"]["bohr"]
        self.assertAlmostEqual(two, 2 * one)

    def test_rejects_bad_input(self) -> None:
        with self.assertRaises(ValueError):
            bohr_angstrom_molecule(0)
        with self.assertRaises(ValueError):
            bohr_angstrom_molecule(-1.0)

    def test_left_out_functions_are_gone(self) -> None:
        import typedunits_qpu

        self.assertFalse(hasattr(typedunits_qpu, "willow_specs"))
        self.assertFalse(hasattr(typedunits_qpu, "quantum_echoes_benchmark"))

    def test_no_network_client_remains(self) -> None:
        import importlib.util

        self.assertIsNone(importlib.util.find_spec("typedunits_qpu.mcp_client"))


if __name__ == "__main__":
    unittest.main()
