# Q28DML85DV010CGP - GBC Photonics QSFP28 100GBASE-SR-BiDi / 40GBASE-SR-BiDi

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 BiDi 850nm 100m LC DUAL RATE 100GbE/40GbE Multi Mode VCSEL+PIN

- Quelle: [`data/modules/Q28DML85DV010CGP.json`](../../../data/modules/Q28DML85DV010CGP.json)
- Datenblatt: [v.220608.01F](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-q28dml85dv010cgp-qsfp28-bidi-850nm-100m-lc-dual-rat-14318-100000-33466.pdf) (retrieved 2026-09-18)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100GBASE-SR-BiDi / 40GBASE-SR-BiDi |
| Lanes x rate | 2 x 53.125 Gb/s (PAM4) |
| Transmitter / receiver | VCSEL / PIN |
| Product page conflict | transmission type — page says Typ transmisji: Simplex, datasheet says 2-fibre duplex LC, two bidirectional receptacles; the datasheet is followed |
| Product page conflict | modulation — page says row absent, datasheet says PAM4 optical modulation; the datasheet is followed |
| Product page conflict | operating temperature — page says row absent, datasheet says +10 to +60 °C at 100G, +10 to +70 °C at 40G; the datasheet is followed |
| BiDi | side ? · TX ? nm · RX ? nm · pairs with ? |
| Rates | 100GBASE-SR-BiDi 106.25 Gb/s with FEC · 40GBASE-SR-BiDi 41.25 Gb/s |
| Fiber / reach | MMF OM3 / OM4 / OM5 / OM3 70 m, OM4 100 m, OM5 150 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 10 to 60 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4 W |
| Wavelength lane0 | min 844, typ 850, max 863 nm |
| Wavelength lane1 | min 900, typ 910, max 918 nm |
| TX signaling_speed_gbd_typ | 26.5625 |
| TX data_rate_variation_ppm | min -100, max 100 |
| TX center_wavelength_lane0_nm | min 844, typ 850, max 863 |
| TX center_wavelength_lane1_nm | min 900, typ 910, max 918 |
| TX rms_spectral_width_nm_max | lane0 0.6, lane1 0.65 |
| TX avg_launch_power_per_lane_dbm | min -6.2, max 4 |
| TX oma_per_lane_dbm | min -4.2, max 3 |
| TX oma_note | Note 1: the OMA minimum must be exceeded even when the eye-closure penalty is below 0.9 dB. |
| TX oma_minus_tdp_per_lane_dbm_min | -5.6 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX tdecq_db_max | 4.5 |
| TX extinction_ratio_db_min | 3.0 |
| TX optical_return_loss_tolerance_db_max | 12 |
| TX rin12_oma_db_hz_max | -128 |
| RX signaling_speed_gbd_typ | 26.5625 |
| RX center_wavelength_lane0_nm | min 844, typ 850, max 863 |
| RX center_wavelength_lane1_nm | min 900, typ 910, max 918 |
| RX avg_receive_power_per_lane_dbm_min | -8.2 |
| RX avg_receive_power_note | Note 2: the minimum is informative and not the principal indicator of signal strength. |
| RX overload_avg_power_per_lane_dbm_max | 4 |
| RX damage_threshold_per_lane_dbm_min | 5 |
| RX damage_threshold_note | Note 3: the receiver must tolerate this power continuously on one lane without damage and does not have to operate correctly at it. |
| RX reflectance_db_max | -12 |
| RX sensitivity_oma_outer_per_lane_dbm_max | Max(-6.6, SECQ - 8) |
| RX sensitivity_note | Printed as Max (-6.6, SEQC - 8); SEQC is a misspelling of SECQ. A conditional limit in the same form as the SR8's and the ER8's: -6.6 dBm against a clean transmitter, relaxing as stressed eye closure grows past 1.4 dB. |
| RX los_assert_dbm | min -30, max -14.2 |
| RX los_deassert_dbm_max | -11.2 |
| RX los_hysteresis_db_min | 0.5 |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_clean_transmitter_db | 2.4 | tx.oma_per_lane_dbm.min - (-6.6) = -4.2 - (-6.6). Valid where the transmitter's stressed eye closure is 1.4 dB or less, the branch of the Max() in which the sensitivity limit is -6.6 dBm. This is what has to carry 100 m of OM4 and both connector pairs. |
| ieee_channel_insertion_loss_db |  | No IEEE PMD and no MSA covers this interface, so there is no document to cite for a channel allowance. The 2.4 dB above has to carry the fibre and both connector pairs. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. **One entry: Cisco `QSFP-40/100-SRBD`, and no native GBC Photonics row.** Not the GBC Photonics coding register snapshot of 2026-07-03, which does not cover this part: no register row id, no lab or field confirmation, so the row is status=untested. The single entry is the right one to have if only one is offered — `QSFP-40/100-SRBD` is Cisco's own dual-rate BiDi part and the interface this module is built to face. Snapshot 2026-09-18.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|
| Cisco | QSFP-40/100-SRBD | ➖ nicht getestet | A real Cisco part number and the only entry on the page. Unlike most coding rows in this dataset, this one names the part the module is genuinely equivalent to rather than a neighbouring reach class: Cisco's QSFP-40/100-SRBD is itself a dual-rate 40G/100G BiDi module on 850 and 910 nm over duplex multimode, which is exactly what this is. So a host inventorying the module gets an accurate picture of what is in the cage — which the ZR4 and eLR4 modules in this dataset, coded as 40 km and 10 km parts respectively, do not give. |

## OEM-Teilenummern: 100GBASE-SR-BiDi QSFP28

OEM part numbers for dual-rate 40G/100G BiDi over duplex multimode fibre — two wavelengths, 850 and 910 nm, each fibre of the duplex pair carrying both directions, 26.5625 GBaud PAM4 per optical lane, host FEC required at 100G. **Neither 100GBASE-SR-BiDi nor 40GBASE-SR-BiDi is an IEEE PMD**; the arrangement is a vendor design, originally Cisco's, and the names are industry usage. relation=equivalent means the same two-wavelength bidirectional duplex interface and reach class. The single row below is untested: it comes from a published product-page list, not from the coding register. Do not substitute against SR4 or SWDM4 parts — SR4 needs eight fibres on an MPO and SWDM4 uses four wavelengths unidirectionally, and neither will talk to this. The commercial point of the class is that it faces existing 40G BiDi optics during an upgrade, so both ends of a mixed-rate link can be planned around it.

| Hersteller des Hosts | OEM-Teilenummer | Beziehung | Kodierung | Datenblatt | Anmerkungen |
|---|---|---|---|---|---|
| Cisco | QSFP-40/100-SRBD | gleichwertig | ➖ nicht getestet | - | Cisco's own dual-rate 40G/100G BiDi module, 850 and 910 nm over duplex multimode. The interface this class is built around.; Named on the published list. No register row, no lab or field confirmation. |

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|
| [Cisco](../hosts/cisco.md) | ➖ nicht getestet | 54 | 814 | - |

## Testprotokolle

-
