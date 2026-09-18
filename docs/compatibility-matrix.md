# Compatibility matrix

Three result states: pass, partial (link works, something else does not, see notes), fail. No test = no row.

| Module | Platform | Firmware | Coding | Result | DDM | Test | Date |
|---|---|---|---|---|---|---|---|
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Huawei CE6881-48S6CQ | V200R022C00SPC500 + V200R022SPH010 | huawei | ✅ pass | n/r | [T-2023-12-21-0007](./../data/tests/2023/12/T-2023-12-21-0007.json) | 2023-12-21 |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Arista (model not recorded) | n/r | arista | ✅ pass | n/r | [T-2024-07-19-0008](./../data/tests/2024/07/T-2024-07-19-0008.json) | 2024-07-19 |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Nokia (model not recorded) | n/r | nokia | ⚠️ partial | n/r | [T-2022-09-00-0010](./../data/tests/2022/09/T-2022-09-00-0010.json) | 2022-09 |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Extreme Networks X690 (also X695, X870 per register) | EXOS 32.6.x / 32.7.x | extreme | ⚠️ partial | n/r | [T-2023-02-00-0006](./../data/tests/2023/02/T-2023-02-00-0006.json) | 2023-02 |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Infinera (model not recorded) | n/r | infinera | ✅ pass | n/r | [T-2024-08-00-0009](./../data/tests/2024/08/T-2024-08-00-0009.json) | 2024-08 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Infinera MXP200GOTN | n/r | infinera | ✅ pass | n/r | [T-2024-04-00-0004](./../data/tests/2024/04/T-2024-04-00-0004.json) | 2024-04 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Arista (model not recorded) | n/r | arista | ✅ pass | n/r | [T-2024-07-19-0001](./../data/tests/2024/07/T-2024-07-19-0001.json) | 2024-07-19 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Ciena 5120 | n/r | ciena | ✅ pass | n/r | [T-2024-11-00-0002](./../data/tests/2024/11/T-2024-11-00-0002.json) | 2024-11 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Ciena 5120 | n/r | ciena | ❌ fail | n/r | [T-2024-11-00-0003](./../data/tests/2024/11/T-2024-11-00-0003.json) | 2024-11 |
| [Q28SSLOLQE010CGP](./modules/Q28SSLOLQE010CGP.md) | Nokia FANT network termination card | n/r | nokia | ✅ pass | n/r | [T-2025-00-00-0005](./../data/tests/2025/T-2025-00-00-0005.json) | 2025 |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Cisco N9K (model not recorded) | n/r | cisco | ✅ pass | n/r | [T-2022-10-00-0011](./../data/tests/2022/10/T-2022-10-00-0011.json) | 2022-10 |

## Coding compatibility register

Vendor-declared coding status per module (not a test result). Details and notes on each module page.

