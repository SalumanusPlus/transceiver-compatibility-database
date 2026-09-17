# Compatibility matrix

Three result states: pass, partial (link works, something else does not, see notes), fail. No test = no row.

| Module | Platform | Firmware | Coding | Result | DDM | Test | Date |
|---|---|---|---|---|---|---|---|
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Infinera MXP200GOTN | n/r | infinera | ✅ pass | n/r | [T-2024-04-00-0004](./../data/tests/2024/04/T-2024-04-00-0004.json) | 2024-04 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Arista (model not recorded) | n/r | arista | ✅ pass | n/r | [T-2024-07-19-0001](./../data/tests/2024/07/T-2024-07-19-0001.json) | 2024-07-19 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Ciena 5120 | n/r | ciena | ✅ pass | n/r | [T-2024-11-00-0002](./../data/tests/2024/11/T-2024-11-00-0002.json) | 2024-11 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Ciena 5120 | n/r | ciena | ❌ fail | n/r | [T-2024-11-00-0003](./../data/tests/2024/11/T-2024-11-00-0003.json) | 2024-11 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Nokia FANT network termination card | n/r | nokia | ✅ pass | n/r | [T-2025-00-00-0005](./../data/tests/2025/T-2025-00-00-0005.json) | 2025 |

## Coding compatibility register

Vendor-declared coding status per module (not a test result). Details and notes on each module page.

| Module | Host vendor | OEM part number | Status |
|---|---|---|---|
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Alcatel-Lucent | QSFP-100G-LR4 (903878-90) | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Arista | QSFP-100G-LR4 | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Aruba (HPE) | JL310A | ⚠️ conditional |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Ciena | XCVR-Q10V31 | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Ciena | XCVR-Q10V01 | ❌ incompatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Cisco | QSFP-100G-LR4-S | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Dell | 407-BCDH | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Dell | 407-BCDH-I | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Dell | QSFP28-100G-LR4 | ➖ untested |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Edgecore | ET7402-LR4 | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Edgecore | ET7402-LR4-I | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Emerge | - | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Extreme | 10403 | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Fortinet | FN-TRAN-QSFP28-LR | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | GBC Photonics | Q28SSLOLQE010CGP | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | H3C | JL275A | ❌ incompatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Huawei | QSFP28-100G-LR4 | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Huawei | 02311KNU | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Huawei | 02311KNU-I | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Huawei | 02312BSS | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Infinera | TOM-100G-Q-LR4 | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Intel | E100GQSFP28LRX | ➖ untested |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Juniper | QSFP-100G-LR4-D (740-073859) | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | NVIDIA / Mellanox | MMA1L10-CR | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | MikroTik | Q28+31DLC10D | ➖ untested |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Nokia | 3HE10550AA | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Nokia | 3AL82074AA | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Nokia | 3FE73400AA | ✅ compatible |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Palo Alto Networks | PAN-QSFP28-100GBASE-LR4 | ➖ untested |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | UfiSpace | - | ✅ compatible |
