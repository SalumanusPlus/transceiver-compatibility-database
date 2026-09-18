# Nokia - Modele hostów z pasującymi portami (QSFP-DD)

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Źródło: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `400gbase-x-qsfpdd`, imported 2026-09-09. Models whose device-type definition lists at least one 400GBASE-X QSFP-DD interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodowanie

| Moduł | Status | Numer części OEM |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nietestowany | 3HE10550AA (nietestowany) |
| [Q28DSLOLQE080CGP](../modules/Q28DSLOLQE080CGP.md) | ➖ nietestowany | 1AB474800044 (nietestowany) |
| [Q28SML85QV010CGP](../modules/Q28SML85QV010CGP.md) | ✅ kompatybilny | 3HE10551AA (kompatybilny) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatybilny | 1AB474800004 (kompatybilny) |
| [Q28SSLABWE040CGP](../modules/Q28SSLABWE040CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLBBWE040CGP](../modules/Q28SSLBBWE040CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOBSE010CGP](../modules/Q28SSLOBSE010CGP.md) | ✅ kompatybilny | - (kompatybilny) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ⚠️ warunkowo | - (warunkowo) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatybilny | 3HE10550AA (kompatybilny), 3AL82074AA (kompatybilny), 3FE73400AA (kompatybilny) |
| [Q28SSLOLQE020CGP](../modules/Q28SSLOLQE020CGP.md) | ➖ nietestowany | - (nietestowany) |
| [Q28SSLOLQE040CGP](../modules/Q28SSLOLQE040CGP.md) | ➖ nietestowany | 3FE73402AA (nietestowany), 3HE11239AA (nietestowany) |
| [Q28SSLOLQE080CGP](../modules/Q28SSLOLQE080CGP.md) | ➖ nietestowany | - (nietestowany) |
| [QDDSSLOLOE040CGP](../modules/QDDSSLOLOE040CGP.md) | ➖ nietestowany | - (nietestowany) |

## Rekordy testów

| Test | Moduł | Firmware | Kodowanie | Wynik | DDM | Data | Źródło |
|---|---|---|---|---|---|---|---|
| [T-2022-09-00-0010](../../../data/tests/2022/09/T-2022-09-00-0010.json) | Q28SSLOCQD002CGP | n/r | nokia | ⚠️ częściowo | n/r | 2022-09 | field-report (reviewed) |
| [T-2025-00-00-0005](../../../data/tests/2025/T-2025-00-00-0005.json) | Q28SSLOLQE010CGP | n/r | nokia | ✅ pass | n/r | 2025 | field-report (reviewed) |

## Modele (11)

| Model | Numer części | Porty | Karta katalogowa | Źródło |
|---|---|---|---|---|
| 7220 IXR-D4 28*100GE | 3HE19309AA | 8 | - | [device-types/Nokia/7220-IXR-D4-28-100GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-D4-28-100GE.yaml) |
| 7220 IXR-D5 32*400GE | 3HE19313AA | 32 | - | [device-types/Nokia/7220-IXR-D5-32-400GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-D5-32-400GE.yaml) |
| 7220 IXR-H3 32QSFPDD 2SFP+ | 3HE16425AA | 32 | - | [device-types/Nokia/7220-IXR-H3-32QSFPDD-2SFPP.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-H3-32QSFPDD-2SFPP.yaml) |
| 7220 IXR-H4 64QSFPDD 2SFP+ | 3HE17750AA | 32 | - | [device-types/Nokia/7220-IXR-H4-64QSFPDD-2SFPP.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7220-IXR-H4-64QSFPDD-2SFPP.yaml) |
| 7750 SR-1-24D 24QSFPDD-400ge | 3HE17764AA | 24 | [Karta katalogowa](https://www.nokia.com/asset/164728/) | [device-types/Nokia/7750-SR-1-24D-24QSFPDD-400GE.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7750-SR-1-24D-24QSFPDD-400GE.yaml) |
| 7750 SR-1-48D (CR 2800G+) | 3HE16460AA | 48 | [Karta katalogowa](https://www.nokia.com/asset/164728/) | [device-types/Nokia/7750-SR-1-48D-cr-2800g-plus.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7750-SR-1-48D-cr-2800g-plus.yaml) |
| 7750 SR-1-48D (ER 2800G+) | 3HE16460BA | 48 | [Karta katalogowa](https://www.nokia.com/asset/164728/) | [device-types/Nokia/7750-SR-1-48D-er-2800g-plus.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7750-SR-1-48D-er-2800g-plus.yaml) |
| 7750 SR-1-48D (HE 2800G+) | 3HE16460CA | 48 | [Karta katalogowa](https://www.nokia.com/asset/164728/) | [device-types/Nokia/7750-SR-1-48D-he-2800g-plus.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7750-SR-1-48D-he-2800g-plus.yaml) |
| 7750 SR-1x-48D (CR 4800g) | 3HE17762AA | 48 | [Karta katalogowa](https://www.nokia.com/asset/164728/) | [device-types/Nokia/7750-SR-1x-48D-cr-4800g.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7750-SR-1x-48D-cr-4800g.yaml) |
| 7750 SR-1x-48D (ER 4800G) | 3HE17762BA | 48 | [Karta katalogowa](https://www.nokia.com/asset/164728/) | [device-types/Nokia/7750-SR-1x-48D-er-4800g.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7750-SR-1x-48D-er-4800g.yaml) |
| 7750 SR-1x-48D (HE 4800G) | 3HE17762CA | 48 | [Karta katalogowa](https://www.nokia.com/asset/164728/) | [device-types/Nokia/7750-SR-1x-48D-he-4800g.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Nokia/7750-SR-1x-48D-he-4800g.yaml) |
