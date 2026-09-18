# Ciena - Host-Modelle mit passenden Ports (QSFP-DD)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `400gbase-x-qsfpdd`, imported 2026-09-09. Models whose device-type definition lists at least one 400GBASE-X QSFP-DD interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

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

## Modelle (8)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| 5131 | 170-5131-900 | 2 | - | [device-types/Ciena/5131.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/5131.yaml) |
| 5166 AC QSFPDD | 170-5166-901 | 2 | - | [device-types/Ciena/5166-ac-qsfpdd.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/5166-ac-qsfpdd.yaml) |
| 5166 DC QSFPDD | 170-5166-900 | 2 | - | [device-types/Ciena/5166-dc-qsfpdd.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/5166-dc-qsfpdd.yaml) |
| 8112 AC | 170-8112-901 | 4 | - | [device-types/Ciena/8112-ac.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8112-ac.yaml) |
| 8112 DC | 170-8112-900 | 4 | - | [device-types/Ciena/8112-dc.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8112-dc.yaml) |
| 8140 | 170-8140-900 | 8 | - | [device-types/Ciena/8140.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8140.yaml) |
| 8190 | 170-8190-900 | 36 | - | [device-types/Ciena/8190.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8190.yaml) |
| 8192 | 170-8192-900 | 36 | - | [device-types/Ciena/8192.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Ciena/8192.yaml) |
