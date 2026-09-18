# Ciena - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28SSL071E025CGP](../modules/Q28SSL071E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL075E025CGP](../modules/Q28SSL075E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL081E025CGP](../modules/Q28SSL081E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL083E025CGP](../modules/Q28SSL083E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL085E025CGP](../modules/Q28SSL085E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL091E025CGP](../modules/Q28SSL091E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL093E025CGP](../modules/Q28SSL093E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL095E025CGP](../modules/Q28SSL095E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL101E025CGP](../modules/Q28SSL101E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL105E025CGP](../modules/Q28SSL105E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOBSE010CGP](../modules/Q28SSLOBSE010CGP.md) | ✅ kompatibel | 160-9433-900 (kompatibel) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatibel | 160-9403-900 (kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | XCVR-Q10V31 (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | XCVR-Q10V31 (kompatibel), XCVR-Q10V01 (inkompatibel) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOLQE080CGP](../modules/Q28SSLOLQE080CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ nicht getestet | 160-9600-900 (nicht getestet) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nicht getestet | - (nicht getestet) |

## Testprotokolle

| Test | Modul | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2024-11-00-0002](../../../data/tests/2024/11/T-2024-11-00-0002.json) | Q28SSLOLQE010CGP | n/r | ciena | ✅ bestanden | n/r | 2024-11 | field-report (reviewed) |
| [T-2024-11-00-0003](../../../data/tests/2024/11/T-2024-11-00-0003.json) | Q28SSLOLQE010CGP | n/r | ciena | ❌ fehlgeschlagen | n/r | 2024-11 | field-report (reviewed) |

## Modelle (7)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| 5130 AC | 170-5130-901 | 2 | - | [device-types/Ciena/5130-ac.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/5130-ac.yaml) |
| 5130 DC | 170-5130-900 | 2 | - | [device-types/Ciena/5130-dc.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/5130-dc.yaml) |
| 5162 | 170-5162-900 | 2 | - | [device-types/Ciena/5162.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/5162.yaml) |
| 5170 | 170-5170-900 | 4 | - | [device-types/Ciena/5170.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/5170.yaml) |
| 8110 | 170-8110-900 | 22 | - | [device-types/Ciena/8110.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8110.yaml) |
| 8114 | 170-8114-900 | 6 | - | [device-types/Ciena/8114.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8114.yaml) |
| 8180 | 192-8180-900 | 32 | - | [device-types/Ciena/8180.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8180.yaml) |
