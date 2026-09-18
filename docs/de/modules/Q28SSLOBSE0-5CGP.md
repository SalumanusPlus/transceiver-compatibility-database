# Q28SSLOBSE0-5CGP - GBC Photonics QSFP28 100GBASE-DR

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 SINGLE LAMBDA DR1 1310nm 500m LC SINGLE RATE 100GbE Single Mode EML

- Quelle: [`data/modules/Q28SSLOBSE0-5CGP.json`](../../../data/modules/Q28SSLOBSE0-5CGP.json)
- Datenblatt: [v.210907.02E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-single-lambda-dr1-1310nm-500m-3538-100000-23116.pdf) (retrieved 2026-09-18)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100GBASE-DR (IEEE 802.3cd (100GBASE-DR)) |
| Lanes x rate | 1 x 100.0 Gb/s (PAM4) |
| Transmitter / receiver | EML / not stated |
| Fiber / reach | SMF / SMF 500 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.0 W |
| Wavelength lane1 | typ 1310 nm |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| avg_power_link_budget_db |  | No launch power and no sensitivity on the datasheet. |
| oma_link_budget_db |  | No OMA figures on the datasheet. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so every host row is status=untested. Seven entries. Two carry real OEM part numbers — Arista and Juniper — which is unusual for a published list in this dataset and the reason an OEM class file exists for this interface. The 10 km sibling Q28SSLOBSE010CGP is covered by the register instead and its rows are graded from it; the two must not be read as equally evidenced. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | Q28SSLOBSE0.5CGP | ✅ kompatibel | Native coding, factory default. Printed with the full stop, as on the datasheet; the record id spells it with a hyphen. |
| Arista | QSFP-100G-DR | ➖ nicht getestet | A real Arista part number, not a generic port description. The same part number appears in the OEM class file for the 10 km LR1 module as a variant explicitly marked 'not LR' — this is the module it actually corresponds to. |
| Cisco | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Cisco part number, although Cisco does sell QSFP-100G-DR and QSFP-100G-DR-S for this interface. |
| Edgecore | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Edgecore part number. |
| Huawei | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Huawei part number, although Huawei does sell QSFP28-100G-DR for this interface. |
| Juniper | 740-088322 (QSFP-100G-DR) | ➖ nicht getestet | The page gives both of Juniper's identifiers: 740-088322 is the orderable part number and QSFP-100G-DR the marketing name. Recorded together, as the validator indexes the part number before the parenthesis. |
| NVIDIA / Mellanox | - | ➖ nicht getestet | The page writes MELLANOX with no bracketed port description, where the other N/A rows carry one. Recorded under the dataset's canonical vendor name. |

## OEM-Teilenummern: 100GBASE-DR QSFP28

OEM part numbers marketed for single-wavelength 100G over 500 m SMF (1310 nm PAM4, LC duplex, host RS-FEC required). Three names are in circulation for one interface: IEEE 802.3cd Clause 140 calls it 100GBASE-DR, the 100G Lambda MSA calls it 100G-DR, and GBC Photonics writes DR1 in the product description — none of the vendors below writes a digit. relation=equivalent means the same single-wavelength 500 m link. Only two rows carry coding_status: Arista and Juniper are the only vendors the published list names with a part number, and both are untested. The other rows are part numbers for the same interface with no coding recorded for this module, and coding_status is null rather than guessed. Do not confuse these parts with 100GBASE-FR / 100G-FR (2 km) or 100G-LR1 (10 km): all three are single-wavelength 1310 nm PAM4 and all three are separate reach classes with separate part numbers. The 2 km class is data/oem-modules/100g-fr1-qsfp28.json and the 10 km class is data/oem-modules/100g-lr1-qsfp28.json, which lists these same DR part numbers as variants. The three GBC parts behind the three classes differ only in the distance field of the part number: 0.5, 002, 010.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Arista | QSFP-100G-DR | gleichwertig | ➖ nicht getestet | - | Named on the published list with this part number. No register row, no lab or field confirmation. |
| Cisco | QSFP-100G-DR | gleichwertig | · keine Kodierung im Register | - | The published list carries Cisco as a generic 100G QSFP28 port with no part number, so no coding is recorded against this one. |
| Cisco | QSFP-100G-DR-S | gleichwertig | · keine Kodierung im Register | - | The published list carries Cisco as a generic 100G QSFP28 port with no part number, so no coding is recorded against this one. |
| Huawei | QSFP28-100G-DR | gleichwertig | · keine Kodierung im Register | - | The published list carries Huawei as a generic 100G QSFP28 port with no part number, so no coding is recorded against this one. |
| Juniper | 740-088322 | gleichwertig | ➖ nicht getestet | - | Juniper's orderable part number for QSFP-100G-DR; the product page gives both forms.; Named on the published list with this part number. No register row, no lab or field confirmation. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nicht getestet | 143 | 2963 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Edgecore](../hosts/edgecore.md) | ➖ nicht getestet | 8 | 82 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ➖ nicht getestet | 10 | 248 | - |

## Testprotokolle

-
