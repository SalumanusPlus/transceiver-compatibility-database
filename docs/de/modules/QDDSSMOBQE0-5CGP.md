# QDDSSMOBQE0-5CGP - GBC Photonics QSFP-DD 400GBASE-DR4

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD DR4 1310nm 500m MPO SINGLE RATE 400GbE Single Mode EML

- Quelle: [`data/modules/QDDSSMOBQE0-5CGP.json`](../../../data/modules/QDDSSMOBQE0-5CGP.json)
- Datenblatt: [v.210907.02E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-dr4-1310nm-500m-mpo-single-r-3537-100000-23117.pdf) (retrieved 2026-09-17)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / QSFP-DD MSA |
| Standard | 400GBASE-DR4 (IEEE 802.3bs Clause 124 (400GBASE-DR4)) |
| Lanes x rate | 4 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN + TIA array |
| Product page conflict | module and transmission type — page says Duplex, datasheet says parallel optics on an MPO-12; four lanes on separate fibres; the datasheet is followed |
| Operating modes | 1 x 400GBASE-DR4 or 4 x 100G-DR |
| Fiber / reach | SMF / SMF 500 m |
| Connector | MPO-12 |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 10.0 W |
| Wavelength lane_all | min 1304.5, typ 1311, max 1317.5 nm |
| TX signaling_speed_gbd_typ | 53.125 |
| TX center_wavelength_nm | min 1304.5, typ 1311, max 1317.5 |
| TX smsr_db_min | 30 |
| TX avg_launch_power_per_lane_dbm | min -2.9, max 4.0 |
| TX oma_outer_per_lane_dbm | min -0.8, max 4.2 |
| TX oma_outer_minus_tdecq_per_lane_dbm_min | -2.2 |
| TX tdecq_db_max | 3.4 |
| TX avg_launch_power_off_transmitter_dbm_max | -15 |
| TX extinction_ratio_db_min | 3.5 |
| TX rin_21_4_oma_db_hz_max | -136 |
| TX optical_return_loss_tolerance_db_max | 21.4 |
| TX reflectance_db_max | -26 |
| TX note | Datasheet note 1: the minimum average launch power is informative and not the principal indicator of signal strength — a transmitter below it cannot be compliant, but being above it does not make one compliant. Note 2: the OMAouter minimum must be met even when TDECQ is below 1.4 dB. Note 3: reflectance is defined looking into the transmitter. |
| RX signaling_speed_gbd_typ | 53.125 |
| RX center_wavelength_nm | min 1304.5, typ 1311, max 1317.5 |
| RX damage_threshold_per_lane_dbm_min | 5.0 |
| RX avg_receive_power_per_lane_dbm | min -5.9, max 4.0 |
| RX receive_power_oma_outer_per_lane_dbm_max | 4.2 |
| RX reflectance_db_max | -26 |
| RX sensitivity_oma_outer_per_lane_dbm_max | -4.4 |
| RX stressed_sensitivity_oma_outer_per_lane_dbm_max | -1.9 |
| RX stressed_test_conditions | secq_db 3.4, aggressor_oma_outer_dbm 4.2, note Datasheet note 8: these are conditions of the stressed sensitivity measurement, not characteristics of the receiver. |
| RX los_assert_dbm_min | -15 |
| RX los_deassert_dbm_max | -10 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | Datasheet note 4: the damage threshold is a survival figure — the receiver need not operate correctly at that input power. Note 5: the minimum average receive power is informative, as for the transmitter. Note 6: the receiver sensitivity is itself informative and is defined for a transmitter with SECQ of 0.9 dB, so it is not a figure to design a link against on its own. Note 7: stressed sensitivity is measured at TP3 for the BER of IEEE Std 802.3bs clause 124.1.1. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 3.6 | tx.oma_outer_per_lane_dbm.min - rx.sensitivity_oma_outer_per_lane_dbm_max = -0.8 - (-4.4) |
| stressed_oma_link_budget_db | 1.1 | tx.oma_outer_per_lane_dbm.min - rx.stressed_sensitivity_oma_outer_per_lane_dbm_max = -0.8 - (-1.9) |
| ieee_channel_insertion_loss_db |  | IEEE 802.3bs Clause 124 states the channel insertion loss allowance for 400GBASE-DR4. No copy of the standard is held here, so the figure is left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: GBC Photonics coding/compatibility register maintained by the vendor engineering team. Status meanings: compatible = coding released and in use; conditional = works with a documented restriction; untested = coding exists, no lab or field confirmation; incompatible = confirmed not to work. Rows marked vendor-published-list come from the vendor product page and have no register row behind them. Snapshot 2026-07-03.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Cisco | - | ✅ kompatibel | Confirmed on Cisco Nexus 9000 at a system integrator, internal ref WP/22/10/0114 (2022-10), see T-2022-10-00-0011. |
| Edgecore | - | ✅ kompatibel |  |
| GBC Photonics | QDDSSMOBQE0.5CGP | ✅ kompatibel | Native (factory) coding. |
| Infinera | ZXS-QDD4ZZZZ-00 | ⚠️ bedingt kompatibel | Coding based on an FR4 profile; may not work. |
| Juniper | 740-085351 (QDD-400G-DR4) | ✅ kompatibel |  |
| UfiSpace | - | ✅ kompatibel |  |

