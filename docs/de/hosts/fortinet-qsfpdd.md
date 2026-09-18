# Fortinet - Host-Modelle mit passenden Ports (QSFP-DD)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `400gbase-x-qsfpdd`, imported 2026-09-09. Models whose device-type definition lists at least one 400GBASE-X QSFP-DD interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nicht getestet | FN-TRAN-QSFP28-LR (nicht getestet) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatibel | FN-TRAN-QSFP28-CWDM4 (kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | FN-TRAN-QSFP28-LR (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | FN-TRAN-QSFP28-LR (kompatibel) |

## Testprotokolle

No test record on this vendor's equipment yet.

## Modelle (3)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| FortiGate 3701F | FG-3701F | 4 | - | [device-types/Fortinet/FG-3701F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Fortinet/FG-3701F.yaml) |
| FortiGate Module 7620F | FPM-7620F | 2 | - | [device-types/Fortinet/FPM-7620F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Fortinet/FPM-7620F.yaml) |
| Fortinet Interface Module | FIM-7941F | 2 | - | [device-types/Fortinet/FIM-7941F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Fortinet/FIM-7941F.yaml) |
