# Changelog

All notable changes to the dataset. Format follows Keep a Changelog; versions
follow SemVer (major = schema break, minor = new records, patch = corrections).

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
