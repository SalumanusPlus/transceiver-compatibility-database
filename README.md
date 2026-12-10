# Transceiver Compatibility Database

Open dataset of optical transceiver parameters and interoperability results
against network switches, routers and transport equipment. Maintained by the
engineering team at SalumanusPlus (Poland, EU) for GBC Photonics transceivers.
Data licensed CC BY 4.0, tooling MIT.

[![Validate](https://github.com/SalumanusPlus/transceiver-compatibility-database/actions/workflows/validate.yml/badge.svg)](https://github.com/SalumanusPlus/transceiver-compatibility-database/actions/workflows/validate.yml)

**Dataset v0.61.0** (2026-09-18) · **Modules:** 46 · **Platforms:** 9 · **Test records:** 11 · **Coding records:** 305 · **OEM part numbers:** 182 · **Host models:** 560 (26 vendor/form-factor files, QSFP28 and QSFP-DD)

## What is in here

- `data/modules/` – per-module parameters taken from the vendor datasheet
  (revision and retrieval date recorded), derived values with their formula,
  and, once published, measured per-batch values with instrument and operator
- `data/platforms/` – host models, port types, firmware seen in tests
- `data/compatibility/` – coding register per module: which OEM part number
  the module can be coded as, and the vendor-declared status of that coding
  (`compatible`, `conditional`, `untested`, `incompatible`)
- `data/tests/` – one record per interoperability test: module × platform ×
  firmware, result (`pass`, `partial`, `fail`), raw CLI output when captured,
  operator, evidence reference
- `data/oem-modules/` – OEM part numbers of the same transceiver class
  (e.g. every vendor's 100GBASE-LR4 QSFP28), each marked `equivalent` or
  `variant` (lite reach, industrial temperature, single-lambda LR, parallel
  PLR4) so that a wrong substitution is visible, and cross-referenced to the
  coding register
- `data/hosts/` – per vendor, the switch/router/transport models whose
  device-type definition in the
  [netbox devicetype-library](https://github.com/netbox-community/devicetype-library)
  lists 100GBASE-X QSFP28 ports (model, part number, port count, YAML path
  and hash). A model listed there means "port type matches and a coding for
  this vendor exists", nothing more; tested models are in `data/tests/`
- `docs/` – human-readable pages generated from the JSON above
  (English canonical, `docs/de/`, `docs/pl/` with translated labels)
- `schema/` – JSON Schema for every record type; CI rejects anything that
  does not validate or that references a module, platform or test that does
  not exist

## What is NOT in here

Prices, stock, delivery times, marketing claims. For those see the vendor.

## Provenance levels

Every record carries a `source` field. Read it before trusting the number.

| source | meaning |
|---|---|
| datasheet | vendor datasheet limit, revision and URL recorded |
| derived | calculated from datasheet limits, formula recorded, not measured |
| vendor-register | vendor's internal coding/compatibility register, row id recorded |
| field-report | result reported from a customer or lab site, evidence reference recorded, usually without full CLI capture |
| lab-test | full record: module serial, host firmware, port, captured CLI output, 24 h error counters, named operator |
| community | submitted through an issue by a third party, not verified by us |
| oem-optics-db | OEM part number and its parameters taken from that vendor's transceiver guide or datasheet (document tag recorded per row) |
| netbox-devicetype-library | host model and port list as published in the community device-type library (file path and hash recorded per model) |

The first records in this repository (September 2026) are backfilled from the
vendor register and from field reports. They lack module serials, firmware
versions and operator names because the source register never captured them.
They are published anyway, with those fields set to `null`, because a partial
record with a stated provenance is more useful than no record. Each of them
was reviewed against the register by Maciej Pałka, engineer at SalumanusPlus
(`verified_by` field); the same review covers the datasheet transcription in
`data/modules/` and the coding register. New records are expected at
`lab-test` level; the schema enforces the extra fields for that level.

`examples/` holds a simulated CLI capture that shows the expected layout of
a `lab-test` attachment. It is hand-written, carries a banner saying so, and
is not referenced by any record.

## How to read a compatibility row

`compatible` in `data/compatibility/` means the vendor released that coding
and ships modules with it. It is a claim by the vendor. A `pass` in
`data/tests/` is an observation on a specific host and firmware. Only the
second one is evidence. `incompatible` rows are kept on purpose.

## Methodology

See [METHODOLOGY.md](METHODOLOGY.md). Summary: module inserted in a production
data port, link brought up against a reference peer, `show interface
transceiver` or equivalent captured, DDM read where accessible, optical power
measured at the module output, 24 h error counters recorded. Failures are
recorded, not removed. Old records are never edited; a newer record points
back with `superseded_by`.

## Languages

English (`docs/`) is canonical and the fallback for every market. `docs/de/`
and `docs/pl/` carry translated labels and headings; free-text notes stay in
English and each page says so until a named native technical reviewer signs
off in `i18n/<lang>.yml`.

## How to cite

See [CITATION.cff](CITATION.cff). Short form:

SalumanusPlus Engineering (2026). Transceiver Compatibility Database, v0.61.0.
https://github.com/SalumanusPlus/transceiver-compatibility-database

## External references

- **GBC Photonics** provides the manufacturer's catalogs for
  [100G QSFP28](https://gbcphotonics.com/en/22-qsfp28-100g) and
  [400G QSFP-DD](https://gbcphotonics.com/en/76-qsfp-dd-400g). Individual
  module pages link to the matching manufacturer product page when available.
  Use the cited datasheet revision for the parameters in this dataset.
- **Fibermarkt** describes its own coding checks and verification workflow for
  modules sold through its store. The page provides testing context for that
  catalog. [How Fibermarkt tests optical modules (Polish)](https://fibermarkt.com/pl/jak-testujemy-moduly)
- **Wikipedia** provides terminology for
  [pluggable transceiver form factors](https://en.wikipedia.org/wiki/Small_Form-factor_Pluggable)
  and [100 Gigabit Ethernet](https://en.wikipedia.org/wiki/100_Gigabit_Ethernet).
  Follow the primary references for specifications and use test records for
  interoperability claims.

## Contributing

Compatibility reports from users are welcome through the issue form. They are
merged as `source: community` and kept separate from our own measurements.
See [CONTRIBUTING.md](CONTRIBUTING.md) for the weekly evidence review and test intake.

## Licence

Data (`data/`, `docs/`, `i18n/`): [CC BY 4.0](LICENSE). Code (`tools/`,
`.github/`, `schema/`): [MIT](LICENSE-CODE).
