# Infinera - Host models with matching ports (QSFP28)

Source: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Coding

| Module | Status | OEM part number |
|---|---|---|
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ compatible | TOM-100G-Q-SR4 (compatible) |
| [Q28SSL081E025CGP](../modules/Q28SSL081E025CGP.md) | ➖ untested | - (untested) |
| [Q28SSL085E025CGP](../modules/Q28SSL085E025CGP.md) | ➖ untested | - (untested) |
| [Q28SSL095E025CGP](../modules/Q28SSL095E025CGP.md) | ➖ untested | - (untested) |
| [Q28SSLOCQD002CGE](../modules/Q28SSLOCQD002CGE.md) | ➖ untested | TOM-100G-Q-CWDM4 (untested) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ✅ compatible | TOM-100G-Q-CWDM4 (compatible) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ untested | TOM-100G-Q-LR4 (untested) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ compatible | TOM-100G-Q-LR4 (compatible) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ untested | ZXS-QDF4ZZZZ-00 (untested) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ untested | ZXS-QDL4ZZZZ-00 (untested) |
| [QDDSSMOBQE0-5CGP](../modules/QDDSSMOBQE0-5CGP.md) | ⚠️ conditional | ZXS-QDD4ZZZZ-00 (conditional) |

## Test records

| Test | Module | Firmware | Coding | Result | DDM | Date | Source |
|---|---|---|---|---|---|---|---|
| [T-2024-04-00-0004](../../data/tests/2024/04/T-2024-04-00-0004.json) | Q28SSLOLQE010CGP | n/r | infinera | ✅ pass | n/r | 2024-04 | field-report (reviewed) |
| [T-2024-08-00-0009](../../data/tests/2024/08/T-2024-08-00-0009.json) | Q28SSLOCQD002CGP | n/r | infinera | ✅ pass | n/r | 2024-08 | field-report (reviewed) |

## Models (1)

| Model | Part number | Ports | Datasheet | Source |
|---|---|---|---|---|
| Cloud Xpress 2 | - | 12 | - | [device-types/Infinera/Cloud-Xpress-2.yml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Infinera/Cloud-Xpress-2.yml) |
