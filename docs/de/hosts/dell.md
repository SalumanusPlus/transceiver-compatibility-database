# Dell - Host-Modelle mit passenden Ports (QSFP28)

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

Quelle: [netbox-devicetype-library](https://github.com/netbox-community/devicetype-library), port type `100gbase-x-qsfp28`, imported 2026-09-09. Models whose device-type definition lists at least one 100GBASE-X QSFP28 interface. Community-maintained library; port counts and part numbers are as published there. Rows with origin=manual-entry were added from the vendor datasheet (a product family, port count summed across the family) and have no YAML reference. Presence here is not a test result.

## Kodierung

| Modul | Status | OEM-Teilenummer |
|---|---|---|
| [Q28DSLOLQE010CGP](../modules/Q28DSLOLQE010CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SMM85QV010CGP](../modules/Q28SMM85QV010CGP.md) | ✅ kompatibel | - (inkompatibel), QSFP28-100G-SR4 (kompatibel) |
| [Q28SSLABWE020CGP](../modules/Q28SSLABWE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLABWE040CGP](../modules/Q28SSLABWE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBBWE020CGP](../modules/Q28SSLBBWE020CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLBBWE040CGP](../modules/Q28SSLBBWE040CGP.md) | ➖ nicht getestet | - (nicht getestet) |
| [Q28SSLOCQD002CGP](../modules/Q28SSLOCQD002CGP.md) | ⚠️ bedingt kompatibel | QSFP-100G-CWDM4 (bedingt kompatibel) |
| [Q28SSLOLQD010CGP](../modules/Q28SSLOLQD010CGP.md) | ➖ nicht getestet | QSFP28-100G-LR4 (nicht getestet), 407-BCDH (nicht getestet), 407-BCDH-I (nicht getestet) |
| [Q28SSLOLQE010CGP](../modules/Q28SSLOLQE010CGP.md) | ✅ kompatibel | 407-BCDH (kompatibel), 407-BCDH-I (kompatibel), QSFP28-100G-LR4 (nicht getestet) |

## Testprotokolle

No test record on this vendor's equipment yet.

## Modelle (11)

| Modell | Teilenummer | Ports | Datenblatt | Quelle |
|---|---|---|---|---|
| PowerScale F710 | - | 4 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerScale-F710.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerScale-F710.yaml) |
| PowerSwitch N3248P-ON | N3248P-ON | 2 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-N3248P-ON.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-N3248P-ON.yaml) |
| PowerSwitch N3248TE-ON | - | 2 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-N3248TE-ON.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-N3248TE-ON.yaml) |
| PowerSwitch S4112F-ON | S4112F-ON | 3 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-S4112F-on.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-S4112F-on.yaml) |
| PowerSwitch S4128F-ON | S4128F-ON | 2 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-S4128F-ON.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-S4128F-ON.yaml) |
| PowerSwitch S4148F-ON | S4148F-ON | 6 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-s4148f-on.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-s4148f-on.yaml) |
| PowerSwitch S4148T-ON | S4148T-ON | 4 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-S4148T-on.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-S4148T-on.yaml) |
| PowerSwitch S5224F-ON | - | 4 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-s5224f-on.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-s5224f-on.yaml) |
| PowerSwitch S5232F-ON | - | 32 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-s5232f-on.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-s5232f-on.yaml) |
| PowerSwitch S5248F-ON | - | 8 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-s5248f-on.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-s5248f-on.yaml) |
| PowerSwitch Z9100-ON | Z9100-ON | 32 | [Datenblatt](https://www.delltechnologies.com/asset/en-us/products/networking/technical-support/dell_emc_networking-s5200_on_spec_sheet.pdf) | [device-types/Dell/PowerSwitch-Z9100-on.yaml](https://github.com/netbox-community/devicetype-library/blob/master/device-types/Dell/PowerSwitch-Z9100-on.yaml) |
