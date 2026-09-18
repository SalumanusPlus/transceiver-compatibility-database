# Cisco - Modele hostów z pasującymi portami (QSFP-DD)

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Źródło: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `400gbase-x-qsfpdd`, imported 2026-09-09. Models whose device-type definition lists at least one 400GBASE-X QSFP-DD interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodowanie

| Moduł | Status | Numer części OEM |
|---|---|---|
| [Q28DML85DV010CGP](../modules/Q28DML85DV010CGP.md) | ➖ nietestowany | QSFP-40/100-SRBD (nietestowany) |
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nietestowany | QSFP-100G-LR4-S (nietestowany) |
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ✅ kompatybilny | - (kompatybilny) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatybilny | QSFP-100G-SM-SR (nietestowany), QSFP-100G-SR4-S (kompatybilny) |
| [Q28SSL071E025CGP](../modules/Q28SSL071E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL075E025CGP](../modules/Q28SSL075E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL081E025CGP](../modules/Q28SSL081E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL083E025CGP](../modules/Q28SSL083E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL085E025CGP](../modules/Q28SSL085E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL091E025CGP](../modules/Q28SSL091E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL093E025CGP](../modules/Q28SSL093E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL095E025CGP](../modules/Q28SSL095E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL101E025CGP](../modules/Q28SSL101E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSL105E025CGP](../modules/Q28SSL105E025CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLABWE010CGP](../modules/Q28SSLABWE010CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLABWE020CGP](../modules/Q28SSLABWE020CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLALWE080CGP](../modules/Q28SSLALWE080CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLBBWE010CGP](../modules/Q28SSLBBWE010CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLBBWE020CGP](../modules/Q28SSLBBWE020CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLBLWE080CGP](../modules/Q28SSLBLWE080CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOBSE0-5CGP](../modules/Q28SSLOBSE0-5CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOBSE002CGP](../modules/Q28SSLOBSE002CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOBSE010CGP](../modules/Q28SSLOBSE010CGP.md) | ✅ kompatybilny | QSFP-100G-LR-S (kompatybilny) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ⚠️ warunkowo | - (niekompatybilny), QSFP-100G-CWDM4-S (warunkowo) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nietestowany | QSFP-100G-LR4-S (nietestowany), QSFP28-100G-LR4 (nietestowany) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatybilny | QSFP-100G-LR4-S (kompatybilny) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nietestowany | QSFP-100G-ER4L-S (nietestowany), QSFP-100G-ERL-S (nietestowany) |
| [Q28SSLOLQE080CGP](../modules/Q28SSLOLQE080CGP.md) | ➖ nietestowany | QSFP-100G-ER4L-S (nietestowany) |
| [Q28SSLOLQL080CGP](../modules/Q28SSLOLQL080CGP.md) | ➖ nietestowany | - (nietestowany) |
| [QDDSSL75TEDSHCGP](../modules/QDDSSL75TEDSHCGP.md) | ➖ nietestowany | QDD-400G-ZR-S (nietestowany) |
| [QDDSSLOCQE002CGP](../modules/QDDSSLOCQE002CGP.md) | ➖ nietestowany | QDD-400G-FR4-S (nietestowany) |
| [QDDSSLOCQE010CGP](../modules/QDDSSLOCQE010CGP.md) | ➖ nietestowany | - (nietestowany) |
| [QDDSSMOBQE0-5CGP](../modules/QDDSSMOBQE0-5CGP.md) | ✅ kompatybilny | - (kompatybilny) |

## Rekordy testów

| Test | Moduł | Firmware | Kodowanie | Wynik | DDM | Data | Źródło |
|---|---|---|---|---|---|---|---|
| [T-2022-10-00-0011](../../../data/tests/2022/10/T-2022-10-00-0011.json) | QDDSSMOBQE0-5CGP | n/r | cisco | ✅ pass | n/r | 2022-10 | field-report (reviewed) |

## Modele (18)

