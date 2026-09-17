# Q28SML85QV010CGP - GBC Photonics QSFP28 100G-SWDM4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 SWDM4 850nm 100m LC SINGLE RATE 100GbE Multi Mode VCSEL+PIN

- Quelle: [`data/modules/Q28SML85QV010CGP.json`](../../../data/modules/Q28SML85QV010CGP.json)
- Datenblatt: [v.220809.02F](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-swdm4-850nm-100m-lc-single-ra-13928-100001-33352.pdf) (retrieved 2026-09-17)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 form factor; CAUI-4 electrical interface |
| Standard | 100G-SWDM4 |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | VCSEL array / PIN photodetector array |
| Fiber / reach | MMF (OM3, OM4, OM5) / OM3 75 m, OM4 100 m, OM5 150 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 3.5 W |
| Wavelength lane1 | 850 nm |
| Wavelength lane2 | 880 nm |
| Wavelength lane3 | 910 nm |
| Wavelength lane4 | 940 nm |
| TX lane_wavelengths_nm | lane1 850, lane2 880, lane3 910, lane4 940 |
| TX rms_spectral_width_nm | lane1 0.59, lane2 0.59, lane3 0.59, lane4 0.59 |
| TX oma_min_at_max_tdec_dbm | lane1 -3.0, lane2 -3.0, lane3 -3.0, lane4 -2.9 |
| TX tdec_om3_db | lane1 3.3, lane2 3.5, lane3 3.7, lane4 4.2 |
| TX oma_minus_tdec_dbm | lane1 -6.3, lane2 -6.5, lane3 -6.7, lane4 -7.1 |
| TX oma_min_dbm | lane1 -5.5, lane2 -5.5, lane3 -5.5, lane4 -5.5 |
| TX rin_db_hz_max | -130 |
| TX rin_note | Datasheet note 2: informative, the link is controlled by TDEC. |
| TX extinction_ratio_db_min | 2 |
| TX optical_return_loss_tolerance_db | 12 |
| TX avg_launch_power_off_transmitter_dbm | -30 |
| TX eye_mask | X1 0.3, X2 0.38, X3 0.45, Y1 0.35, Y2 0.41, Y3 0.5 |
| TX eye_mask_note | Datasheet note 3: hit ratio 1.5 x 10^-3 hits/sample. |
| TX note | TDEC rises with wavelength, from 3.3 dB on the 850 nm lane to 4.2 dB on the 940 nm lane, so the four lanes are not interchangeable in a budget calculation. |
| RX lane_wavelengths_nm | lane1 850, lane2 880, lane3 910, lane4 940 |
| RX damage_threshold_dbm | lane1 3.8, lane2 3.8, lane3 3.8, lane4 3.8 |
| RX avg_receive_power_min_dbm | lane1 -9.5, lane2 -9.4, lane3 -9.4, lane4 -9.4 |
| RX avg_receive_power_max_dbm | lane1 3.4, lane2 3.4, lane3 3.4, lane4 3.4 |
| RX reflectance_db_max | -12 |
| RX stressed_sensitivity_oma_dbm | lane1 -5.2, lane2 -5.2, lane3 -5.2, lane4 -5.2 |
| RX back_to_back_sensitivity_oma_dbm | lane1 -8.2, lane2 -8.4, lane3 -8.6, lane4 -8.8 |
| RX stressed_conditions | stressed_eye_closure_db {'lane1': 3.3, 'lane2': 3.5, 'lane3': 3.7, 'lane4': 4.2}, j2_jitter_ui 0.39, j4_jitter_ui 0.53, eye_mask {'X1': 0.28, 'X2': 0.5, 'X3': 0.5, 'Y1': 0.33, 'Y2': 0.33, 'Y3': 0.4}, eye_mask_note Datasheet note 7: hit ratio 5 x 10^-5 hits/sample. |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -11 |
| RX los_hysteresis_db | 0.5 |
| RX los_note | Datasheet note 8: DC values. |
| RX note | Datasheet note 5: the stressed sensitivity assumes 5 x 10^-5 BER, pre-FEC. Note 6: the back-to-back sensitivity is informative and assumes the same pre-FEC BER, so it is not a design limit. The datasheet heads this block 'Transmitter'; note 4 makes clear it describes the receiver. |
| RX table_heading_error | The second optical block is headed 'Transmitter' in the datasheet. It is the receiver. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| stressed_oma_budget_at_max_tdec_db | 2.2 | tx.oma_min_at_max_tdec_dbm - rx.stressed_sensitivity_oma_dbm = -3.0 - (-5.2) on lanes 1 to 3; the 940 nm lane gives 2.3 dB from -2.9 |
| margin_after_stated_insertion_loss_db | 0.4 | stressed_oma_budget_at_max_tdec_db - datasheet.link.insertion_loss_db_max = 2.2 - 1.8. On the 850 nm lane the datasheet allows 1.9 dB of loss, leaving 0.3 dB. This is the tightest link in the dataset: under half a decibel between a compliant module and a failing one, before ageing, dirt on a connector or a splice. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-17. This is NOT the GBC Photonics coding register snapshot used for Q28SSLOLQE010CGP: there are no register row ids behind these rows, and no lab or field confirmation is held for any of them. Every host row is therefore status=untested. This list is the thinnest in the dataset: of eight entries only Arista carries a part number, and the GBC Photonics row carries none either, unlike the other modules here. A row without a part number records that some coding exists for that host, and nothing about which of its optics the module is meant to stand in for. Snapshot 2026-09-17.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | - | ✅ kompatibel | Native coding, factory default. The product page labels this row 'ex. Cisco&Others' but gives no part number, where the other GBC modules in this dataset list their own code on this row. |
| Arista | QSFP-100G-SWDM4 | ➖ nicht getestet |  |
| Aruba (HPE) | - | ➖ nicht getestet | Listed with no Aruba part number. |
| Broadcom | - | ➖ nicht getestet | Listed with no Broadcom part number. |
| Cisco | - | ➖ nicht getestet | Listed with no Cisco part number. Cisco's own SWDM4 part is QSFP-100G-SWDM4-S; whether that is what the coding targets is not stated on the list and is not assumed here. |
| Extreme | - | ➖ nicht getestet | Listed with no Extreme part number. |
| Huawei | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Huawei part number. |
| Juniper | - | ➖ nicht getestet | Listed as a generic 100G QSFP28 port with no separate Juniper part number. |

