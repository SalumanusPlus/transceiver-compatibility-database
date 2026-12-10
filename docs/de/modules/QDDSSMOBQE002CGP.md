# QDDSSMOBQE002CGP - GBC Photonics QSFP-DD 4x100G-FR1

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD 4xFR1 1310nm 2km MPO SINGLE RATE 4x100GbE Single Mode EML

- Quelle: [`data/modules/QDDSSMOBQE002CGP.json`](../../../data/modules/QDDSSMOBQE002CGP.json)
- Datenblatt: [v.210218.01E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-4xfr1-1310nm-2km-mpo-single-13902-100000-22998.pdf) (retrieved 2026-09-17)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp-dd-400g/1655-qsfp-dd-4xfr1.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / QSFP-DD MSA |
| Standard | 4x100G-FR1 |
| Lanes x rate | 4 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / PIN + TIA array |
| Product page conflict | module and transmission type — page says Duplex, datasheet says parallel optics on an MPO-12; four lanes on separate fibres; the datasheet is followed |
| Operating modes | 1 x 400G aggregate or 4 x 100G-FR |
| Fiber / reach | SMF / SMF 2000 m |
| Connector | MPO-12 |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 10.0 W |
| Wavelength lane_all | min 1304.5, typ 1311, max 1317.5 nm |
| TX signaling_speed_gbd_typ | 53.125 |
| TX center_wavelength_nm | min 1304.5, typ 1311, max 1317.5 |
| TX smsr_db_min | 30 |
| TX extinction_ratio_db_min | 3.5 |
| TX avg_launch_power_per_lane_dbm | min -2.4, max 4.0 |
| TX oma_outer_per_lane_dbm | min -0.2, max 4.2 |
| TX oma_outer_minus_tdecq_dbm_min_er_ge_4_5 | -1.6 |
| TX oma_outer_minus_tdecq_dbm_min_er_lt_4_5 | -1.5 |
| TX tdecq_db_max | 3.4 |
| TX tdecq_minus_10log10_ceq_db_max | 3.4 |
| TX avg_launch_power_off_transmitter_dbm_max | -15 |
| TX optical_return_loss_tolerance_db_max | 17.1 |
| TX reflectance_db_max | -26 |
| TX transition_time_ps_max | 17 |
| TX rin_17_1_oma_db_hz_max | -136 |
| TX note | Datasheet note 1: the minimum average launch power is informative and not the principal indicator of signal strength. Note 2 is more specific than the 500 m sibling's: the OMAouter minimum must be met even when TDECQ is below 1.4 dB at an extinction ratio of 4.5 dB or better, or below 1.3 dB at a lower extinction ratio. Note 3 defines Ceq from IEEE Std 802.3-2018 clause 121.8.5.3 — and here it has rows to attach to, TDECQ minus 10log10(Ceq) and SECQ minus 10log10(Ceq). See sibling_ceq_note. |
| RX signaling_speed_gbd_typ | 53.125 |
| RX center_wavelength_nm | min 1304.5, typ 1311, max 1317.5 |
| RX damage_threshold_per_lane_dbm_min | 5.5 |
| RX avg_receive_power_per_lane_dbm | min -6.4, max 4.0 |
| RX receive_power_oma_outer_per_lane_dbm_max | 4.7 |
| RX reflectance_db_max | -26 |
| RX sensitivity_oma_outer_per_lane_dbm_max | Max(-4.5, SECQ - 5.9) |
| RX stressed_sensitivity_oma_outer_per_lane_dbm_max | -2.5 |
| RX stressed_test_conditions | secq_db_typ 3.4, secq_minus_10log10_ceq_db_max 3.4 |
| RX los_assert_dbm_min | -15 |
| RX los_deassert_dbm_max | -10 |
| RX los_hysteresis_db | typ 0.5, max 5 |
| RX los_hysteresis_note | Printed with 0.5 in the Typical column and 5 in Maximum. The 500 m sibling gives 0.5 dB as a minimum. Transcribed as printed. |
| RX note | Datasheet note 5: the damage threshold is a survival figure — the receiver need not operate correctly at that input power. Note 6: the minimum average receive power is informative, as for the transmitter. Note 7: the sensitivity is itself informative and is defined for a transmitter with SECQ up to 3.4 dB, so it is not a figure to design a link against on its own. Note 8: the stressed sensitivity is measured at TP3 for the BER of IEEE Std 802.3cd clause 140.1.1. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 4.3 | tx.oma_outer_per_lane_dbm.min - the -4.5 dBm branch of rx.sensitivity_oma_outer_per_lane_dbm_max = -0.2 - (-4.5) |
| stressed_oma_link_budget_db | 2.3 | tx.oma_outer_per_lane_dbm.min - rx.stressed_sensitivity_oma_outer_per_lane_dbm_max = -0.2 - (-2.5) |
| ieee_channel_insertion_loss_db |  | No IEEE PMD covers four parallel 100G-FR1 lanes as an aggregate, so there is no clause to cite for a channel allowance and nothing is filled in. The 100G Lambda MSA states one for 100G-FR1 per lane; no copy is held here. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: The product page for this module carries a compatibility section and it is empty. Read 2026-09-18 and confirmed by the page owner on 2026-09-18 as genuinely empty rather than an incomplete reading — which is why this register is now typed vendor-published-list with no records, rather than none-supplied. The distinction matters: a list that was never read tells you nothing, a list that is published and blank tells you the vendor advertises no coding for this part. Two independent sources agree on the absence. This module is also missing from the GBC Photonics coding register snapshot of 2026-07-03 that backs six other modules here. Note that not even the native GBC Photonics row appears, which every other list in this dataset carries in some form. On the published evidence no coding is offered for this part, including the factory default; whether none exists, neither source says. A buyer cannot order this part coded for a named host on published information and has to ask. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|

## Host-Modelle mit passenden Ports

Models whose device-type definition lists QSFP-DD ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|

## Testprotokolle

-
