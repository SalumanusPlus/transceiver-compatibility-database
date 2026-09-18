# Arista - Modele hostów z pasującymi portami (QSFP-DD)

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Źródło: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `400gbase-x-qsfpdd`, imported 2026-09-09. Models whose device-type definition lists at least one 400GBASE-X QSFP-DD interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodowanie

| Moduł | Status | Numer części OEM |
|---|---|---|
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ✅ kompatybilny | QSFP-100G-SWDM4 (kompatybilny) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatybilny | QSFP-100G-SR4 (kompatybilny) |
| [Q28SSL101E025CGP](../modules/Q28SSL101E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLABWE010CGP](../modules/Q28SSLABWE010CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLABWE020CGP](../modules/Q28SSLABWE020CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLABWE040CGP](../modules/Q28SSLABWE040CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLBBWE010CGP](../modules/Q28SSLBBWE010CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLBBWE040CGP](../modules/Q28SSLBBWE040CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOBSE0-5CGP](../modules/Q28SSLOBSE0-5CGP.md) | ➖ nietestowany | QSFP-100G-DR (nietestowany) |
| [Q28SSLOBSE002CGP](../modules/Q28SSLOBSE002CGP.md) | ➖ nietestowany | QSFP-100G-FR (nietestowany) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatybilny | QSFP-100G-CWDM4 (kompatybilny) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nietestowany | QSFP-100G-LR4 (nietestowany) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatybilny | QSFP-100G-LR4 (kompatybilny) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nietestowany | - (nietestowany) |
| [QDDSMM85QV010CGP](../modules/QDDSMM85QV010CGP.md) | ➖ nietestowany | QDD-400G-SR8 (nietestowany) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nietestowany | QDD-400G-LR4 (nietestowany) |

## Rekordy testów

| Test | Moduł | Firmware | Kodowanie | Wynik | DDM | Data | Źródło |
|---|---|---|---|---|---|---|---|
| [T-2024-07-19-0001](../../../data/tests/2024/07/T-2024-07-19-0001.json) | Q28SSLOLQE010CGP | n/r | arista | ✅ pass | n/r | 2024-07-19 | field-report (reviewed) |
| [T-2024-07-19-0008](../../../data/tests/2024/07/T-2024-07-19-0008.json) | Q28SML85QV010CGP | n/r | arista | ✅ pass | n/r | 2024-07-19 | field-report (reviewed) |

## Modele (35)

