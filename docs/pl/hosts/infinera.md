# Infinera - Modele hostów z pasującymi portami (QSFP28)

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Źródło: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodowanie

| Moduł | Status | Numer części OEM |
|---|---|---|
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatybilny | TOM-100G-Q-SR4 (kompatybilny) |
| [Q28SSL081E025CGP](../modules/Q28SSL081E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL085E025CGP](../modules/Q28SSL085E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL095E025CGP](../modules/Q28SSL095E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOCQD002CGE](../modules/Q28SSLOCQD002CGE.md) | ➖ nietestowany | TOM-100G-Q-CWDM4 (nietestowany) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ kompatybilny | TOM-100G-Q-CWDM4 (kompatybilny) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nietestowany | TOM-100G-Q-LR4 (nietestowany) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatybilny | TOM-100G-Q-LR4 (kompatybilny) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ nietestowany | ZXS-QDF4ZZZZ-00 (nietestowany) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nietestowany | ZXS-QDL4ZZZZ-00 (nietestowany) |
| [QDDSSMOBQE0-5CGP](../modules/QDDSSMOBQE0-5CGP.md) | ⚠️ warunkowo | ZXS-QDD4ZZZZ-00 (warunkowo) |

## Rekordy testów

| Test | Moduł | Firmware | Kodowanie | Wynik | DDM | Data | Źródło |
|---|---|---|---|---|---|---|---|
| [T-2024-04-00-0004](../../../data/tests/2024/04/T-2024-04-00-0004.json) | Q28SSLOLQE010CGP | n/r | infinera | ✅ pass | n/r | 2024-04 | field-report (reviewed) |
| [T-2024-08-00-0009](../../../data/tests/2024/08/T-2024-08-00-0009.json) | Q28SSLOCQD002CGP | n/r | infinera | ✅ pass | n/r | 2024-08 | field-report (reviewed) |

## Modele (1)

| Model | Numer części | Porty | Karta katalogowa | Źródło |
|---|---|---|---|---|
| Cloud Xpress 2 | - | 12 | - | [device-types/Infinera/Cloud-Xpress-2.yml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Infinera/Cloud-Xpress-2.yml) |