| Module | Host vendor | OEM part number | Status |
|---|---|---|---|
| [Q28DML85DV010CGP](./modules/Q28DML85DV010CGP.md) | Cisco | QSFP-40/100-SRBD | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | GBC Photonics | - | ✅ compatible |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Cisco | QSFP-100G-LR4-S | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Dell | - | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Edgecore | - | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Extreme | 10403 | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Fortinet | FN-TRAN-QSFP28-LR | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Huawei | OSN010N24 | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Huawei | 34061478 | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Juniper | 740-061409 (JNP-QSFP-100G-LR4) | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Juniper | 740-073859 (QSFP-100G-LR4-D) | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Juniper | - | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | Nokia | 3HE10550AA | ➖ untested |
| [Q28DSLOLQE010CGP](./modules/Q28DSLOLQE010CGP.md) | PacketLight | - | ➖ untested |
| [Q28DSLOLQE025CGP](./modules/Q28DSLOLQE025CGP.md) | Juniper | 740-061409 (JNP-QSFP-100G-LR4) | ➖ untested |
| [Q28DSLOLQE025CGP](./modules/Q28DSLOLQE025CGP.md) | PacketLight | - | ➖ untested |
| [Q28DSLOLQE080CGP](./modules/Q28DSLOLQE080CGP.md) | Nokia | 1AB474800044 | ➖ untested |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Arista | QSFP-100G-SWDM4 | ✅ compatible |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Aruba (HPE) | - | ⚠️ conditional |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Broadcom | - | ✅ compatible |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Cisco | - | ✅ compatible |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Extreme | - | ⚠️ conditional |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | GBC Photonics | Q28SML85QV010CGP | ✅ compatible |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | H3C | - | ❌ incompatible |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Huawei | - | ✅ compatible |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Juniper | - | ⚠️ conditional |
| [Q28SML85QV010CGP](./modules/Q28SML85QV010CGP.md) | Nokia | 3HE10551AA | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Arista | QSFP-100G-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Aruba (HPE) | 845966-B21 | ❌ incompatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Aruba (HPE) | JL309A | ⚠️ conditional |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Broadcom | - | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Brocade | 100G-QSFP28-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Cisco | QSFP-100G-SM-SR | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Cisco | QSFP-100G-SR4-S | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Dell | - | ❌ incompatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Dell | QSFP28-100G-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | ECI | OTR100Q28-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Edgecore | ET7402-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Emerge | - | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Extreme | 100G-QSFP28-SR4-I | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | GBC Photonics | Q28SMM85QV010CGP | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | H3C | JL274A | ❌ incompatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Huawei | 02311GBW | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Huawei | 02313URQ | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Infinera | TOM-100G-Q-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Ixia | QSFP28-SR4-XCVR | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Juniper | JNP-QSFP-100G-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Juniper | QSFP-100GBASE-SR4 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Nokia | 1AB474800004 | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | NVIDIA / Mellanox | MMA1B00-C100D | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Palo Alto Networks | PAN-QSFP28-100GBASE-SR4 | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | Supermicro | TRX-100GbE-SR4-FIN | ➖ untested |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | UfiSpace | - | ✅ compatible |
| [Q28SMM85QV010CGP](./modules/Q28SMM85QV010CGP.md) | ZTE | 033030600022 | ➖ untested |
| [Q28SSL071E025CGP](./modules/Q28SSL071E025CGP.md) | GBC Photonics | Q28SSL071E025CGP | ✅ compatible |
| [Q28SSL071E025CGP](./modules/Q28SSL071E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL071E025CGP](./modules/Q28SSL071E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL071E025CGP](./modules/Q28SSL071E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL071E025CGP](./modules/Q28SSL071E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL071E025CGP](./modules/Q28SSL071E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSL075E025CGP](./modules/Q28SSL075E025CGP.md) | GBC Photonics | Q28SSL075E025CGP | ✅ compatible |
| [Q28SSL075E025CGP](./modules/Q28SSL075E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL075E025CGP](./modules/Q28SSL075E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL075E025CGP](./modules/Q28SSL075E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL075E025CGP](./modules/Q28SSL075E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL075E025CGP](./modules/Q28SSL075E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSL081E025CGP](./modules/Q28SSL081E025CGP.md) | GBC Photonics | Q28SSL081E025CGP | ✅ compatible |
| [Q28SSL081E025CGP](./modules/Q28SSL081E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL081E025CGP](./modules/Q28SSL081E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL081E025CGP](./modules/Q28SSL081E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL081E025CGP](./modules/Q28SSL081E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL081E025CGP](./modules/Q28SSL081E025CGP.md) | Infinera | - | ➖ untested |
| [Q28SSL081E025CGP](./modules/Q28SSL081E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSL083E025CGP](./modules/Q28SSL083E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL083E025CGP](./modules/Q28SSL083E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL083E025CGP](./modules/Q28SSL083E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL083E025CGP](./modules/Q28SSL083E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL085E025CGP](./modules/Q28SSL085E025CGP.md) | GBC Photonics | Q28SSL085E025CGP | ✅ compatible |
| [Q28SSL085E025CGP](./modules/Q28SSL085E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL085E025CGP](./modules/Q28SSL085E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL085E025CGP](./modules/Q28SSL085E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL085E025CGP](./modules/Q28SSL085E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL085E025CGP](./modules/Q28SSL085E025CGP.md) | Infinera | - | ➖ untested |
| [Q28SSL085E025CGP](./modules/Q28SSL085E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSL091E025CGP](./modules/Q28SSL091E025CGP.md) | GBC Photonics | Q28SSL091E025CGP | ✅ compatible |
| [Q28SSL091E025CGP](./modules/Q28SSL091E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL091E025CGP](./modules/Q28SSL091E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL091E025CGP](./modules/Q28SSL091E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL091E025CGP](./modules/Q28SSL091E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL091E025CGP](./modules/Q28SSL091E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSL093E025CGP](./modules/Q28SSL093E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL093E025CGP](./modules/Q28SSL093E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL093E025CGP](./modules/Q28SSL093E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL093E025CGP](./modules/Q28SSL093E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL095E025CGP](./modules/Q28SSL095E025CGP.md) | GBC Photonics | Q28SSL095E025CGP | ✅ compatible |
| [Q28SSL095E025CGP](./modules/Q28SSL095E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL095E025CGP](./modules/Q28SSL095E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL095E025CGP](./modules/Q28SSL095E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL095E025CGP](./modules/Q28SSL095E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL095E025CGP](./modules/Q28SSL095E025CGP.md) | Infinera | - | ➖ untested |
| [Q28SSL095E025CGP](./modules/Q28SSL095E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSL101E025CGP](./modules/Q28SSL101E025CGP.md) | GBC Photonics | Q28SSL101E025CGP | ✅ compatible |
| [Q28SSL101E025CGP](./modules/Q28SSL101E025CGP.md) | Arista | - | ➖ untested |
| [Q28SSL101E025CGP](./modules/Q28SSL101E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL101E025CGP](./modules/Q28SSL101E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL101E025CGP](./modules/Q28SSL101E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL101E025CGP](./modules/Q28SSL101E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL101E025CGP](./modules/Q28SSL101E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSL105E025CGP](./modules/Q28SSL105E025CGP.md) | GBC Photonics | Q28SSL105E025CGP | ✅ compatible |
| [Q28SSL105E025CGP](./modules/Q28SSL105E025CGP.md) | Ciena | - | ➖ untested |
| [Q28SSL105E025CGP](./modules/Q28SSL105E025CGP.md) | Cisco | - | ➖ untested |
| [Q28SSL105E025CGP](./modules/Q28SSL105E025CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSL105E025CGP](./modules/Q28SSL105E025CGP.md) | Huawei | - | ➖ untested |
| [Q28SSL105E025CGP](./modules/Q28SSL105E025CGP.md) | Juniper | - | ➖ untested |
| [Q28SSLABWE010CGP](./modules/Q28SSLABWE010CGP.md) | GBC Photonics | - | ✅ compatible |
| [Q28SSLABWE010CGP](./modules/Q28SSLABWE010CGP.md) | Arista | - | ➖ untested |
| [Q28SSLABWE010CGP](./modules/Q28SSLABWE010CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLABWE010CGP](./modules/Q28SSLABWE010CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLABWE020CGP](./modules/Q28SSLABWE020CGP.md) | GBC Photonics | - | ✅ compatible |
| [Q28SSLABWE020CGP](./modules/Q28SSLABWE020CGP.md) | Arista | - | ➖ untested |
| [Q28SSLABWE020CGP](./modules/Q28SSLABWE020CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLABWE020CGP](./modules/Q28SSLABWE020CGP.md) | Dell | - | ➖ untested |
| [Q28SSLABWE020CGP](./modules/Q28SSLABWE020CGP.md) | Extreme | - | ➖ untested |
| [Q28SSLABWE020CGP](./modules/Q28SSLABWE020CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLABWE040CGP](./modules/Q28SSLABWE040CGP.md) | Arista | - | ➖ untested |
| [Q28SSLABWE040CGP](./modules/Q28SSLABWE040CGP.md) | Dell | - | ➖ untested |
| [Q28SSLABWE040CGP](./modules/Q28SSLABWE040CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLABWE040CGP](./modules/Q28SSLABWE040CGP.md) | Juniper | 740-173676 (QSFP-100G-ERBD-U) | ➖ untested |
| [Q28SSLABWE040CGP](./modules/Q28SSLABWE040CGP.md) | Nokia | - | ➖ untested |
| [Q28SSLALWE080CGP](./modules/Q28SSLALWE080CGP.md) | GBC Photonics | Q28SSLALWE080CGP | ✅ compatible |
| [Q28SSLALWE080CGP](./modules/Q28SSLALWE080CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLALWE080CGP](./modules/Q28SSLALWE080CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLBBWE010CGP](./modules/Q28SSLBBWE010CGP.md) | GBC Photonics | - | ✅ compatible |
| [Q28SSLBBWE010CGP](./modules/Q28SSLBBWE010CGP.md) | Arista | - | ➖ untested |
| [Q28SSLBBWE010CGP](./modules/Q28SSLBBWE010CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLBBWE010CGP](./modules/Q28SSLBBWE010CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLBBWE020CGP](./modules/Q28SSLBBWE020CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLBBWE020CGP](./modules/Q28SSLBBWE020CGP.md) | Dell | - | ➖ untested |
| [Q28SSLBBWE020CGP](./modules/Q28SSLBBWE020CGP.md) | Extreme | - | ➖ untested |
| [Q28SSLBBWE020CGP](./modules/Q28SSLBBWE020CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLBBWE040CGP](./modules/Q28SSLBBWE040CGP.md) | Arista | - | ➖ untested |
| [Q28SSLBBWE040CGP](./modules/Q28SSLBBWE040CGP.md) | Dell | - | ➖ untested |
| [Q28SSLBBWE040CGP](./modules/Q28SSLBBWE040CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLBBWE040CGP](./modules/Q28SSLBBWE040CGP.md) | Juniper | 740-173677 (QSFP-100G-ERBD-D) | ➖ untested |
| [Q28SSLBBWE040CGP](./modules/Q28SSLBBWE040CGP.md) | Nokia | - | ➖ untested |
| [Q28SSLBLWE080CGP](./modules/Q28SSLBLWE080CGP.md) | GBC Photonics | Q28SSLBLWE080CGP | ✅ compatible |
| [Q28SSLBLWE080CGP](./modules/Q28SSLBLWE080CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLBLWE080CGP](./modules/Q28SSLBLWE080CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLOBSE0-5CGP](./modules/Q28SSLOBSE0-5CGP.md) | GBC Photonics | Q28SSLOBSE0.5CGP | ✅ compatible |
| [Q28SSLOBSE0-5CGP](./modules/Q28SSLOBSE0-5CGP.md) | Arista | QSFP-100G-DR | ➖ untested |
| [Q28SSLOBSE0-5CGP](./modules/Q28SSLOBSE0-5CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLOBSE0-5CGP](./modules/Q28SSLOBSE0-5CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSLOBSE0-5CGP](./modules/Q28SSLOBSE0-5CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLOBSE0-5CGP](./modules/Q28SSLOBSE0-5CGP.md) | Juniper | 740-088322 (QSFP-100G-DR) | ➖ untested |
| [Q28SSLOBSE0-5CGP](./modules/Q28SSLOBSE0-5CGP.md) | NVIDIA / Mellanox | - | ➖ untested |
| [Q28SSLOBSE002CGP](./modules/Q28SSLOBSE002CGP.md) | GBC Photonics | Q28SSLOBSE002CGP | ✅ compatible |
| [Q28SSLOBSE002CGP](./modules/Q28SSLOBSE002CGP.md) | Arista | QSFP-100G-FR | ➖ untested |
| [Q28SSLOBSE002CGP](./modules/Q28SSLOBSE002CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLOBSE002CGP](./modules/Q28SSLOBSE002CGP.md) | Huawei | - | ➖ untested |
| [Q28SSLOBSE002CGP](./modules/Q28SSLOBSE002CGP.md) | Juniper | - | ➖ untested |
| [Q28SSLOBSE002CGP](./modules/Q28SSLOBSE002CGP.md) | NVIDIA / Mellanox | - | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Ciena | 160-9433-900 | ✅ compatible |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Cisco | QSFP-100G-LR-S | ✅ compatible |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Edgecore | - | ✅ compatible |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Edgecore | ET7402-LR1 | ➖ untested |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Extreme | - | ⚠️ conditional |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | GBC Photonics | Q28SSLOBSE010CGP | ✅ compatible |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Juniper | - | ✅ compatible |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | Nokia | - | ✅ compatible |
| [Q28SSLOBSE010CGP](./modules/Q28SSLOBSE010CGP.md) | NVIDIA / Mellanox | - | ✅ compatible |
| [Q28SSLOCQD002CGE](./modules/Q28SSLOCQD002CGE.md) | Infinera | TOM-100G-Q-CWDM4 | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Alcatel-Lucent | QSFP-100G-CWDM4 (903877-90) | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Arista | QSFP-100G-CWDM4 | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Aruba (HPE) | R0Z30A | ➖ untested |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Aruba (HPE) | ROZ30A | ⚠️ conditional |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Ciena | 160-9403-900 | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Cisco | - | ❌ incompatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Cisco | QSFP-100G-CWDM4-S | ⚠️ conditional |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Dell | QSFP-100G-CWDM4 | ⚠️ conditional |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Edgecore | - | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Extreme | 100G-QSFP28-CWDM4-2KM | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Fortinet | FN-TRAN-QSFP28-CWDM4 | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | GBC Photonics | Q28SSLOCQD002CGP | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | H3C | - | ❌ incompatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Huawei | 02311MNN | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Infinera | TOM-100G-Q-CWDM4 | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Juniper | JNP-QSFP-100G-CWDM (740-061408) | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | MikroTik | Q28+IRDLC2D | ✅ compatible |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | Nokia | - | ⚠️ conditional |
| [Q28SSLOCQD002CGP](./modules/Q28SSLOCQD002CGP.md) | NVIDIA / Mellanox | MMA1L30-CM | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | GBC Photonics | Q28SSLOLQD010CGP | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Arista | QSFP-100G-LR4 | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Ciena | XCVR-Q10V31 | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Cisco | QSFP-100G-LR4-S | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Cisco | QSFP28-100G-LR4 | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Dell | QSFP28-100G-LR4 | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Dell | 407-BCDH | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Dell | 407-BCDH-I | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Edgecore | ET7402-LR4 | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Extreme | 10403 | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Fortinet | FN-TRAN-QSFP28-LR | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Huawei | 02311KNU | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Huawei | 02312BSS | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Huawei | 02312KDM | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Infinera | TOM-100G-Q-LR4 | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | Juniper | 740-073859 (QSFP-100G-LR4-D) | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | MikroTik | Q28+31DLC10D | ➖ untested |
| [Q28SSLOLQD010CGP](./modules/Q28SSLOLQD010CGP.md) | PacketLight | - | ➖ untested |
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
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | GBC Photonics | - | ✅ compatible |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Arista | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Cisco | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Edgecore | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Emerge | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Extreme | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Huawei | 02311KNU | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Huawei | 02312BSS | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Juniper | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Nokia | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | Raisecom | - | ➖ untested |
| [Q28SSLOLQE020CGP](./modules/Q28SSLOLQE020CGP.md) | UfiSpace | - | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | GBC Photonics | Q28SSLOLQD040CGP | ✅ compatible |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Ciena | - | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Cisco | QSFP-100G-ER4L-S | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Cisco | QSFP-100G-ERL-S | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Huawei | 02311YXR | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Juniper | 740-071175 (QSFP-100G-ER4L) | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Juniper | - | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | MikroTik | Q28+31DLC40D | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Nokia | 3FE73402AA | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Nokia | 3HE11239AA | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | UfiSpace | - | ➖ untested |
| [Q28SSLOLQE040CGP](./modules/Q28SSLOLQE040CGP.md) | Viavi | - | ➖ untested |
| [Q28SSLOLQE080CGP](./modules/Q28SSLOLQE080CGP.md) | Ciena | - | ➖ untested |
| [Q28SSLOLQE080CGP](./modules/Q28SSLOLQE080CGP.md) | Cisco | QSFP-100G-ER4L-S | ➖ untested |
| [Q28SSLOLQE080CGP](./modules/Q28SSLOLQE080CGP.md) | Edgecore | ET7402-ER4 | ➖ untested |
| [Q28SSLOLQE080CGP](./modules/Q28SSLOLQE080CGP.md) | Huawei | 02311YXR | ➖ untested |
| [Q28SSLOLQE080CGP](./modules/Q28SSLOLQE080CGP.md) | Juniper | 740-071175 (QSFP-100G-ER4L) | ➖ untested |
| [Q28SSLOLQE080CGP](./modules/Q28SSLOLQE080CGP.md) | Nokia | - | ➖ untested |
| [Q28SSLOLQE080CGP](./modules/Q28SSLOLQE080CGP.md) | UfiSpace | - | ➖ untested |
| [Q28SSLOLQL080CGP](./modules/Q28SSLOLQL080CGP.md) | GBC Photonics | Q28SSLOLQL080CGP | ✅ compatible |
| [Q28SSLOLQL080CGP](./modules/Q28SSLOLQL080CGP.md) | Cisco | - | ➖ untested |
| [Q28SSMOBQD002CGP](./modules/Q28SSMOBQD002CGP.md) | GBC Photonics | - | ➖ untested |
| [QDDSMM85QV010CGP](./modules/QDDSMM85QV010CGP.md) | GBC Photonics | - | ➖ untested |
| [QDDSMM85QV010CGP](./modules/QDDSMM85QV010CGP.md) | Arista | QDD-400G-SR8 | ➖ untested |
| [QDDSMM85QV010CGP](./modules/QDDSMM85QV010CGP.md) | Edgecore | - | ➖ untested |
| [QDDSMM85QV010CGP](./modules/QDDSMM85QV010CGP.md) | Juniper | 740-114928 (QSFP-DD-SR8) | ➖ untested |
| [QDDSSL75TEDSHCGP](./modules/QDDSSL75TEDSHCGP.md) | Cisco | QDD-400G-ZR-S | ➖ untested |
| [QDDSSLOCQE002CGP](./modules/QDDSSLOCQE002CGP.md) | GBC Photonics | QDDSSLOCQE002CGP | ✅ compatible |
| [QDDSSLOCQE002CGP](./modules/QDDSSLOCQE002CGP.md) | Ciena | 160-9600-900 | ➖ untested |
| [QDDSSLOCQE002CGP](./modules/QDDSSLOCQE002CGP.md) | Cisco | QDD-400G-FR4-S | ➖ untested |
| [QDDSSLOCQE002CGP](./modules/QDDSSLOCQE002CGP.md) | Huawei | - | ➖ untested |
| [QDDSSLOCQE002CGP](./modules/QDDSSLOCQE002CGP.md) | Infinera | ZXS-QDF4ZZZZ-00 | ➖ untested |
| [QDDSSLOCQE002CGP](./modules/QDDSSLOCQE002CGP.md) | Juniper | 740-085349 (QDD-400G-FR4) | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | GBC Photonics | QDDSSLOCQE010CGP | ✅ compatible |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | Arista | QDD-400G-LR4 | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | Ciena | - | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | Cisco | - | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | Huawei | - | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | Infinera | ZXS-QDL4ZZZZ-00 | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | Juniper | 740-096176 (QDD-400G-LR4-10) | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | UfiSpace | - | ➖ untested |
| [QDDSSLOCQE010CGP](./modules/QDDSSLOCQE010CGP.md) | Viavi | - | ➖ untested |
| [QDDSSLOLOE010CGP](./modules/QDDSSLOLOE010CGP.md) | Juniper | 740-082823 (QDD-400G-LR) | ➖ untested |
| [QDDSSLOLOE010CGP](./modules/QDDSSLOLOE010CGP.md) | UfiSpace | - | ➖ untested |
| [QDDSSLOLOE040CGP](./modules/QDDSSLOLOE040CGP.md) | Edgecore | - | ➖ untested |
| [QDDSSLOLOE040CGP](./modules/QDDSSLOLOE040CGP.md) | Juniper | - | ➖ untested |
| [QDDSSLOLOE040CGP](./modules/QDDSSLOLOE040CGP.md) | Nokia | - | ➖ untested |
| [QDDSSLOLOE040CGP](./modules/QDDSSLOLOE040CGP.md) | UfiSpace | - | ➖ untested |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Cisco | - | ✅ compatible |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Edgecore | - | ✅ compatible |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | GBC Photonics | QDDSSMOBQE0.5CGP | ✅ compatible |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Infinera | ZXS-QDD4ZZZZ-00 | ⚠️ conditional |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | Juniper | 740-085351 (QDD-400G-DR4) | ✅ compatible |
| [QDDSSMOBQE0-5CGP](./modules/QDDSSMOBQE0-5CGP.md) | UfiSpace | - | ✅ compatible |

