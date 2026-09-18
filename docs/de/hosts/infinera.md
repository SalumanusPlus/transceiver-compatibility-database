# Infinera - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatibel | TOM-100G-Q-SR4 (kompatibel) |
| [Q28SSL081E025CGP](../modules/Q28SSL081E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL085E025CGP](../modules/Q28SSL085E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL095E025CGP](../modules/Q28SSL095E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOCQD002CGE](../modules/Q28SSLOCQD002CGE.md) | ➖ nicht getestet | TOM-100G-Q-CWDM4 (nicht getestet) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatibel | TOM-100G-Q-CWDM4 (kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | TOM-100G-Q-LR4 (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | TOM-100G-Q-LR4 (kompatibel) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ nicht getestet | ZXS-QDF4ZZZZ-00 (nicht getestet) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nicht getestet | ZXS-QDL4ZZZZ-00 (nicht getestet) |
| [QDDSSMOBQE0-5CGP](../modules/QDDSSMOBQE0-5CGP.md) | ⚠️ bedingt kompatibel | ZXS-QDD4ZZZZ-00 (bedingt kompatibel) |

## Testprotokolle

| Test | Modul | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2024-04-00-0004](../../../data/tests/2024/04/T-2024-04-00-0004.json) | Q28SSLOLQE010CGP | n/r | infinera | ✅ bestanden | n/r | 2024-04 | field-report (reviewed) |
| [T-2024-08-00-0009](../../../data/tests/2024/08/T-2024-08-00-0009.json) | Q28SSLOCQD002CGP | n/r | infinera | ✅ bestanden | n/r | 2024-08 | field-report (reviewed) |

## Modelle (1)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| Cloud Xpress 2 | - | 12 | - | [device-types/Infinera/Cloud-Xpress-2.yml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Infinera/Cloud-Xpress-2.yml) |