## OEM-Teilenummern: 400GBASE-DR4 QSFP-DD

OEM part numbers marketed for 400GBASE-DR4 QSFP-DD (4 x 100G PAM4, 1311 nm, MPO-12, 500 m SMF) and their nearest variants. relation=equivalent means the same IEEE PMD and reach; relation=variant means a different PMD, reach or temperature range and is listed to prevent wrong substitutions. Only two entries: Cisco, Edgecore and UfiSpace appear in the coding register for this module with no part number of their own and so have no row here. This list is thin compared with the 100G classes and should not be read as a survey of the 400G DR4 market.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Edgecore | ET7502-DR4 | gleichwertig | · keine Kodierung im Register | [Datenblatt](https://www.edge-core.com/products/transceivers-switch/) | no coding for this exact part number in the register |
| H3C | QSFPDD-400G-FR4-WDM1300 | Variante | · keine Kodierung im Register | [Datenblatt](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | 400GBASE-FR4 (4 x 100G CWDM, duplex LC, 2 km); different PMD; no coding for this exact part number in the register |
| H3C | QSFPDD-400G-LR4-WDM1300-DC | Variante | · keine Kodierung im Register | [Datenblatt](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | 400GBASE-LR4 (duplex LC, 10 km); different PMD; no coding for this exact part number in the register |
| H3C | QSFPDD-400G-LR8-WDM1300 | Variante | · keine Kodierung im Register | [Datenblatt](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | 400GBASE-LR8 (8 x 50G LAN-WDM); different PMD; no coding for this exact part number in the register |
| H3C | QSFPDD-400G-SR8-MM850 | Variante | · keine Kodierung im Register | [Datenblatt](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | 400GBASE-SR8 (MMF); different PMD; no coding for this exact part number in the register |
| Infinera | ZXS-QDD4ZZZZ-00 | gleichwertig | ⚠️ bedingt kompatibel | - |  |
| Juniper | 740-085351 (QDD-400G-DR4) | gleichwertig | ✅ kompatibel | - |  |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 400gbase-x-qsfpdd ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Cisco](../hosts/cisco-qsfpdd.md) | ✅ kompatibel | 18 | 337 | [T-2022-10-00-0011](../../../data/tests/2022/10/T-2022-10-00-0011.json) |
| [Juniper](../hosts/juniper-qsfpdd.md) | ✅ kompatibel | 32 | 764 | - |
| [UfiSpace](../hosts/ufispace-qsfpdd.md) | ✅ kompatibel | 1 | 2 | - |

## Testprotokolle

| Test | Plattform | Firmware | Kodierung | Ergebnis | DDM | Datum | Quelle |
|---|---|---|---|---|---|---|---|
| [T-2022-10-00-0011](../../../data/tests/2022/10/T-2022-10-00-0011.json) | Cisco N9K (model not recorded) | n/r | cisco | ✅ bestanden | n/r | 2022-10 | field-report (reviewed) |
