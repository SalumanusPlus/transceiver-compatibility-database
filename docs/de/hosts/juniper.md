# Juniper - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nicht getestet | 740-061409 (JNP-QSFP-100G-LR4) (nicht getestet), 740-073859 (QSFP-100G-LR4-D) (nicht getestet), - (nicht getestet) |
| [Q28DSLOLQE025CGP](../modules/Q28DSLOLQE025CGP.md) | ➖ nicht getestet | 740-061409 (JNP-QSFP-100G-LR4) (nicht getestet) |
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ⚠️ bedingt kompatibel | - (bedingt kompatibel) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatibel | JNP-QSFP-100G-SR4 (kompatibel), QSFP-100GBASE-SR4 (kompatibel) |
| [Q28SSL071E025CGP](../modules/Q28SSL071E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL075E025CGP](../modules/Q28SSL075E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL081E025CGP](../modules/Q28SSL081E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL085E025CGP](../modules/Q28SSL085E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL091E025CGP](../modules/Q28SSL091E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL095E025CGP](../modules/Q28SSL095E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL101E025CGP](../modules/Q28SSL101E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSL105E025CGP](../modules/Q28SSL105E025CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLABWE040CGP](../modules/Q28SSLABWE040CGP.md) | ➖ nicht getestet | 740-173676 (QSFP-100G-ERBD-U) (nicht getestet) |
| [Q28SSLBBWE040CGP](../modules/Q28SSLBBWE040CGP.md) | ➖ nicht getestet | 740-173677 (QSFP-100G-ERBD-D) (nicht getestet) |
| [Q28SSLOBSE0-5CGP](../modules/Q28SSLOBSE0-5CGP.md) | ➖ nicht getestet | 740-088322 (QSFP-100G-DR) (nicht getestet) |
| [Q28SSLOBSE002CGP](../modules/Q28SSLOBSE002CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOBSE010CGP](../modules/Q28SSLOBSE010CGP.md) | ✅ kompatibel | - (kompatibel) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatibel | JNP-QSFP-100G-CWDM (740-061408) (kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | 740-073859 (QSFP-100G-LR4-D) (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | QSFP-100G-LR4-D (740-073859) (kompatibel) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nicht getestet | 740-071175 (QSFP-100G-ER4L) (nicht getestet), - (nicht getestet) |
| [Q28SSLOLQE080CGP](../modules/Q28SSLOLQE080CGP.md) | ➖ nicht getestet | 740-071175 (QSFP-100G-ER4L) (nicht getestet) |
| [QDDSMM85QV010CGP](../modules/QDDSMM85QV010CGP.md) | ➖ nicht getestet | 740-114928 (QSFP-DD-SR8) (nicht getestet) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ nicht getestet | 740-085349 (QDD-400G-FR4) (nicht getestet) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nicht getestet | 740-096176 (QDD-400G-LR4-10) (nicht getestet) |
| [QDDSSLOLOE010CGP](../modules/QDDSSLOLOE010CGP.md) | ➖ nicht getestet | 740-082823 (QDD-400G-LR) (nicht getestet) |
| [QDDSSLOLOE040CGP](../modules/QDDSSLOLOE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [QDDSSMOBQE0-5CGP](../modules/QDDSSMOBQE0-5CGP.md) | ✅ kompatibel | 740-085351 (QDD-400G-DR4) (kompatibel) |

## Testprotokolle

No test record on this vendor's equipment yet.

## Modelle (86)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| ACX5448-M | - | 6 | - | [device-types/Juniper/ACX5448-M.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX5448-M.yaml) |
| ACX7024-AC | ACX7024 | 4 | [Datenblatt](https://www.juniper.net/us/en/products/routers/acx-series/acx7000-family-cloud-metro-routers/acx7000-line/acx7024-acx7024x-cloud-metro-routers-datasheet.html) | [device-types/Juniper/ACX7024-AC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7024-AC.yaml) |
| ACX7024X | ACX7024X | 4 | [Datenblatt](https://www.juniper.net/us/en/products/routers/acx-series/acx7000-family-cloud-metro-routers/acx7000-line/acx7024-acx7024x-cloud-metro-routers-datasheet.html) | [device-types/Juniper/ACX7024X.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7024X.yaml) |
| ACX7100-32C-AC-AO | ACX7100-32C-AC-AO | 32 | - | [device-types/Juniper/ACX7100-32C-AC-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-32C-AC-AO.yaml) |
| ACX7100-32C-DC-AO | ACX7100-32C-DC-AO | 32 | - | [device-types/Juniper/ACX7100-32C-DC-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7100-32C-DC-AO.yaml) |
| ACX710DC | ACX710DC | 4 | - | [device-types/Juniper/ACX710DC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX710DC.yaml) |
| ACX7332 | ACX7332 | 8 | - | [device-types/Juniper/ACX7332.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/ACX7332.yaml) |
| EX4400-24MP | EX4400-24MP | 2 | - | [device-types/Juniper/EX4400-24MP.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24MP.yaml) |
| EX4400-24P | EX4400-24P | 2 | - | [device-types/Juniper/EX4400-24P.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24P.yaml) |
| EX4400-24T | EX4400-24T | 2 | - | [device-types/Juniper/EX4400-24T.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24T.yaml) |
| EX4400-24T-AFI | EX4400-24T-AFI | 2 | - | [device-types/Juniper/EX4400-24T-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24T-AFI.yaml) |
| EX4400-24T-DC | EX4400-24T-DC | 2 | - | [device-types/Juniper/EX4400-24T-DC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24T-DC.yaml) |
| EX4400-24T-DC-AFI | EX4400-24T-DC-AFI | 2 | - | [device-types/Juniper/EX4400-24T-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24T-DC-AFI.yaml) |
| EX4400-24X | EX4400-24X | 2 | - | [device-types/Juniper/EX4400-24X.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24X.yaml) |
| EX4400-24X-AFI | EX4400-24X-AFI | 2 | - | [device-types/Juniper/EX4400-24X-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24X-AFI.yaml) |
| EX4400-24X-DC | EX4400-24X-DC | 2 | - | [device-types/Juniper/EX4400-24X-DC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24X-DC.yaml) |
| EX4400-24X-DC-AFI | EX4400-24X-DC-AFI | 2 | - | [device-types/Juniper/EX4400-24X-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-24X-DC-AFI.yaml) |
| EX4400-48F | EX4400-48F | 2 | - | [device-types/Juniper/EX4400-48F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48F.yaml) |
| EX4400-48F-AFI | EX4400-48F-AFI | 2 | - | [device-types/Juniper/EX4400-48F-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48F-AFI.yaml) |
| EX4400-48F-DC | EX4400-48F-DC | 2 | - | [device-types/Juniper/EX4400-48F-DC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48F-DC.yaml) |
| EX4400-48F-DC-AFI | EX4400-48F-DC-AFI | 2 | - | [device-types/Juniper/EX4400-48F-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48F-DC-AFI.yaml) |
| EX4400-48MP | EX4400-48MP | 2 | - | [device-types/Juniper/EX4400-48MP.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48MP.yaml) |
| EX4400-48P | EX4400-48P | 2 | - | [device-types/Juniper/EX4400-48P.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48P.yaml) |
| EX4400-48T | EX4400-48T | 2 | - | [device-types/Juniper/EX4400-48T.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48T.yaml) |
| EX4400-48T-AFI | EX4400-48T-AFI | 2 | - | [device-types/Juniper/EX4400-48T-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48T-AFI.yaml) |
| EX4400-48T-DC | EX4400-48T-DC | 2 | - | [device-types/Juniper/EX4400-48T-DC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48T-DC.yaml) |
| EX4400-48T-DC-AFI | EX4400-48T-DC-AFI | 2 | - | [device-types/Juniper/EX4400-48T-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4400-48T-DC-AFI.yaml) |
| EX4650-48Y-AFI | EX4650-48Y-AFI | 8 | - | [device-types/Juniper/EX4650-48Y-AFI.yml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4650-48Y-AFI.yml) |
| EX4650-48Y-AFO | EX4650-48Y-AFO | 8 | - | [device-types/Juniper/EX4650-48Y-AFO.yml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/EX4650-48Y-AFO.yml) |
| MX204 | MX204 | 4 | - | [device-types/Juniper/MX204.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/MX204.yaml) |
| MX301 | MX301 | 6 | - | [device-types/Juniper/MX301.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/MX301.yaml) |
| PTX10001-MR | - | 12 | [Datenblatt](https://www.juniper.net/us/en/products/routers/ptx-series/ptx10000-line-of-packet-transport-routers-datasheet.html) | [device-types/Juniper/PTX10001-MR.yml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/PTX10001-MR.yml) |
| PTX10003-80C | - | 40 | [Datenblatt](https://www.juniper.net/us/en/products/routers/ptx-series/ptx10000-line-of-packet-transport-routers-datasheet.html) | [device-types/Juniper/PTX10003-80C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/PTX10003-80C.yaml) |
| QFX10002-60C | QFX10002-60C | 60 | - | [device-types/Juniper/QFX10002-60C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX10002-60C.yaml) |
| QFX10002-60C-DC | QFX10002-60C-DC | 60 | - | [device-types/Juniper/QFX10002-60C-DC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX10002-60C-DC.yaml) |
| QFX3500-48S4Q | - | 4 | - | [device-types/Juniper/QFX3500-48S4Q.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX3500-48S4Q.yaml) |
| QFX5110-32Q-AFI | QFX5110-32Q-AFI | 4 | - | [device-types/Juniper/QFX5110-32Q-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-32Q-AFI.yaml) |
| QFX5110-32Q-AFO | QFX5110-32Q-AFO | 4 | - | [device-types/Juniper/QFX5110-32Q-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-32Q-AFO.yaml) |
| QFX5110-32Q-DC-AFI | QFX5110-32Q-DC-AFI | 4 | - | [device-types/Juniper/QFX5110-32Q-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-32Q-DC-AFI.yaml) |
| QFX5110-32Q-DC-AFO | QFX5110-32Q-DC-AFO | 4 | - | [device-types/Juniper/QFX5110-32Q-DC-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-32Q-DC-AFO.yaml) |
| QFX5110-48S-AFI | QFX5110-48S-AFI | 4 | - | [device-types/Juniper/QFX5110-48S-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-48S-AFI.yaml) |
| QFX5110-48S-AFO | QFX5110-48S-AFO | 4 | - | [device-types/Juniper/QFX5110-48S-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-48S-AFO.yaml) |
| QFX5110-48S-DC-AFI | QFX5110-48S-DC-AFI | 4 | - | [device-types/Juniper/QFX5110-48S-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-48S-DC-AFI.yaml) |
| QFX5110-48S-DC-AFO | QFX5110-48S-DC-AFO | 4 | - | [device-types/Juniper/QFX5110-48S-DC-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5110-48S-DC-AFO.yaml) |
| QFX5120-32C-AFI | QFX5120-32C-AFI | 32 | - | [device-types/Juniper/QFX5120-32C-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-32C-AFI.yaml) |
| QFX5120-32C-AFO | QFX5120-32C-AFO | 32 | - | [device-types/Juniper/QFX5120-32C-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-32C-AFO.yaml) |
| QFX5120-32C-DC-AFI | QFX5120-32C-DC-AFI | 32 | - | [device-types/Juniper/QFX5120-32C-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-32C-DC-AFI.yaml) |
| QFX5120-32C-DC-AFO | QFX5120-32C-DC-AFO | 32 | - | [device-types/Juniper/QFX5120-32C-DC-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-32C-DC-AFO.yaml) |
| QFX5120-48T-AFI | QFX5120-48T-AFI | 6 | - | [device-types/Juniper/QFX5120-48T-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48T-AFI.yaml) |
| QFX5120-48T-AFO | QFX5120-48T-AFO | 6 | - | [device-types/Juniper/QFX5120-48T-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48T-AFO.yaml) |
| QFX5120-48T-DC-AFI | QFX5120-48T-DC-AFI | 6 | - | [device-types/Juniper/QFX5120-48T-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48T-DC-AFI.yaml) |
| QFX5120-48T-DC-AFO | QFX5120-48T-DC-AFO | 6 | - | [device-types/Juniper/QFX5120-48T-DC-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48T-DC-AFO.yaml) |
| QFX5120-48Y-AFI2 | QFX5120-48Y-AFI2 | 8 | - | [device-types/Juniper/QFX5120-48Y-AFI2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48Y-AFI2.yaml) |
| QFX5120-48Y-AFO2 | QFX5120-48Y-AFO2 | 8 | - | [device-types/Juniper/QFX5120-48Y-AFO2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48Y-AFO2.yaml) |
| QFX5120-48Y-DC-AFI2 | QFX5120-48Y-DC-AFI2 | 8 | - | [device-types/Juniper/QFX5120-48Y-DC-AFI2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48Y-DC-AFI2.yaml) |
| QFX5120-48Y-DC-AFO2 | QFX5120-48Y-DC-AFO2 | 8 | - | [device-types/Juniper/QFX5120-48Y-DC-AFO2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48Y-DC-AFO2.yaml) |
| QFX5120-48YM-AFI | QFX5120-48YM-AFI | 8 | - | [device-types/Juniper/QFX5120-48YM-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48YM-AFI.yaml) |
| QFX5120-48YM-AFO | QFX5120-48YM-AFO | 8 | - | [device-types/Juniper/QFX5120-48YM-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48YM-AFO.yaml) |
| QFX5120-48YM-DC-AI | QFX5120-48YM-DC-AI | 8 | - | [device-types/Juniper/QFX5120-48YM-DC-AI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48YM-DC-AI.yaml) |
| QFX5120-48YM-DC-AO | QFX5120-48YM-DC-AO | 8 | - | [device-types/Juniper/QFX5120-48YM-DC-AO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5120-48YM-DC-AO.yaml) |
| QFX5200-32C-AFI2 | QFX5200-32C-AFI2 | 32 | - | [device-types/Juniper/QFX5200-32C-AFI2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-AFI2.yaml) |
| QFX5200-32C-AFO2 | QFX5200-32C-AFO2 | 32 | - | [device-types/Juniper/QFX5200-32C-AFO2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-AFO2.yaml) |
| QFX5200-32C-DC-AFI2 | QFX5200-32C-DC-AFI2 | 32 | - | [device-types/Juniper/QFX5200-32C-DC-AFI2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-DC-AFI2.yaml) |
| QFX5200-32C-DC-AFO2 | QFX5200-32C-DC-AFO2 | 32 | - | [device-types/Juniper/QFX5200-32C-DC-AFO2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-DC-AFO2.yaml) |
| QFX5200-32C-DCSAFI | QFX5200-32C-DCSAFI | 32 | - | [device-types/Juniper/QFX5200-32C-DCSAFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-DCSAFI.yaml) |
| QFX5200-32C-DCSAFO | QFX5200-32C-DCSAFO | 32 | - | [device-types/Juniper/QFX5200-32C-DCSAFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-DCSAFO.yaml) |
| QFX5200-32C-SAFI | QFX5200-32C-SAFI | 32 | - | [device-types/Juniper/QFX5200-32C-SAFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-SAFI.yaml) |
| QFX5200-32C-SAFO | QFX5200-32C-SAFO | 32 | - | [device-types/Juniper/QFX5200-32C-SAFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-32C-SAFO.yaml) |
| QFX5200-48Y-AFI | QFX5200-48Y-AFI | 6 | - | [device-types/Juniper/QFX5200-48Y-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-48Y-AFI.yaml) |
| QFX5200-48Y-AFO | QFX5200-48Y-AFO | 6 | - | [device-types/Juniper/QFX5200-48Y-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-48Y-AFO.yaml) |
| QFX5200-48Y-DC-AFI | QFX5200-48Y-DC-AFI | 6 | - | [device-types/Juniper/QFX5200-48Y-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-48Y-DC-AFI.yaml) |
| QFX5200-48Y-DC-AFO | QFX5200-48Y-DC-AFO | 6 | - | [device-types/Juniper/QFX5200-48Y-DC-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5200-48Y-DC-AFO.yaml) |
| QFX5210-64C | - | 64 | - | [device-types/Juniper/QFX5210-64C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C.yaml) |
| QFX5210-64C-AFI | QFX5210-64C-AFI | 64 | - | [device-types/Juniper/QFX5210-64C-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-AFI.yaml) |
| QFX5210-64C-AFI2 | QFX5210-64C-AFI2 | 64 | - | [device-types/Juniper/QFX5210-64C-AFI2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-AFI2.yaml) |
| QFX5210-64C-AFO | QFX5210-64C-AFO | 64 | - | [device-types/Juniper/QFX5210-64C-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-AFO.yaml) |
| QFX5210-64C-AFO2 | QFX5210-64C-AFO2 | 64 | - | [device-types/Juniper/QFX5210-64C-AFO2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-AFO2.yaml) |
| QFX5210-64C-D-AFI2 | QFX5210-64C-D-AFI2 | 64 | - | [device-types/Juniper/QFX5210-64C-D-AFI2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-D-AFI2.yaml) |
| QFX5210-64C-D-AFO2 | QFX5210-64C-D-AFO2 | 64 | - | [device-types/Juniper/QFX5210-64C-D-AFO2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-D-AFO2.yaml) |
| QFX5210-64C-DC-AFI | QFX5210-64C-DC-AFI | 64 | - | [device-types/Juniper/QFX5210-64C-DC-AFI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-DC-AFI.yaml) |
| QFX5210-64C-DC-AFO | QFX5210-64C-DC-AFO | 64 | - | [device-types/Juniper/QFX5210-64C-DC-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5210-64C-DC-AFO.yaml) |
| QFX5220-128C | - | 128 | - | [device-types/Juniper/QFX5220-128C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5220-128C.yaml) |
| QFX5220-128C-AFO | QFX5220-128C-AFO | 128 | - | [device-types/Juniper/QFX5220-128C-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5220-128C-AFO.yaml) |
| QFX5220-128C-D-AFO | QFX5220-128C-D-AFO | 128 | - | [device-types/Juniper/QFX5220-128C-D-AFO.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/QFX5220-128C-D-AFO.yaml) |
| SRX2300 | SRX2300 | 2 | - | [device-types/Juniper/SRX2300.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/SRX2300.yaml) |
| SRX4600 | - | 4 | - | [device-types/Juniper/SRX4600.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Juniper/SRX4600.yaml) |
