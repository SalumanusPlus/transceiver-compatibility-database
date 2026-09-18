# Juniper - Modele hostów z pasującymi portami (QSFP-DD)

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Źródło: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `400gbase-x-qsfpdd`, imported 2026-09-09. Models whose device-type definition lists at least one 400GBASE-X QSFP-DD interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodowanie

| Moduł | Status | Numer części OEM |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nietestowany | 740-061409 (JNP-QSFP-100G-LR4) (nietestowany), 740-073859 (QSFP-100G-LR4-D) (nietestowany), - (nietestowany) |
| [Q28DSLOLQE025CGP](../modules/Q28DSLOLQE025CGP.md) | ➖ nietestowany | 740-061409 (JNP-QSFP-100G-LR4) (nietestowany) |
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ⚠️ warunkowo | - (warunkowo) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatybilny | JNP-QSFP-100G-SR4 (kompatybilny), QSFP-100GBASE-SR4 (kompatybilny) |
| [Q28SSL071E025CGP](../modules/Q28SSL071E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL075E025CGP](../modules/Q28SSL075E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL081E025CGP](../modules/Q28SSL081E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL085E025CGP](../modules/Q28SSL085E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL091E025CGP](../modules/Q28SSL091E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL095E025CGP](../modules/Q28SSL095E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL101E025CGP](../modules/Q28SSL101E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL105E025CGP](../modules/Q28SSL105E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLABWE040CGP](../modules/Q28SSLABWE040CGP.md) | ➖ nietestowany | 740-173676 (QSFP-100G-ERBD-U) (nietestowany) |
| [Q28SSLBBWE040CGP](../modules/Q28SSLBBWE040CGP.md) | ➖ nietestowany | 740-173677 (QSFP-100G-ERBD-D) (nietestowany) |
| [Q28SSLOBSE0-5CGP](../modules/Q28SSLOBSE0-5CGP.md) | ➖ nietestowany | 740-088322 (QSFP-100G-DR) (nietestowany) |
| [Q28SSLOBSE002CGP](../modules/Q28SSLOBSE002CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOBSE010CGP](../modules/Q28SSLOBSE010CGP.md) | ✅ kompatybilny | - (kompatybilny) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatybilny | JNP-QSFP-100G-CWDM (740-061408) (kompatybilny) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nietestowany | 740-073859 (QSFP-100G-LR4-D) (nietestowany) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatybilny | QSFP-100G-LR4-D (740-073859) (kompatybilny) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nietestowany | 740-071175 (QSFP-100G-ER4L) (nietestowany), - (nietestowany) |
| [Q28SSLOLQE080CGP](../modules/Q28SSLOLQE080CGP.md) | ➖ nietestowany | 740-071175 (QSFP-100G-ER4L) (nietestowany) |
| [QDDSMM85QV010CGP](../modules/QDDSMM85QV010CGP.md) | ➖ nietestowany | 740-114928 (QSFP-DD-SR8) (nietestowany) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ nietestowany | 740-085349 (QDD-400G-FR4) (nietestowany) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nietestowany | 740-096176 (QDD-400G-LR4-10) (nietestowany) |
| [QDDSSLOLOE010CGP](../modules/QDDSSLOLOE010CGP.md) | ➖ nietestowany | 740-082823 (QDD-400G-LR) (nietestowany) |
| [QDDSSLOLOE040CGP](../modules/QDDSSLOLOE040CGP.md) | ➖ nietestowany | - (nietestowany) |
| [QDDSSMOBQE0-5CGP](../modules/QDDSSMOBQE0-5CGP.md) | ✅ kompatybilny | 740-085351 (QDD-400G-DR4) (kompatybilny) |

## Rekordy testów

No test record on this vendor's equipment yet.

## Modele (32)

