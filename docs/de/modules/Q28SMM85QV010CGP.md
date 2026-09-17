# Q28SMM85QV010CGP - GBC Photonics QSFP28 100GBASE-SR4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 SR4 850nm 100m MPO SINGLE RATE 100GbE Multi Mode VCSEL+PIN

- Quelle: [`data/modules/Q28SMM85QV010CGP.json`](../../../data/modules/Q28SMM85QV010CGP.json)
- Datenblatt: [v.200903.01](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-sr4-850nm-100m-mpo-single-rat-2371-100000-20582.pdf) (retrieved 2026-09-17)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA; SFF-8636 for management |
| Standard | 100GBASE-SR4 (IEEE 802.3bm Clause 95 (100GBASE-SR4)) |
| Lanes x rate | 4 x 25.78125 Gb/s (NRZ) |
| Transmitter / receiver | VCSEL array / PIN photodetector array |
| Fiber / reach | MMF (OM3, OM4) / OM3 70 m, OM4 100 m |
| Connector | MPO |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 2.5 W |
| Wavelength lane_all | min 840, typ 850, max 860 nm |
| TX launch_power_per_lane_dbm | min -8.4, max 2.4 |
| TX launch_power_note | Datasheet note 1 reads 'The optical power is launched into OM3 SMF'. OM3 is multimode; SMF is single-mode. The two cannot both be true and the note is transcribed here as printed rather than corrected. |
| TX center_wavelength_nm | min 840, typ 850, max 860 |
| TX extinction_ratio_db_min | 2 |
| TX extinction_ratio_note | Measured with PRBS 2^31-1 at 25.78125 Gbps. |
| TX spectral_width_rms_nm_max | 0.6 |
| TX tdp_db_max | 4.3 |
| TX optical_return_loss_tolerance_db_max | 12 |
| TX eye_diagram | IEEE Std 802.3bm compatible |
| RX center_wavelength_nm | min 840, typ 850, max 860 |
| RX sensitivity_avg_dbm_max_fec | -11.0 |
| RX sensitivity_avg_dbm_max_uncoded | -7.5 |
| RX sensitivity_note | Both figures are average received power, PRBS 2^31-1 at 25.78125 Gb/s. -11 dBm holds at BER < 5E-5, which is the pre-FEC error rate the RS-FEC sublayer corrects. -7.5 dBm holds at BER < 1E-12, which is the uncoded requirement. |
| RX overload_avg_dbm_min | 2.5 |
| RX damage_threshold_dbm_min | 3.4 |
| RX optical_reflectance_db_max | -12 |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -11.5 |
| RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| fec_link_budget_db | 2.6 | tx.launch_power_per_lane_dbm.min - rx.sensitivity_avg_dbm_max_fec = -8.4 - (-11.0) |
| uncoded_link_budget_db | -0.9 | tx.launch_power_per_lane_dbm.min - rx.sensitivity_avg_dbm_max_uncoded = -8.4 - (-7.5). Negative: at the worst-case end of the launch window the link does not close at all without RS-FEC, before any fibre or connector loss is counted. |
| ieee_channel_insertion_loss_db |  | IEEE 802.3bm Clause 95 states the channel insertion loss allowance for OM3 and OM4 separately. No copy of the standard is held here, so the figures are left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-17. This is NOT the GBC Photonics coding register snapshot used for Q28SSLOLQE010CGP: there are no register row ids behind these rows, and no lab or field confirmation is held for any of them. Every host row is therefore status=untested — the published list establishes that coding exists, nothing more. Rows will be upgraded to compatible only against a register snapshot or a test record. Snapshot 2026-09-17.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | Q28SMM85QV010CGP | ✅ kompatibel | Native coding, factory default. The product page labels this row 'ex. Cisco&Others', meaning the generic coding accepted by hosts that do not enforce a vendor check. |
| Arista | QSFP-100G-SR4 | ➖ nicht getestet |  |
| Aruba (HPE) | JL309A | ➖ nicht getestet |  |
| Broadcom | - | ➖ nicht getestet | Listed with no Broadcom part number of its own. |
| Brocade | 100G-QSFP28-SR4 | ➖ nicht getestet |  |
| Cisco | QSFP-100G-SR4-S | ➖ nicht getestet |  |
| Dell | QSFP28-100G-SR4 | ➖ nicht getestet |  |
| ECI | OTR100Q28-SR4 | ➖ nicht getestet |  |
| Edgecore | ET7402-SR4 | ➖ nicht getestet |  |
| Emerge | - | ➖ nicht getestet | Listed with no Emerge part number of its own. |
| Extreme | 100G-QSFP28-SR4-I | ➖ nicht getestet | The -I suffix marks the industrial temperature version of the Extreme part (-40 to 85 C). This module is commercial, 0 to 70 C. Coding may well be accepted; the temperature rating of the original is not reproduced. Check the deployment environment before substituting. |
| Huawei | 02311GBW | ➖ nicht getestet |  |
| Huawei | 02313URQ | ➖ nicht getestet |  |
| Infinera | TOM-100G-Q-SR4 | ➖ nicht getestet |  |
| Juniper | 740-058734 (QSFP-100GBASE-SR4) | ➖ nicht getestet |  |
| Juniper | 740-061405 (JNP-QSFP-100G-SR4) | ➖ nicht getestet |  |
| NVIDIA / Mellanox | MMA1B00-C100D | ➖ nicht getestet |  |
| Nokia | 1AB474800004 | ➖ nicht getestet |  |
| UfiSpace | - | ➖ nicht getestet | Listed with no UfiSpace part number of its own. |