## Host models with matching ports

Models whose device-type definition lists 100gbase-x-qsfp28 / 400gbase-x-qsfpdd ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Host vendor | Form factor | Models | Ports | Test records |
|---|---|---|---|---|
| [Alcatel-Lucent](./hosts/alcatel-lucent.md) | QSFP28 | 2 | 8 | 0 |
| [Arista](./hosts/arista-qsfpdd.md) | QSFP-DD | 35 | 546 | 2 |
| [Arista](./hosts/arista.md) | QSFP28 | 143 | 2963 | 2 |
| [Ciena](./hosts/ciena-qsfpdd.md) | QSFP-DD | 8 | 94 | 2 |
| [Ciena](./hosts/ciena.md) | QSFP28 | 7 | 70 | 2 |
| [Cisco](./hosts/cisco-qsfpdd.md) | QSFP-DD | 18 | 337 | 1 |
| [Cisco](./hosts/cisco.md) | QSFP28 | 54 | 814 | 1 |
| [Dell](./hosts/dell.md) | QSFP28 | 11 | 99 | 0 |
| [Edgecore](./hosts/edgecore.md) | QSFP28 | 8 | 82 | 0 |
| [Extreme Networks](./hosts/extreme.md) | QSFP28 | 34 | 336 | 1 |
| [Fortinet](./hosts/fortinet-qsfpdd.md) | QSFP-DD | 3 | 8 | 0 |
| [Fortinet](./hosts/fortinet.md) | QSFP28 | 15 | 126 | 0 |
| [HPE / Aruba](./hosts/hpe-aruba.md) | QSFP28 | 22 | 174 | 0 |
| [Huawei](./hosts/huawei.md) | QSFP28 | 20 | 192 | 1 |
| [Infinera](./hosts/infinera.md) | QSFP28 | 1 | 12 | 2 |
| [Juniper](./hosts/juniper-qsfpdd.md) | QSFP-DD | 32 | 764 | 0 |
| [Juniper](./hosts/juniper.md) | QSFP28 | 86 | 1826 | 0 |
| [MikroTik](./hosts/mikrotik.md) | QSFP28 | 6 | 28 | 0 |
| [Nokia](./hosts/nokia-qsfpdd.md) | QSFP-DD | 11 | 416 | 2 |
| [Nokia](./hosts/nokia.md) | QSFP28 | 8 | 246 | 2 |
| [NVIDIA / Mellanox](./hosts/nvidia-mellanox-qsfpdd.md) | QSFP-DD | 1 | 32 | 0 |
| [NVIDIA / Mellanox](./hosts/nvidia-mellanox.md) | QSFP28 | 10 | 248 | 0 |
| [Palo Alto Networks](./hosts/palo-alto-qsfpdd.md) | QSFP-DD | 1 | 6 | 0 |
| [Palo Alto Networks](./hosts/palo-alto.md) | QSFP28 | 19 | 86 | 0 |
| [UfiSpace](./hosts/ufispace-qsfpdd.md) | QSFP-DD | 1 | 2 | 0 |
| [UfiSpace](./hosts/ufispace.md) | QSFP28 | 4 | 67 | 0 |
