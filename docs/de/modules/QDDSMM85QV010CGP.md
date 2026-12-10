# QDDSMM85QV010CGP - GBC Photonics QSFP-DD 400GBASE-SR8

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD SR8 850nm 100m MPO SINGLE RATE 400GbE Multi Mode VCSEL

- Quelle: [`data/modules/QDDSMM85QV010CGP.json`](../../../data/modules/QDDSMM85QV010CGP.json)
- Datenblatt: [v.210331.01H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-sr8-850nm-100m-mpo-single-ra-2514-100000-23000-2.pdf) (retrieved 2026-09-18)
- [Produktseite · GBC Photonics](https://gbcphotonics.com/en/qsfp-dd-400g/1657-qsfp-dd-sr8.html)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / QSFP-DD MSA; CMIS 4.0 |
| Standard | 400GBASE-SR8 (IEEE 802.3cm (400GBASE-SR8); IEEE 802.3bs (400GAUI-8)) |
| Lanes x rate | 8 x 53.125 Gb/s (PAM4) |
| Transmitter / receiver | VCSEL / not stated |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says 8 channels full-duplex; single MPO-16/APC receptacle; the datasheet is followed |
| Fiber / reach | MMF OM3 / OM4 / OM5 / OM3 70 m, OM4 100 m, OM5 100 m |
| Connector | MPO-16 APC |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 10 W |
| Wavelength per_lane | min 840, max 868 nm |
| Wavelength rms_spectral_width_nm_max | 0.65 nm |
| TX center_wavelength_nm | min 840, max 868 |
| TX rms_spectral_width_nm_max | 0.65 |
| TX avg_launch_power_per_lane_dbm | min -6.5, max 4 |
| TX oma_outer_per_lane_dbm | min -4.5, max 3 |
| TX oma_outer_minus_tdecq_per_lane_dbm_min | -5.9 |
| TX tdecq_db_max | 4.5 |
| TX tdecq_minus_10log10_ceq_db_max | 4.5 |
| TX extinction_ratio_db_min | 3 |
| TX transition_time_ps_max | 34 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX rin12_oma_db_hz_max | -128 |
| TX optical_return_loss_tolerance_db_max | 12 |
| TX encircled_flux | ge_pct_at_19um 86, le_pct_at_4_5um 30 |
| TX encircled_flux_note | At least 86 % of the power within a 19 µm diameter and at most 30 % within 4.5 µm. The only encircled flux specification in this dataset; it is what keeps a VCSEL launch inside the modal bandwidth the fibre is graded for. |
| RX avg_receive_power_per_lane_dbm | min -8.4, max 4 |
| RX receive_power_oma_per_lane_dbm_max | 3 |
| RX damage_threshold_per_lane_dbm_min | 5 |
| RX reflectance_db_max | -12 |
| RX sensitivity_oma_outer_per_lane_dbm_max | Max(-6.5, SECQ - 7) |
| RX sensitivity_note | A conditional limit, not a number: the receiver must reach -6.5 dBm OMAouter against a clean transmitter, and the requirement relaxes one-for-one as the transmitter's stressed eye closure grows beyond 0.5 dB. With the 4.5 dB SECQ ceiling this table allows, the required sensitivity becomes -2.5 dBm. Printed with the unit dB; the quantity is in dBm. |
| RX stressed_sensitivity_oma_per_lane_dbm_max | -3.4 |
| RX stressed_test_conditions | secq_db_max 4.5, secq_minus_10log10_ceq_db_max 4.5, aggressor_lane_oma_outer_dbm_max 3, note The aggressor condition is what makes this an eight-lane test rather than eight one-lane tests: every other lane runs at up to 3 dBm OMAouter while the lane under test is measured. |
| RX los_assert_dbm_min | -24.6 |
| RX los_deassert_dbm_max | -8 |
| RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_clean_transmitter_db | 2.0 | tx.oma_outer_per_lane_dbm.min - (-6.5) = -4.5 - (-6.5). Valid only where the transmitter's stressed eye closure is 0.5 dB or less, which is the branch of the Max() in which the sensitivity limit is -6.5 dBm. This is the budget that has to carry the fibre and both MPO ferrules over 100 m of OM4. |
| ieee_channel_insertion_loss_db |  | IEEE 802.3cm Clause 138 states the channel insertion loss allowance for OM3 and OM4 separately. No copy of the standard is held here, so the figures are left null rather than filled from memory. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row ids, no lab or field confirmation, so every row is status=untested. Four entries, two of which carry real OEM part numbers — Arista and Juniper — and the native GBC Photonics row is present but written N/A rather than naming this module's own part number. Do not read the SR4 sibling's register across: Q28SMM85QV010CGP is backed by the vendor register with graded rows including incompatible and conditional findings, and it is a different interface as well as a different generation. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| GBC Photonics | - | ➖ nicht getestet | Native coding, factory default. The page prints N/A where the module's own part number would go. Status is untested rather than compatible on the same reasoning as Q28SSMOBQD002CGP: on the lists that grade a native row compatible, that row names the part it codes for, and this one names nothing. The factory default presumably works — it is the factory default — but nothing published here says so. |
| Arista | QDD-400G-SR8 | ➖ nicht getestet | A real Arista part number, not a generic port description. |
| Edgecore | - | ➖ nicht getestet | Listed as a generic 400G QSFP-DD port with no separate Edgecore part number. |
| Juniper | 740-114928 (QSFP-DD-SR8) | ➖ nicht getestet | The page gives both of Juniper's identifiers: 740-114928 is the orderable part number and QSFP-DD-SR8 the marketing name. Recorded together, as the validator indexes the part number before the parenthesis. |

## OEM-Teilenummern: 400GBASE-SR8 QSFP-DD

OEM part numbers marketed for 400GBASE-SR8 (eight parallel lanes at 850 nm, 26.5625 GBd PAM4, MPO-16 APC, 70 m OM3 / 100 m OM4, host RS-FEC required). Specified in IEEE 802.3cm. relation=equivalent means the same eight-lane parallel multimode interface and reach. Both rows come from the published product-page list and are untested: no register row, no lab or field confirmation. Do not substitute against 400GBASE-SR4.2 or SR4 parts, which use four lanes and a different MPO; and note the connector detail, because MPO-16 with an angled polish will not mate with the MPO-12 UPC trunk cable common in existing 100G plant. The 100G SR4 module in this dataset, Q28SMM85QV010CGP, carries a part number identical to the GBC SR8 but for the form factor field and is a different interface — see part_number_defect on the module record.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Arista | QDD-400G-SR8 | gleichwertig | ➖ nicht getestet | - | Named on the published list with this part number. No register row, no lab or field confirmation. |
| Juniper | 740-114928 | gleichwertig | ➖ nicht getestet | - | Juniper's orderable part number for QSFP-DD-SR8; the product page gives both forms.; Named on the published list with this part number. No register row, no lab or field confirmation. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 400gbase-x-qsfpdd ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Arista](../hosts/arista-qsfpdd.md) | ➖ nicht getestet | 35 | 546 | - |
| [Juniper](../hosts/juniper-qsfpdd.md) | ➖ nicht getestet | 32 | 764 | - |

## Testprotokolle

-