| Model | Numer części | Porty | Karta katalogowa | Źródło |
|---|---|---|---|---|
| DCS-7050CX4-24D8-F | DCS-7050CX4-24D8-F | 8 | - | [device-types/Arista/DCS-7050CX4-24D8-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050CX4-24D8-F.yaml) |
| DCS-7050CX4-24D8-R | DCS-7050CX4-24D8-R | 8 | - | [device-types/Arista/DCS-7050CX4-24D8-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050CX4-24D8-R.yaml) |
| DCS-7050CX4M-48D8-F | DCS-7050CX4M-48D8-F | 8 | - | [device-types/Arista/DCS-7050CX4M-48D8-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050CX4M-48D8-F.yaml) |
| DCS-7050DX4-32S-F | DCS-7050DX4-32S-F | 32 | - | [device-types/Arista/DCS-7050DX4-32S-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050DX4-32S-F.yaml) |
| DCS-7050DX4-32S-R | DCS-7050DX4-32S-R | 32 | - | [device-types/Arista/DCS-7050DX4-32S-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050DX4-32S-R.yaml) |
| DCS-7050DX4M-32S-F | DCS-7050DX4M-32S-F | 32 | - | [device-types/Arista/DCS-7050DX4M-32S-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050DX4M-32S-F.yaml) |
| DCS-7050SDX4-48D8-F | DCS-7050SDX4-48D8-F | 8 | - | [device-types/Arista/DCS-7050SDX4-48D8-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050SDX4-48D8-F.yaml) |
| DCS-7050SDX4-48D8-R | DCS-7050SDX4-48D8-R | 8 | - | [device-types/Arista/DCS-7050SDX4-48D8-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050SDX4-48D8-R.yaml) |
| DCS-7050SPX4-48D8-F | DCS-7050SPX4-48D8-F | 8 | - | [device-types/Arista/DCS-7050SPX4-48D8-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050SPX4-48D8-F.yaml) |
| DCS-7050SPX4-48D8-R | DCS-7050SPX4-48D8-R | 8 | - | [device-types/Arista/DCS-7050SPX4-48D8-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7050SPX4-48D8-R.yaml) |
| DCS-7060DX4-32 | - | 32 | - | [device-types/Arista/DCS-7060DX4-32.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7060DX4-32.yaml) |
| DCS-7060DX5-32-F | DCS-7060DX5-32-F | 32 | - | [device-types/Arista/DCS-7060DX5-32-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7060DX5-32-F.yaml) |
| DCS-7060DX5-32-R | DCS-7060DX5-32-R | 32 | - | [device-types/Arista/DCS-7060DX5-32-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7060DX5-32-R.yaml) |
| DCS-7060DX5-64S-F | DCS-7060DX5-64S-F | 64 | - | [device-types/Arista/DCS-7060DX5-64S-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7060DX5-64S-F.yaml) |
| DCS-7060DX5-64S-R | DCS-7060DX5-64S-R | 64 | - | [device-types/Arista/DCS-7060DX5-64S-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7060DX5-64S-R.yaml) |
| DCS-7280CR3-32D4-F | DCS-7280CR3-32D4-F | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3-32D4-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3-32D4-F.yaml) |
| DCS-7280CR3-32D4-R | DCS-7280CR3-32D4-R | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3-32D4-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3-32D4-R.yaml) |
| DCS-7280CR3-36S-F | DCS-7280CR3-36S-F | 2 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3-36S-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3-36S-F.yaml) |
| DCS-7280CR3-36S-R | DCS-7280CR3-36S-R | 2 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3-36S-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3-36S-R.yaml) |
| DCS-7280CR3A-48D6-F | DCS-7280CR3A-48D6-F | 6 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3A-48D6-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3A-48D6-F.yaml) |
| DCS-7280CR3A-48D6-R | DCS-7280CR3A-48D6-R | 6 | - | [device-types/Arista/DCS-7280CR3A-48D6-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3A-48D6-R.yaml) |
| DCS-7280CR3AM-24D12-F | DCS-7280CR3AM-24D12-F | 12 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3AM-24D12-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3AM-24D12-F.yaml) |
| DCS-7280CR3K-32D4-F | DCS-7280CR3K-32D4-F | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-32D4-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-32D4-F.yaml) |
| DCS-7280CR3K-32D4-R | DCS-7280CR3K-32D4-R | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-32D4-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-32D4-R.yaml) |
| DCS-7280CR3K-32D4A-F | DCS-7280CR3K-32D4A-F | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-32D4A-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-32D4A-F.yaml) |
| DCS-7280CR3K-32D4A-R | DCS-7280CR3K-32D4A-R | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-32D4A-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-32D4A-R.yaml) |
| DCS-7280CR3K-36A-F | DCS-7280CR3K-36A-F | 2 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-36A-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-36A-F.yaml) |
| DCS-7280CR3K-36A-R | DCS-7280CR3K-36A-R | 2 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-36A-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-36A-R.yaml) |
| DCS-7280CR3K-36S-F | DCS-7280CR3K-36S-F | 2 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-36S-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-36S-F.yaml) |
| DCS-7280CR3K-36S-R | DCS-7280CR3K-36S-R | 2 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3K-36S-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3K-36S-R.yaml) |
| DCS-7280CR3MK-32D4A-S-F | DCS-7280CR3MK-32D4A-S-F | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3MK-32D4A-S-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3MK-32D4A-S-F.yaml) |
| DCS-7280CR3MK-32D4A-S-R | DCS-7280CR3MK-32D4A-S-R | 4 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280CR3MK-32D4A-S-R.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280CR3MK-32D4A-S-R.yaml) |
| DCS-7280DR3-24-F | DCS-7280DR3-24-F | 24 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280DR3-24-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280DR3-24-F.yaml) |
| DCS-7280DR3A-54-F | DCS-7280DR3A-54-F | 54 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280DR3A-54-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280DR3A-54-F.yaml) |
| DCS-7280DR3K-24-F | DCS-7280DR3K-24-F | 24 | [Karta katalogowa](https://www.arista.com/assets/data/pdf/Datasheets/7280R-DataSheet.pdf) | [device-types/Arista/DCS-7280DR3K-24-F.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Arista/DCS-7280DR3K-24-F.yaml) |
