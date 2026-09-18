# Nokia - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nicht getestet | 3HE10550AA (nicht getestet) |
| [Q28DSLOLQE080CGP](../modules/Q28DSLOLQE080CGP.md) | ➖ nicht getestet | 1AB474800044 (nicht getestet) |
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ✅ kompatibel | 3HE10551AA (kompatibel) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatibel | 1AB474800004 (kompatibel) |
| [Q28SSLABWE040CGP](../modules/Q28SSLABWE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBBWE040CGP](../modules/Q28SSLBBWE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOBSE010CGP](../modules/Q28SSLOBSE010CGP.md) | ✅ kompatibel | - (kompatibel) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ⚠️ bedingt kompatibel | - (bedingt kompatibel) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | 3HE10550AA (kompatibel), 3AL82074AA (kompatibel), 3FE73400AA (kompatibel) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nicht getestet | 3FE73402AA (nicht getestet), 3HE11239AA (nicht getestet) |
| [Q28SSLOLQE080CGP](../modules/Q28SSLOLQE080CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [QDDSSLOLOE040CGP](../modules/QDDSSLOLOE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |

## Testprotokolle

| Test | Modul | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2022-09-00-0010](../../../data/tests/2022/09/T-2022-09-00-0010.json) | Q28SSLOCQD002CGP | n/r | nokia | ⚠️ teilweise | n/r | 2022-09 | field-report (reviewed) |
| [T-2025-00-00-0005](../../../data/tests/2025/T-2025-00-00-0005.json) | Q28SSLOLQE010CGP | n/r | nokia | ✅ bestanden | n/r | 2025 | field-report (reviewed) |

## Modelle (8)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| 7210 SAS-Sx 10/100GE | 3HE11597AARB01 | 4 | - | [device-types/Nokia/7210-SAS-Sx-10-100GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7210-SAS-Sx-10-100GE.yaml) |
| 7220 IXR-D2 25/100GE | 3HE15622AA | 8 | - | [device-types/Nokia/7220-IXR-D2-25-100GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-D2-25-100GE.yaml) |
| 7220 IXR-D2L 25/100GE | 3HE17645AA | 8 | - | [device-types/Nokia/7220-IXR-D2L-25-100GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-D2L-25-100GE.yaml) |
| 7220 IXR-D3 32*100GE | 3HE15623AA | 32 | - | [device-types/Nokia/7220-IXR-D3-32-100GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-D3-32-100GE.yaml) |
| 7220 IXR-D3L 32*100GE | 3HE17646AA | 32 | - | [device-types/Nokia/7220-IXR-D3L-32-100GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-D3L-32-100GE.yaml) |
| 7220 IXR-D4 28*100GE | 3HE19309AA | 28 | - | [device-types/Nokia/7220-IXR-D4-28-100GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-D4-28-100GE.yaml) |
| 7220 IXR-H2 128QSFP28 | 3HE16421AA | 128 | - | [device-types/Nokia/7220-IXR-H2-128QSFP28.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-H2-128QSFP28.yaml) |
| 7250 IXR-s | 3HE13343AA | 6 | - | [device-types/Nokia/7250-IXR-s.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7250-IXR-s.yaml) |
