# Q28SSLOBSE002CGP - GBC Photonics QSFP28 100G-FR

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 SINGLE LAMBDA FR1 1310 nm 2km LC SINGLE RATE 100GbE Single Mode EML

- Quelle: [`data/modules/Q28SSLOBSE002CGP.json`](../../../data/modules/Q28SSLOBSE002CGP.json)
- Datenblatt: [v.201223.01E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-single-lambda-fr1-1310nm-2km-2523-100000-22982-2.pdf) (retrieved 2026-09-18)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/1645-qsfp28-fr1.html

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / 100G Lambda MSA, 100G-FR specification; QSFP28 MSA |
| Standard | 100G-FR |
| Lanes x rate | 1 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / not stated |
| Fiber / reach | SMF / SMF 2000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.0 W |
| Wavelength lane1 | min 1304.5, typ 1310, max 1317.5 nm |
| TX signaling_speed_gbd_typ | 53.125 |
| TX modulation_format | PAM4 |
| TX center_wavelength_nm | min 1304.5, typ 1310, max 1317.5 |
| TX smsr_db_min | 30 |
| TX extinction_ratio_db_min | 3.5 |
| TX oma_dbm | min -0.2, max 4.2 |
| TX avg_launch_power_dbm | min -2.4, max 4 |
| TX oma_outer_minus_tdecq_dbm_min_er_ge_4_5 | -1.6 |
| TX oma_outer_minus_tdecq_dbm_min_er_lt_4_5 | -1.5 |
| TX oma_outer_minus_tdecq_note | Two limits, selected by the transmitter's extinction ratio: -1.6 dBm when ER is 4.5 dB or better (note 2), -1.5 dBm when it is below (note 3). The datasheet's own ER minimum is 3.5 dB, so a compliant module can fall in either case. |
| TX tdecq_db_max | 3.4 |
| TX optical_return_loss_tolerance_db_max | 17.1 |
| TX note | Datasheet note 1: the minimum average launch power is informative and not the principal indicator of signal strength — a transmitter below it cannot be compliant, but being above it does not make one compliant. Note 4 reads "Transmitter reflectance is defined looking into the transmitter" and is attached to the optical return loss tolerance row, with no transmitter reflectance row in the table. The same orphaned note as on the 10 km sibling, in the same place. This sheet gives no transmit-off power and no reflectance row, both of which the 10 km sheet carries. |
| RX signaling_speed_gbd_typ | 53.125 |
| RX center_wavelength_nm | min 1304.5, typ 1310, max 1317.5 |
| RX damage_threshold_dbm_min | 5.5 |
| RX receive_power_oma_outer_dbm_max | 4.7 |
| RX avg_receive_power_dbm | min -6.4, max 4.5 |
| RX sensitivity_oma_outer_dbm_max | -4.5 |
| RX reflectance_db_max | -26 |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -15 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | Datasheet note 5: sensitivity is specified at 2.4 x 10^-4 BER, pre-FEC. No stressed receiver sensitivity is given, as on the 10 km sibling, so no stressed budget can be derived. The 4x100G-FR1 breakout in this dataset does publish one, at -2.5 dBm OMAouter. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 4.3 | tx.oma_dbm.min - rx.sensitivity_oma_outer_dbm_max = -0.2 - (-4.5) |
| tdecq_adjusted_budget_db | 2.9 | tx.oma_outer_minus_tdecq_dbm_min_er_ge_4_5 - rx.sensitivity_oma_outer_dbm_max = -1.6 - (-4.5). For a transmitter with ER below 4.5 dB the figure is 3.0 dB, from -1.5. |
| msa_channel_insertion_loss_db |  | The 100G Lambda MSA 100G-FR specification states the channel insertion loss allowance. No copy of the MSA document is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so every host row is status=untested. Six entries, one of which carries a real OEM part number — Arista QSFP-100G-FR. Worth comparing with the two siblings: the 10 km part Q28SSLOBSE010CGP is covered by the register and its rows are graded from it, so it is better evidenced than this; the 500 m part Q28SSLOBSE0-5CGP has a published list like this one, with seven entries including Edgecore and two real part numbers. This list has no Edgecore row where the 500 m list does, and no Ciena row where the 10 km register does. The three lists are not the same and none of them should be read across to another. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | Q28SSLOBSE002CGP | ✅ kompatibel | Native coding, factory default. This row carries the module's own part number. |
| Arista | QSFP-100G-FR | ➖ nicht getestet | A real Arista part number, not a generic port description. The same part number appears in the OEM class file for the 10 km LR1 module as a variant explicitly marked 'not LR' — this is the module it actually corresponds to. |
| Cisco | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Cisco part number, although Cisco does sell QSFP-100G-FR and QSFP-100G-FR-S for this interface. |
| Huawei | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Huawei part number. |
| Juniper | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Juniper part number, although Juniper does sell QSFP-100G-FR for this interface. |
| NVIDIA / Mellanox | - | ➖ nicht getestet | The page writes MELLANOX with no bracketed port description, where the other N/A rows carry one — the same shape as on the 500 m sibling's page. Recorded under the dataset's canonical vendor name. |

## OEM-Teilenummern: 100G-FR QSFP28

OEM part numbers marketed for single-wavelength 100G over 2 km SMF (1310 nm, 53.125 GBd PAM4, LC duplex, host FEC required). Three names for one interface: the 100G Lambda MSA calls it 100G-FR, IEEE 802.3cu Clause 140 calls it 100GBASE-FR1, and GBC Photonics writes FR1 in the product description — none of the vendors below writes a digit. relation=equivalent means the same single-wavelength 2 km link. Only the Arista row carries a coding_status: it is the only vendor the published list names with a part number, and it is untested. The others are part numbers for the same interface with no coding recorded against this module, so coding_status is null rather than guessed. Do not confuse these with the neighbouring reach classes, which are separate part numbers on the same wavelength and modulation: 100GBASE-DR at 500 m is data/oem-modules/100g-dr1-qsfp28.json and 100G-LR1 at 10 km is data/oem-modules/100g-lr1-qsfp28.json. All three GBC parts behind those classes differ only in the distance field of the part number.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Arista | QSFP-100G-FR | gleichwertig | ➖ nicht getestet | - | Named on the published list with this part number. No register row, no lab or field confirmation. |
| Cisco | QSFP-100G-FR | gleichwertig | · keine Kodierung im Register | - | The published list carries Cisco as a generic 100G QSFP28 port with no part number, so no coding is recorded against this one. |
| Cisco | QSFP-100G-FR-S | gleichwertig | · keine Kodierung im Register | - | The published list carries Cisco as a generic 100G QSFP28 port with no part number, so no coding is recorded against this one. |
| Juniper | QSFP-100G-FR | gleichwertig | · keine Kodierung im Register | - | The published list carries Juniper as a generic 100G QSFP28 port with no part number, so no coding is recorded against this one. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nicht getestet | 143 | 2963 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ➖ nicht getestet | 10 | 248 | - |

## Testprotokolle

-
