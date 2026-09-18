# MikroTik - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatibel | Q28+IRDLC2D (kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | Q28+31DLC10D (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ➖ nicht getestet | Q28+31DLC10D (nicht getestet) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nicht getestet | Q28+31DLC40D (nicht getestet) |

## Testprotokolle

No test record on this vendor's equipment yet.

## Modelle (6)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| CCR2216-1G-12XS-2XQ | CCR2216-1G-12XS-2XQ | 2 | - | [device-types/MikroTik/CCR2216-1G-12XS-2XQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/MikroTik/CCR2216-1G-12XS-2XQ.yaml) |
| CRS504-4XQ-IN | CRS504-4XQ-IN | 4 | - | [device-types/MikroTik/CRS504-4XQ-IN.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/MikroTik/CRS504-4XQ-IN.yaml) |
| CRS510-8XS-2XQ-IN | CRS510-8XS-2XQ-IN | 2 | - | [device-types/MikroTik/CRS510-8XS-2XQ-IN.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/MikroTik/CRS510-8XS-2XQ-IN.yaml) |
| CRS518-16XS-2XQ | CRS518-16XS-2XQ | 2 | - | [device-types/MikroTik/CRS518-16XS-2XQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/MikroTik/CRS518-16XS-2XQ.yaml) |
| CRS520-4XS-16XQ | CRS520-4XS-16XQ | 16 | - | [device-types/MikroTik/CRS520-4XS-16XQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/MikroTik/CRS520-4XS-16XQ.yaml) |
| RDS2216-2XG-4S+4XS-2XQ | RDS2216-2XG-4S+4XS-2XQ | 2 | - | [device-types/MikroTik/RDS2216-2XG-4S-Plus-4XS-2XQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/MikroTik/RDS2216-2XG-4S-Plus-4XS-2XQ.yaml) |