| Model | Numer części | Porty | Karta katalogowa | Źródło |
|---|---|---|---|---|
| ACX7100-32C-AC-AO | ACX7100-32C-AC-AO | 4 | - | [device-types/Juniper/ACX7100-32C-AC-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-32C-AC-AO.yaml) |
| ACX7100-32C-DC-AO | ACX7100-32C-DC-AO | 4 | - | [device-types/Juniper/ACX7100-32C-DC-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-32C-DC-AO.yaml) |
| ACX7100-48L-AC-AI | ACX7100-48L-AC-AI | 6 | - | [device-types/Juniper/ACX7100-48L-AC-AI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-48L-AC-AI.yaml) |
| ACX7100-48L-AC-AO | ACX7100-48L-AC-AO | 6 | - | [device-types/Juniper/ACX7100-48L-AC-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-48L-AC-AO.yaml) |
| ACX7100-48L-DC-AI | ACX7100-48L-DC-AI | 6 | - | [device-types/Juniper/ACX7100-48L-DC-AI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-48L-DC-AI.yaml) |
| ACX7100-48L-DC-AO | ACX7100-48L-DC-AO | 6 | - | [device-types/Juniper/ACX7100-48L-DC-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-48L-DC-AO.yaml) |
| MX301 | MX301 | 4 | - | [device-types/Juniper/MX301.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/MX301.yaml) |
| PTX10001-MR | - | 24 | [Karta katalogowa](https://www.juniper.net/us/en/products/routers/ptx-series/ptx10000-line-of-packet-transport-routers-datasheet.html) | [device-types/Juniper/PTX10001-MR.yml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/PTX10001-MR.yml) |
| QFX5130-32CD-AFI | QFX5130-32CD-AFI | 32 | - | [device-types/Juniper/QFX5130-32CD-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-32CD-AFI.yaml) |
| QFX5130-32CD-AFO | QFX5130-32CD-AFO | 32 | - | [device-types/Juniper/QFX5130-32CD-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-32CD-AFO.yaml) |
| QFX5130-32CD-D-AFI | QFX5130-32CD-D-AFI | 32 | - | [device-types/Juniper/QFX5130-32CD-D-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-32CD-D-AFI.yaml) |
| QFX5130-32CD-D-AFO | QFX5130-32CD-D-AFO | 32 | - | [device-types/Juniper/QFX5130-32CD-D-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-32CD-D-AFO.yaml) |
| QFX5130-48C-AFI | QFX5130-48C-AFI | 8 | - | [device-types/Juniper/QFX5130-48C-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48C-AFI.yaml) |
| QFX5130-48C-AFO | QFX5130-48C-AFO | 8 | - | [device-types/Juniper/QFX5130-48C-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48C-AFO.yaml) |
| QFX5130-48C-D-AFI | QFX5130-48C-D-AFI | 8 | - | [device-types/Juniper/QFX5130-48C-D-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48C-D-AFI.yaml) |
| QFX5130-48C-D-AFO | QFX5130-48C-D-AFO | 8 | - | [device-types/Juniper/QFX5130-48C-D-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48C-D-AFO.yaml) |
| QFX5130-48CM-AFI | QFX5130-48CM-AFI | 8 | - | [device-types/Juniper/QFX5130-48CM-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48CM-AFI.yaml) |
| QFX5130-48CM-AFO | QFX5130-48CM-AFO | 8 | - | [device-types/Juniper/QFX5130-48CM-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48CM-AFO.yaml) |
| QFX5130-48CM-D-AFI | QFX5130-48CM-D-AFI | 8 | - | [device-types/Juniper/QFX5130-48CM-D-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48CM-D-AFI.yaml) |
| QFX5130-48CM-D-AFO | QFX5130-48CM-D-AFO | 8 | - | [device-types/Juniper/QFX5130-48CM-D-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130-48CM-D-AFO.yaml) |
| QFX5130E-32CD-AFI | QFX5130E-32CD-AFI | 32 | - | [device-types/Juniper/QFX5130E-32CD-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130E-32CD-AFI.yaml) |
| QFX5130E-32CD-AFO | QFX5130E-32CD-AFO | 32 | - | [device-types/Juniper/QFX5130E-32CD-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130E-32CD-AFO.yaml) |
| QFX5130E-32CD-D-AI | QFX5130E-32CD-D-AI | 32 | - | [device-types/Juniper/QFX5130E-32CD-D-AI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130E-32CD-D-AI.yaml) |
| QFX5130E-32CD-D-AO | QFX5130E-32CD-D-AO | 32 | - | [device-types/Juniper/QFX5130E-32CD-D-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5130E-32CD-D-AO.yaml) |
| QFX5220-32CD-AFI | QFX5220-32CD-AFI | 32 | - | [device-types/Juniper/QFX5220-32CD-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5220-32CD-AFI.yaml) |
| QFX5220-32CD-AFO | QFX5220-32CD-AFO | 32 | - | [device-types/Juniper/QFX5220-32CD-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5220-32CD-AFO.yaml) |
| QFX5220-32CD-D-AFI | QFX5220-32CD-D-AFI | 32 | - | [device-types/Juniper/QFX5220-32CD-D-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5220-32CD-D-AFI.yaml) |
| QFX5220-32CD-D-AFO | QFX5220-32CD-D-AFO | 32 | - | [device-types/Juniper/QFX5220-32CD-D-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5220-32CD-D-AFO.yaml) |
| QFX5230-64CD-AFI | QFX5230-64CD-AFI | 64 | - | [device-types/Juniper/QFX5230-64CD-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5230-64CD-AFI.yaml) |
| QFX5230-64CD-AFO | QFX5230-64CD-AFO | 64 | - | [device-types/Juniper/QFX5230-64CD-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5230-64CD-AFO.yaml) |
| QFX5230-64CD-D-AFI | QFX5230-64CD-D-AFI | 64 | - | [device-types/Juniper/QFX5230-64CD-D-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5230-64CD-D-AFI.yaml) |
| QFX5230-64CD-D-AFO | QFX5230-64CD-D-AFO | 64 | - | [device-types/Juniper/QFX5230-64CD-D-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5230-64CD-D-AFO.yaml) |
