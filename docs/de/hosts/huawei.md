# Huawei - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nicht getestet | OSN010N24 (nicht getestet), 34061478 (nicht getestet) |
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ✅ kompatibel | - (kompatibel) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatibel | 02311GBW (kompatibel), 02313URQ (kompatibel) |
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
| [Q28SSLABWE010CGP](../modules/Q28SSLABWE010CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLABWE020CGP](../modules/Q28SSLABWE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLABWE040CGP](../modules/Q28SSLABWE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLALWE080CGP](../modules/Q28SSLALWE080CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBBWE010CGP](../modules/Q28SSLBBWE010CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBBWE020CGP](../modules/Q28SSLBBWE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBBWE040CGP](../modules/Q28SSLBBWE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBLWE080CGP](../modules/Q28SSLBLWE080CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOBSE0-5CGP](../modules/Q28SSLOBSE0-5CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOBSE002CGP](../modules/Q28SSLOBSE002CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatibel | 02311MNN (kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | 02311KNU (nicht getestet), 02312BSS (nicht getestet), 02312KDM (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | QSFP28-100G-LR4 (kompatibel), 02311KNU (kompatibel), 02311KNU-I (kompatibel), 02312BSS (kompatibel) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nicht getestet | 02311KNU (nicht getestet), 02312BSS (nicht getestet) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nicht getestet | 02311YXR (nicht getestet) |
| [Q28SSLOLQE080CGP](../modules/Q28SSLOLQE080CGP.md) | ➖ nicht getestet | 02311YXR (nicht getestet) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nicht getestet | - (nicht getestet) |

## Testprotokolle

| Test | Modul | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2023-12-21-0007](../../../data/tests/2023/12/T-2023-12-21-0007.json) | Q28SML85QV010CGP | V200R022C00SPC500 + V200R022SPH010 | huawei | ✅ bestanden | n/r | 2023-12-21 | field-report (reviewed) |

## Modelle (20)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| CE6820H-48S6CQ | CE6820H-48S6CQ | 6 | - | [device-types/Huawei/CE6820H-48S6CQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE6820H-48S6CQ.yaml) |
| CE6863E-48S6CQ | 02354GCT | 6 | - | [device-types/Huawei/CE6863E-48S6CQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE6863E-48S6CQ.yaml) |
| CE6865-48S8CQ-EI | 02351RFC | 8 | - | [device-types/Huawei/CE6865-48S8CQ-EI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE6865-48S8CQ-EI.yaml) |
| CE6870-48S6CQ-EI | - | 6 | - | [device-types/Huawei/CE6870-48S6CQ-EI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE6870-48S6CQ-EI.yaml) |
| CE6881-48S6CQ | 02352QGF | 6 | - | [device-types/Huawei/CE6881-48S6CQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE6881-48S6CQ.yaml) |
| CE6885-48YS8CQ | - | 8 | - | [device-types/Huawei/CE6885-48YS8CQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE6885-48YS8CQ.yaml) |
| CE8850-64CQ-EI | CE8850-64CQ-EI | 64 | - | [device-types/Huawei/CE8850-64CQ-EI.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE8850-64CQ-EI.yaml) |
| CE8855-32CQ4BQ | 02355KUD | 32 | - | [device-types/Huawei/CE8855-32CQ4BQ.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CE8855-32CQ4BQ.yaml) |
| CloudEngine S5732-H48UM4Y2CZ-V2 | 02354VBU | 2 | - | [device-types/Huawei/CloudEngine-S5732-H48UM4Y2CZ-V2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/CloudEngine-S5732-H48UM4Y2CZ-V2.yaml) |
| D5V6-256G-NVMe-Ctrl | 03050MRN | 2 | - | [device-types/Huawei/D5V6-256G-NVMe-Ctrl.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/D5V6-256G-NVMe-Ctrl.yaml) |
| D5V6-512G-NVMe-Ctrl | 02355GVC | 2 | - | [device-types/Huawei/D5V6-512G-NVMe-Ctrl.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/D5V6-512G-NVMe-Ctrl.yaml) |
| NE8000 F1A-8H20Q | 02353AES | 8 | - | [device-types/Huawei/NE8000-F1A-8H20Q.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/NE8000-F1A-8H20Q.yaml) |
| S5732-H24UM2CC | S5732-H24UM2CC | 2 | - | [device-types/Huawei/S5732-H24UM2CC.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S5732-H24UM2CC.yaml) |
| S6730-H24X4Y4C | S6730-H24X4Y4C | 4 | - | [device-types/Huawei/S6730-H24X4Y4C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S6730-H24X4Y4C.yaml) |
| S6730-H24X6C | S6730-H24X6C | 6 | - | [device-types/Huawei/S6730-H24X6C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S6730-H24X6C.yaml) |
| S6730-H28X6CZ-TV2 | 02354VCS | 6 | - | [device-types/Huawei/S6730-H28X6CZ-TV2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S6730-H28X6CZ-TV2.yaml) |
| S6730-H28Y4C | S6730-H28Y4C | 4 | - | [device-types/Huawei/S6730-H28Y4C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S6730-H28Y4C.yaml) |
| S6730-H48X6C | S6730-H48X6C | 6 | - | [device-types/Huawei/S6730-H48X6C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S6730-H48X6C.yaml) |
| S6730-H48Y6C-V2 | 02354NGU | 6 | - | [device-types/Huawei/S6730-H48Y6C-V2.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S6730-H48Y6C-V2.yaml) |
| S6750-H48Y8C | 02355UEL | 8 | - | [device-types/Huawei/S6750-H48Y8C.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Huawei/S6750-H48Y8C.yaml) |
