# QDDSSMOBQE010CGP - GBC Photonics QSFP-DD 4x100G-LR1

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD 4xLR1 1310nm 10km MPO SINGLE RATE 4x100GbE Single Mode EML

- Quelle: [`data/modules/QDDSSMOBQE010CGP.json`](../../../data/modules/QDDSSMOBQE010CGP.json)
- Datenblatt: [v.210218.01E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-4xlr1-1310nm-10km-mpo-single-13908-100000-23002.pdf) (retrieved 2026-09-18)
- Product page: https://gbcphotonics.com/en/qsfp-dd-400g/1659-qsfp-dd-4xlr1.html

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / QSFP-DD MSA |
| Standard | 4x100G-LR1 |
| Lanes x rate | 4 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN + TIA array |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says MPO-12 connector; four parallel lanes; the datasheet is followed |
| Product page conflict | interface name and rate — page says 4xLR1 ... 4x100GbE (title); Przepływność: 400 Gb, datasheet says the ordering row reads "QSFP-DD LR 1310nm 10km MPO SINGLE RATE 400GbE"; the product page title is followed |
| Product page conflict | transmit wavelength — page says Długość fali TX: 1310 nm, datasheet says 1311 nm nominal, 1304.5 to 1317.5 nm; the datasheet is followed |
| Fiber / reach | SMF / SMF 10000 m |
| Connector | MPO-12 |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 10 W |
| Wavelength per_lane | min 1304.5, typ 1311, max 1317.5 nm |
| TX signaling_speed_gbd | 53.125 ± 100 ppm |
| TX modulation_format | PAM4 |
| TX center_wavelength_nm | min 1304.5, typ 1311, max 1317.5 |
| TX smsr_db_min | 30 |
| TX avg_launch_power_per_lane_dbm | min -1.4, max 4.5 |
| TX avg_launch_power_note | Note 1: the minimum is informative and not the principal indicator of signal strength. |
| TX oma_outer_per_lane_dbm | min 0.7, max 4.7 |
| TX oma_outer_note | Note 2: the OMAouter minimum must be exceeded even when TDECQ is below 1.4 dB for an extinction ratio of 4.5 dB or better, or below 1.3 dB for one under 4.5 dB. |
| TX oma_outer_minus_tdecq_dbm_min_er_ge_4_5 | -0.7 |
| TX oma_outer_minus_tdecq_dbm_min_er_lt_4_5 | -0.6 |
| TX tdecq_db_max | 3.4 |
| TX tdecq_minus_10log10_ceq_db_max | 3.4 |
| TX ceq_note | Note 3: Ceq is the coefficient defined in IEEE Std 802.3-2018 clause 121.8.5.3, accounting for reference equalizer noise enhancement. |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -15 |
| TX extinction_ratio_db_min | 3.5 |
| TX optical_return_loss_tolerance_db_max | 15.6 |
| TX reflectance_db_max | -26 |
| TX reflectance_note | Note 4: transmitter reflectance is defined looking into the transmitter. On this sheet the note is attached to a transmitter reflectance row that exists — on the two QSFP28 single-lambda sheets the same note is orphaned. |
| TX transition_time_ps_max | 17 |
| TX rin17_1_oma_db_hz_max | -136 |
| RX signaling_speed_gbd | 53.125 ± 100 ppm |
| RX center_wavelength_nm | min 1304.5, typ 1311, max 1317.5 |
| RX damage_threshold_per_lane_dbm_min | 5.5 |
| RX damage_threshold_note | Note 5: the receiver must tolerate this average power continuously without damage and does not have to operate correctly at it. |
| RX avg_receive_power_per_lane_dbm | min -7.7, max 4.5 |
| RX avg_receive_power_note | Note 6: the minimum is informative. |
| RX receive_power_oma_outer_per_lane_dbm_max | 4.7 |
| RX reflectance_db_max | -26 |
| RX sensitivity_oma_outer_per_lane_dbm_max | Max(-6.1, SECQ - 7.5) |
| RX sensitivity_note | Note 7: informative, and defined for a transmitter with SECQ up to 3.4 dB. Conditional in the same form as the 2 km sibling's Max(-4.5, SECQ - 5.9) and the ER8's Max(-16.1, SECQ - 17.5). At the 3.4 dB SECQ ceiling this table allows, the value becomes -4.1 dBm — exactly the stressed sensitivity below, so the two rows agree at the ceiling. |
| RX stressed_sensitivity_oma_outer_per_lane_dbm_max | -4.1 |
| RX stressed_sensitivity_note | Note 8: measured with a conformance test signal at TP3 for the BER specified in IEEE Std 802.3cd clause 140.1.1. See ieee_note on the amendment cited. |
| RX stressed_test_conditions | secq_db_typ 3.4, secq_minus_10log10_ceq_db_max 3.4 |
| RX los_assert_dbm_min | -15 |
| RX los_deassert_dbm_max | -10 |
| RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_stressed_db | 4.8 | tx.oma_outer_per_lane_dbm.min - rx.stressed_sensitivity_oma_outer_per_lane_dbm_max = 0.7 - (-4.1). The figure to use: both terms are unconditional and the stressed sensitivity is measured with the full 3.4 dB SECQ applied. |
| oma_link_budget_clean_transmitter_db | 6.8 | tx.oma_outer_per_lane_dbm.min - (-6.1) = 0.7 - (-6.1). Valid only where the transmitter's stressed eye closure is 1.4 dB or less, the branch of the Max() in which the sensitivity floor is -6.1 dBm. Identical to the unstressed budget the QSFP28 LR1 sibling publishes, from identical figures. |
| msa_channel_insertion_loss_db |  | No MSA is claimed for the optical interface and no copy of the IEEE clause the notes cite is held here, so there is no document to quote for a channel allowance. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: No coding data is held for this module. The product page carries a Kompatybilność heading and the text supplied on 2026-09-18 ends immediately after it, with no rows beneath. That is not enough to call the list empty, on the same reasoning as Q28SSL0XXE080CGP: a heading at the very end of a supplied extract cannot be told apart from an extract that stopped there. It is suggestive that the 2 km sibling QDDSSMOBQE002CGP does publish a genuinely empty compatibility section, confirmed by the page owner and settled in release 0.37.0 — but a sibling's page is not this page, and this dataset has been wrong four times about what the O-band channel pages shared. Typed none-supplied rather than asserting a published empty list, to be upgraded once the page is checked. Either way no coding can be quoted for this part today, and note that its natural link partner, the QSFP28 100G-LR1 Q28SSLOBSE010CGP, IS covered by the vendor register with graded rows. The two ends of that link are not equally orderable against a named host. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|

## Host-Modelle mit passenden Ports

Models whose device-type definition lists QSFP-DD ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|

## Testprotokolle

-
