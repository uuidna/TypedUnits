# TypedUnits · QPU Adapter

A fast units and dimensions library with support for static dimensionality checking and protobuffer serialization.

- **Upstream model**: <https://github.com/quantumlib/TypedUnits>
- **Primary language**: Python
- **Computed by**: the upstream `typedunits` package (`tunits`), locally (`bohr_angstrom_molecule`); no network call

## Test

```bash
npm run test:native   # PYTHONPATH=src ${PYTHON:-python3} -m unittest discover -s tests -v (Python ≥ 3.10 with typedunits installed)
npm test              # node --test tests/adapter.test.ts
```
