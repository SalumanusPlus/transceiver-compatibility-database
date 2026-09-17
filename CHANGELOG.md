# Changelog

All notable changes to the dataset. Format follows Keep a Changelog; versions
follow SemVer (major = schema break, minor = new records, patch = corrections).

## [0.3.0] - 2026-09-17

### Added
- Module `Q28SSLOCQD002CGP` (GBC Photonics QSFP28 100G-CWDM4, 2 km, DML/DFB + PIN) from datasheet v.200903.02. Second module in the dataset and the first that is not an IEEE 802.3 PMD: CWDM4 is an MSA, so `ieee` is null and the reason is recorded in the module file.
- `data/compatibility/Q28SSLOCQD002CGP.json`: 13 host-vendor codings plus the native GBC coding. Source is the vendor published compatibility list, not a coding register snapshot, so every host row is `untested` — the list shows that coding exists, nothing about confirmation.
- `data/oem-modules/100gbase-cwdm4-qsfp28.json`: 12 OEM part numbers of the 100G CWDM4 QSFP28 class. Edgecore is omitted: it appears in the register with no part number of its own.

### Fixed
- Aruba part number recorded as `R0Z30A`; the source list prints `ROZ30A` with a letter O.
- `tools/build_docs.py` no longer fails on a `derived` entry that is not an object, and stops printing `None` for a missing `product_url` or `ieee`.

### Not changed
- No new test records, no measured batches. Both modules in the dataset remain datasheet-only.

### Known conflict in the source
- The datasheet gives the receiver damage threshold as 5.5 dBm in Absolute Maximum Ratings and 3.5 dBm in Optical Characteristics, for the same symbol. Both are recorded; the conservative figure applies until the manufacturer clarifies.
- VECP, J2 and J4 are printed in the Minimum column where a limit would be expected. Transcribed as printed.

## [0.2.0] - 2026-09-17

### Added
- `data/oem-modules/100gbase-lr4-qsfp28.json`: 46 OEM part numbers of the 100GBASE-LR4 QSFP28 class from 20 vendors (32 equivalent, 14 variants), each cross-referenced to the coding register; 19 equivalents have no coding yet (Allied Telesis, Brocade, Zyxel, H3C WDM1300, Juniper QSFP-100GBASE-LR4 / LR4-C, Cisco QSFP-100G-LR4 without -S).
- `data/hosts/`: 17 vendor files, 450 host models with 100GBASE-X QSFP28 ports from the netbox devicetype-library (imports 2026-04-17 to 2026-09-09), with YAML path and hash per model; one manual entry (Cisco Catalyst 9500 family) marked as such.
- Schemas `hosts.schema.json`, `oem-modules.schema.json`; validator cross-checks OEM coding status against the register and host vendors against register vendors.
- Generated pages `docs/hosts/<vendor>.md`; module page gained "OEM part numbers" and "Host models with matching ports" sections; matrix page gained a host coverage table.

### Not changed
- No new test records. Host model lists are reference data, not test results.

## [0.1.0] - 2026-09-17

### Added
- Schema for modules, platforms, coding compatibility registers and test records.
- Module `Q28SSLOLQE010CGP` (GBC Photonics QSFP28 100GBASE-LR4, EML+PIN) from datasheet v.221114.01H.
- Coding register for `Q28SSLOLQE010CGP`: 30 host-vendor codings (24 compatible, 1 conditional, 3 untested, 2 incompatible), snapshot 2026-07-03.
- Field reports backfilled from the vendor register: Arista (pass), Ciena 5120 with XCVR-Q10V31 (pass) and XCVR-Q10V01 (fail), Infinera MXP200GOTN (pass), Nokia 7360 ISAM FANT (pass).
- Platforms: `arista-unspecified`, `ciena-5120`, `infinera-mxp200gotn`, `nokia-7360-isam-fant`.
- Tooling: `tools/validate.py`, `tools/build_docs.py`, CI workflow, issue form.
- Languages: `en` canonical, `de` and `pl` labels.

### Known gaps
- No `lab-test` records yet; backfilled records have no module serial, firmware or operator.
- No measured batches yet; module values are datasheet limits.
