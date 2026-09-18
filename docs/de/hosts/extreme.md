# Extreme Networks - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nicht getestet | 10403 (nicht getestet) |
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ⚠️ bedingt kompatibel | - (bedingt kompatibel) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatibel | 100G-QSFP28-SR4-I (kompatibel) |
| [Q28SSLABWE020CGP](../modules/Q28SSLABWE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBBWE020CGP](../modules/Q28SSLBBWE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOBSE010CGP](../modules/Q28SSLOBSE010CGP.md) | ⚠️ bedingt kompatibel | - (bedingt kompatibel) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatibel | 100G-QSFP28-CWDM4-2KM (kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | 10403 (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | 10403 (kompatibel) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |

## Testprotokolle

| Test | Modul | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2023-02-00-0006](../../../data/tests/2023/02/T-2023-02-00-0006.json) | Q28SSLOCQD002CGP | EXOS 32.6.x / 32.7.x | extreme | ⚠️ teilweise | n/r | 2023-02 | field-report (reviewed) |

## Modelle (34)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| 4120-24MW-4Y | 4120-24MW-4Y | 2 | - | [device-types/Extreme Networks/4120-24MW-4Y.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/4120-24MW-4Y.yaml) |
| 4120-48MW-4Y | 4120-48MW-4Y | 2 | - | [device-types/Extreme Networks/4120-48MW-4Y.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/4120-48MW-4Y.yaml) |
| 5120-44X-4Y-2C | 5120-44X-4Y-2C | 2 | [Datenblatt](https://extr-p-001.sitecorecontenthub.cloud/api/public/content/04cd95f661514931bddab64b59817f7e?v=543eaf2b) | [device-types/Extreme Networks/5120-44X-4Y-2C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5120-44X-4Y-2C.yaml) |
| 5520-12MW-36W | 5520-12MW-36W | 2 | - | [device-types/Extreme Networks/5520-12MW-36W.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5520-12MW-36W.yaml) |
| 5520-24T | 5520-24T | 2 | - | [device-types/Extreme Networks/5520-24T.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5520-24T.yaml) |
| 5520-24W | 5520-24W | 2 | - | [device-types/Extreme Networks/5520-24W.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5520-24W.yaml) |
| 5520-24X | 5520-24S | 2 | - | [device-types/Extreme Networks/5520-24X.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5520-24X.yaml) |
| 5520-48SE | 5520-48SE | 2 | - | [device-types/Extreme Networks/5520-48SE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5520-48SE.yaml) |
| 5520-48T | 5520-48T | 2 | - | [device-types/Extreme Networks/5520-48T.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5520-48T.yaml) |
| 5520-48W | 5520-48W | 2 | - | [device-types/Extreme Networks/5520-48W.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5520-48W.yaml) |
| 5720-24MW | 5720-24MW | 2 | - | [device-types/Extreme Networks/5720-24MW.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5720-24MW.yaml) |
| 5720-24MXW | 5720-24MXW | 2 | - | [device-types/Extreme Networks/5720-24MXW.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5720-24MXW.yaml) |
| 5720-48MW | 5720-48MW | 2 | - | [device-types/Extreme Networks/5720-48MW.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5720-48MW.yaml) |
| 5720-48MXW | 5720-48MXW | 2 | - | [device-types/Extreme Networks/5720-48MXW.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/5720-48MXW.yaml) |
| 7520-48XT-6C | 7520-48XT-6C | 6 | - | [device-types/Extreme Networks/7520-48XT-6C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/7520-48XT-6C.yaml) |
| 7520-48Y-8C | 7520-48Y-8C | 8 | - | [device-types/Extreme Networks/7520-48Y-8C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/7520-48Y-8C.yaml) |
| 7520-48Y-8C-FabricEngine | 7520-48Y-8C-FabricEngine | 6 | - | [device-types/Extreme Networks/7520-48Y-8C-FabricEngine.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/7520-48Y-8C-FabricEngine.yaml) |
| 7520-48YE-8CE | 7520-48YE-8CE | 8 | - | [device-types/Extreme Networks/7520-48YE-8CE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/7520-48YE-8CE.yaml) |
| 7720-32C-FabricEngine | 7720-32C-FabricEngine | 32 | - | [device-types/Extreme Networks/7720-32C-FabricEngine.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/7720-32C-FabricEngine.yaml) |
| BR-SLX-9140-48V | BR-SLX-9140-48V | 6 | - | [device-types/Extreme Networks/BR-SLX-9140-48V.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9140-48V.yaml) |
| BR-SLX-9150-48XT | BR-SLX-9150-48XT | 6 | - | [device-types/Extreme Networks/BR-SLX-9150-48XT.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9150-48XT.yaml) |
| BR-SLX-9150-48Y | BR-SLX-9150-48Y | 8 | - | [device-types/Extreme Networks/BR-SLX-9150-48Y.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9150-48Y.yaml) |
| BR-SLX-9240-32C | BR-SLX-9240-32C | 32 | - | [device-types/Extreme Networks/BR-SLX-9240-32C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9240-32C.yaml) |
| BR-SLX-9250-32C | BR-SLX-9250-32C | 32 | - | [device-types/Extreme Networks/BR-SLX-9250-32C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9250-32C.yaml) |
| BR-SLX-9540-48S | BR-SLX-9540-48S | 6 | - | [device-types/Extreme Networks/BR-SLX-9540-48S.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9540-48S.yaml) |
| BR-SLX-9640-24S-12C | BR-SLX-9640-24S-12C | 12 | - | [device-types/Extreme Networks/BR-SLX-9640-24S-12C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9640-24S-12C.yaml) |
| BR-SLX-9740-40C | BR-SLX-9740-40C | 40 | - | [device-types/Extreme Networks/BR-SLX-9740-40C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9740-40C.yaml) |
| BR-SLX-9740-80C | BR-SLX-9740-80C | 80 | - | [device-types/Extreme Networks/BR-SLX-9740-80C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/BR-SLX-9740-80C.yaml) |
| VSP-7400-48Y-8C | VSP-7400-48Y-8C | 6 | - | [device-types/Extreme Networks/VSP-7400-48Y-8C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/VSP-7400-48Y-8C.yaml) |
| X590-24t-1q-2c | 16791 | 2 | - | [device-types/Extreme Networks/X590-24t-1q-2c.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/X590-24t-1q-2c.yaml) |
| X590-24x-1q-2c | 16790 | 2 | - | [device-types/Extreme Networks/X590-24x-1q-2c.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/X590-24x-1q-2c.yaml) |
| X690-48t-2q-4c | 17360 | 4 | - | [device-types/Extreme Networks/X690-48t-2q-4c.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/X690-48t-2q-4c.yaml) |
| X690-48x-2q-4c | 17350 | 4 | - | [device-types/Extreme Networks/X690-48x-2q-4c.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/X690-48x-2q-4c.yaml) |
| X695-48Y-8C | X695-48Y-8C | 8 | - | [device-types/Extreme Networks/X695-48Y-8C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Extreme Networks/X695-48Y-8C.yaml) |