## OEM-Teilenummern: 100G-SWDM4 QSFP28

OEM part numbers marketed for 100G SWDM4 QSFP28 (4 x 25G NRZ at 850/880/910/940 nm, duplex LC, 75 m OM3 / 100 m OM4 / 150 m OM5, host RS-FEC required for maximum distance). SWDM4 is an MSA of the SWDM Alliance, not an IEEE 802.3 PMD, so relation=equivalent here means the same SWDM4 optical interface and reach. Only one row: the published compatibility list for this module names a part number for Arista alone. Aruba, Broadcom, Cisco, Extreme, Huawei and Juniper appear in the coding register with no part number and so have no row here. This is not a survey of the SWDM4 market. Note that SWDM4 and SR4 are both 100G multimode at 850 nm and are easily confused: SR4 is parallel optics on eight fibres and an MPO, SWDM4 is four wavelengths on one duplex pair and an LC. They do not interoperate.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Arista | QSFP-100G-SWDM4 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | QSFP28-Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nicht getestet | 143 | 2963 | - |
| [HPE / Aruba](../hosts/hpe-aruba.md) | ➖ nicht getestet | 22 | 174 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Extreme Networks](../hosts/extreme.md) | ➖ nicht getestet | 34 | 336 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |

## Testprotokolle

-
