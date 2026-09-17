# Changelog

All notable changes to the dataset. Format follows Keep a Changelog; versions
follow SemVer (major = schema break, minor = new records, patch = corrections).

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