## OEM-Teilenummern: 100GBASE-SR4 QSFP28

OEM part numbers marketed for 100GBASE-SR4 QSFP28 (4 x 25G parallel, 850 nm VCSEL, MPO, 70 m OM3 / 100 m OM4, RS-FEC required) and their nearest variants. relation=equivalent means the same IEEE PMD and reach; relation=variant means a different PMD, reach or temperature range and is listed to prevent wrong substitutions. Broadcom, Emerge and UfiSpace appear in the coding register for this module with no part number of their own and so have no row here.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Arista | QSFP-100G-SR4 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Aruba (HPE) | JL309A | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Brocade | 100G-QSFP28-SR4 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Cisco | QSFP-100G-SR4-S | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Dell | QSFP28-100G-SR4 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| ECI | OTR100Q28-SR4 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Edgecore | ET7402-SR4 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Extreme | 100G-QSFP28-SR4-I | Variante | ➖ nicht getestet | - | industrial temperature range version (-40 to 85 C); this module is 0 to 70 C; Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Huawei | 02311GBW | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Huawei | 02313URQ | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Infinera | TOM-100G-Q-SR4 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Juniper | 740-058734 (QSFP-100GBASE-SR4) | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Juniper | 740-061405 (JNP-QSFP-100G-SR4) | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| NVIDIA / Mellanox | MMA1B00-C100D | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Nokia | 1AB474800004 | gleichwertig | ➖ nicht getestet | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | QSFP28-Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nicht getestet | 143 | 2963 | - |
| [HPE / Aruba](../hosts/hpe-aruba.md) | ➖ nicht getestet | 22 | 174 | - |
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ➖ nicht getestet | 11 | 99 | - |
| [Edgecore](../hosts/edgecore.md) | ➖ nicht getestet | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ➖ nicht getestet | 34 | 336 | - |
| [Huawei](../hosts/huawei.md) | ➖ nicht getestet | 20 | 192 | - |
| [Infinera](../hosts/infinera.md) | ➖ nicht getestet | 1 | 12 | - |
| [Juniper](../hosts/juniper.md) | ➖ nicht getestet | 86 | 1826 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ➖ nicht getestet | 10 | 248 | - |
| [Nokia](../hosts/nokia.md) | ➖ nicht getestet | 8 | 246 | - |
| [UfiSpace](../hosts/ufispace.md) | ➖ nicht getestet | 4 | 67 | - |

## Testprotokolle

-
