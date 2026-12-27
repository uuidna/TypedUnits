# TypedUnits · QPU Adapter

A fast units and dimensions library with support for static dimensionality checking and protobuffer serialization.

- **Upstream model**: <https://github.com/quantumlib/TypedUnits>
- **Primary language**: Python
- **QPU endpoint**: <https://qpu.uuidna.com/api/mcp>
- **QPU tools**: `chemistry-simulation`, `processor`, `echo_benchmark`
- **QPU register address**: `be9cb171-f97f-82ee-9ce5-316d3ef5388a`

## Test

```bash
npm run test:native   # PYTHONPATH=src python3 -m unittest discover -s tests -v
npm test              # node --test tests/adapter.test.ts
```

## Licence

CC-BY-NC-ND-4.0, the licence of the qpu service ([LICENSE](LICENSE)).

## Donate or partner

Donations, and partnerships that apply for grants together with us, go through psg.bg: [psg.bg/grants](https://psg.bg/grants) holds the partnership application. The author can also be supported directly through the links in [.github/FUNDING.yml](.github/FUNDING.yml).