| Model | Numer części | Porty | Karta katalogowa | Źródło |
|---|---|---|---|---|
| 8201-24H8FH | 8201-24H8FH | 8 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/routers/8000-series-routers/8200-series-routers-ds.html) | [device-types/Cisco/8201-24H8FH.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/8201-24H8FH.yaml) |
| 8201-32FH | 8201-32FH | 32 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/routers/8000-series-routers/8200-series-routers-ds.html) | [device-types/Cisco/8201-32FH.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/8201-32FH.yaml) |
| 8202-32FH-M | 8202-32FH-M | 32 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/routers/8000-series-routers/8200-series-routers-ds.html) | [device-types/Cisco/8202-32FH-M.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/8202-32FH-M.yaml) |
| 8212-48FH-M | 8212-48FH-M | 48 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/routers/8000-series-routers/8200-series-routers-ds.html) | [device-types/Cisco/8212-48FH-M.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/8212-48FH-M.yaml) |
| ASR-9902 | ASR-9902 | 2 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/routers/asr-9000-series-aggregation-services-routers/datasheet-c78-744663.html) | [device-types/Cisco/ASR-9902.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/ASR-9902.yaml) |
| Catalyst 9500 Series | - | 12 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9500-series-switches/nb-06-cat9500-ser-data-sheet-cte-en.html) | manual entry (vendor datasheet) |
| Catalyst 9500X-28C8D | C9500X-28C8D | 8 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9500-series-switches/nb-06-cat9500-ser-data-sheet-cte-en.html) | [device-types/Cisco/C9500X-28C8D.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/C9500X-28C8D.yaml) |
| Catalyst 9500X-60L4D | - | 4 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/collateral/switches/catalyst-9500-series-switches/nb-06-cat9500-ser-data-sheet-cte-en.html) | [device-types/Cisco/Catalyst-9500X-60L4D.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/Catalyst-9500X-60L4D.yaml) |
| Catalyst C9550-24L4CD | C9550-24L4CD | 4 | - | [device-types/Cisco/C9550-24L4CD.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/C9550-24L4CD.yaml) |
| Catalyst C9550-48L4CD | C9550-48L4CD | 4 | - | [device-types/Cisco/C9550-48L4CD.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/C9550-48L4CD.yaml) |
| Catalyst C9550-96L4D | C9550-96L4D | 4 | - | [device-types/Cisco/C9550-96L4D.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/C9550-96L4D.yaml) |
| NCS-57B1-5DSE-SYS | NCS-57B1-5DSE-SYS | 5 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/routers/network-convergence-system-5700-series/datasheet-listing.html) | [device-types/Cisco/NCS-57B1-5DSE-SYS.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/NCS-57B1-5DSE-SYS.yaml) |
| NCS-57B1-6D24-SYS | NCS-57B1-6D24-SYS | 6 | [Karta katalogowa](https://www.cisco.com/c/en/us/products/routers/network-convergence-system-5700-series/datasheet-listing.html) | [device-types/Cisco/NCS-57B1-6D24-SYS.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/NCS-57B1-6D24-SYS.yaml) |
| Nexus 9316D-GX | N9K-C9316D-GX | 16 | - | [device-types/Cisco/N9K-C9316D-GX.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/N9K-C9316D-GX.yaml) |
| Nexus 9332D-GX2B | N9K-C9332D-GX2B | 32 | - | [device-types/Cisco/N9K-C9332D-GX2B.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/N9K-C9332D-GX2B.yaml) |
| Nexus 9348D-GX2A | N9K-C9348D-GX2A | 48 | - | [device-types/Cisco/N9K-C9348D-GX2A.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/N9K-C9348D-GX2A.yaml) |
| Nexus 93600CD-GX | N9K-C93600CD-GX | 8 | - | [device-types/Cisco/N9K-C93600CD-GX.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/N9K-C93600CD-GX.yaml) |
| Nexus 9364D-GX2A | N9K-C9364D-GX2A | 64 | - | [device-types/Cisco/N9K-C9364D-GX2A.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Cisco/N9K-C9364D-GX2A.yaml) |
