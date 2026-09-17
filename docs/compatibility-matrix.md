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
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | GBC Photonics | - | ✅ compatible |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Arista | QSFP-100G-SWDM4 | ➖ untested |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Aruba (HPE) | - | ➖ untested |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Broadcom | - | ➖ untested |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Cisco | - | ➖ untested |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Extreme | - | ➖ untested |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Huawei | - | ➖ untested |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Juniper | - | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | GBC Photonics | Q28SMM85QV010CGP | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Arista | QSFP-100G-SR4 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Aruba (HPE) | JL309A | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Broadcom | - | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Brocade | 100G-QSFP28-SR4 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Cisco | QSFP-100G-SR4-S | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Dell | QSFP28-100G-SR4 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | ECI | OTR100Q28-SR4 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Edgecore | ET7402-SR4 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Emerge | - | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Extreme | 100G-QSFP28-SR4-I | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Huawei | 02311GBW | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Huawei | 02313URQ | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Infinera | TOM-100G-Q-SR4 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Juniper | 740-058734 (QSFP-100GBASE-SR4) | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Juniper | 740-061405 (JNP-QSFP-100G-SR4) | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | NVIDIA / Mellanox | MMA1B00-C100D | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Nokia | 1AB474800004 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | UfiSpace | - | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | GBC Photonics | - | ✅ compatible |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Ciena | 160-9433-900 | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Cisco | QSFP-100G-LR-S | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Edgecore | ET7402-LR1 | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Extreme | - | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Juniper | - | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | NVIDIA / Mellanox | - | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | GBC Photonics | Q28SSLOCQD002CGP | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Alcatel-Lucent | QSFP-100G-CWDM4 (903877-90) | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Arista | QSFP-100G-CWDM4 | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Aruba (HPE) | R0Z30A | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Ciena | 160-9403-900 | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Cisco | QSFP-100G-CWDM4-S | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Dell | QSFP-100G-CWDM4 | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Extreme | 100G-QSFP28-CWDM4-2KM | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Fortinet | FN-TRAN-QSFP28-CWDM4 | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Huawei | 02311MNN | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Infinera | TOM-100G-Q-CWDM4 | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Juniper | 740-061408 (JNP-QSFP-100G-CWDM) | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | MikroTik | Q28+IRDLC2D | ➖ untested |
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
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | GBC Photonics | QDDSSMOBQE0.5CGP | ✅ compatible |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Cisco | - | ➖ untested |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Edgecore | - | ➖ untested |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Infinera | ZXS-QDD4ZZZZ-00 | ➖ untested |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Juniper | 740-085351 (QDD-400G-DR4) | ➖ untested |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | UfiSpace | - | ➖ untested |

## Host models with matching ports

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Host vendor | Models | QSFP28 ports | Test records |
|---|---|---|---|
| [Alcatel-Lucent](./hosts/alcatel-lucent.md) | 2 | 8 | 0 |
| [Arista](./hosts/arista.md) | 143 | 2963 | 1 |
| [Ciena](./hosts/ciena.md) | 7 | 70 | 2 |
| [Cisco](./hosts/cisco.md) | 54 | 814 | 0 |
| [Dell](./hosts/dell.md) | 11 | 99 | 0 |
| [Edgecore](./hosts/edgecore.md) | 8 | 82 | 0 |
| [Extreme Networks](./hosts/extreme.md) | 34 | 336 | 0 |
| [Fortinet](./hosts/fortinet.md) | 15 | 126 | 0 |
| [HPE / Aruba](./hosts/hpe-aruba.md) | 22 | 174 | 0 |
| [Huawei](./hosts/huawei.md) | 20 | 192 | 0 |
| [Infinera](./hosts/infinera.md) | 1 | 12 | 1 |
| [Juniper](./hosts/juniper.md) | 86 | 1826 | 0 |
| [MikroTik](./hosts/mikrotik.md) | 6 | 28 | 0 |
| [Nokia](./hosts/nokia.md) | 8 | 246 | 1 |
| [NVIDIA / Mellanox](./hosts/nvidia-mellanox.md) | 10 | 248 | 0 |
| [Palo Alto Networks](./hosts/palo-alto.md) | 19 | 86 | 0 |
| [UfiSpace](./hosts/ufispace.md) | 4 | 67 | 0 |
