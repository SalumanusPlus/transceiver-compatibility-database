# QDDSSL75TEDSHCGP - GBC Photonics QSFP-DD 400ZR

> Originalanmerkungen auf Englisch. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP-DD Coherent DWDM ZR 75/100GHz DCO Short Haul LC SINGLE RATE 400GbE Single Mode EML

- Quelle: [`data/modules/QDDSSL75TEDSHCGP.json`](../../../data/modules/QDDSSL75TEDSHCGP.json)
- Datenblatt: [v.210713.01H](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp-dd-coherent-dwdm-zr-75100ghz-dc-13684-100001-33181.pdf) (retrieved 2026-09-17)

## Datenblatt

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP-DD / OIF 400ZR Version 01.0, 10 March 2020; QSFP-DD MSA; 400G-AUI-8 C2M electrical per CEI-56G-VSR-PAM4 of OIF-CEI-04.0 |
| Standard | 400ZR |
| Lanes x rate | 1 x 425.0 Gb/s (16QAM) |
| Transmitter / receiver | EML (as stated) / coherent, with local oscillator |
| Tuning | 191.3-196.1 THz, 75 GHz / 100 GHz spacing (ITU-T grid) |
| Fiber / reach | SMF G.652 / SMF 80000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.2, typ 3.3, max 3.4 V |
| Power draw max | 16.5 W |
| TX frequency_range_thz | min 191.3, max 196.1 |
| TX laser_frequency_stability_ghz | min -1.8, max 1.8 |
| TX laser_frequency_stability_note | Offset from the channel frequency set point. The receiver local oscillator holds the same accuracy. |
| TX output_power_dbm | min -10, max -6 |
| TX output_power_note | Measured at the optical connector. |
| TX output_power_tx_disabled_dbm_max | -20 |
| TX output_power_during_wavelength_switching_dbm_max | -20 |
| TX reflectance_db_max | -20 |
| TX mean_iq_amplitude_imbalance_db_max | 1 |
| TX polarization_dependent_power_db_max | 1.5 |
| TX polarization_note | Power difference between the X and Y polarisations. |
| RX frequency_offset_to_lo_ghz | min -3.6, max 3.6 |
| RX frequency_offset_note | Acquisition range. |
| RX input_power_range_dbm | min -12, max 0 |
| RX input_sensitivity_dbm_min | -12 |
| RX osnr_tolerance_db_0_1nm_max | 26 |
| RX osnr_note | Referenced to an optical bandwidth of 0.1 nm at 193.7 THz, or 12.5 GHz. |
| RX optical_return_loss_db_min | 20 |
| RX cd_tolerance_ps_nm_min | 2400 |
| RX optical_path_power_penalty_db_max | 0.5 |
| RX optical_path_power_penalty_note | OSNR penalty from -35 dB interferometric crosstalk together with 2400 ps/nm of chromatic dispersion. |
| RX pmd_tolerance_ps_min | 10 |
| RX pmd_note | With under 0.5 dB OSNR penalty. 10 ps of PMD corresponds to at most 30 ps of DGD and 500 ps^2 of second-order PMD. |
| RX pdl_tolerance_db_min | 3.5 |
| RX pdl_note | With under 1.3 dB OSNR penalty, when the change in principal state of polarisation is at most 1 rad/ms. |
| RX sop_change_tolerance_rad_ms_min | 50 |
| RX sop_note | With under 0.5 dB OSNR penalty, measured against a reference with 10 ps PMD, 2.5 dB PDL and SOP change under 1 rad/ms. |
| RX input_power_transient_tolerance_db | 2 |
| RX transient_note | Plus or minus 2 dB, with under 0.5 dB OSNR penalty, received power between -12 and 0 dBm, rise and fall defined 20 to 80 % over 50 us or slower. |

## Abgeleitete Werte (berechnet, nicht gemessen)

| Value | Result | Basis |
|---|---|---|
| passive_loss_budget_db | 2.0 | tx.output_power_dbm.min - rx.input_sensitivity_dbm_min = -10 - (-12). Two decibels. That is less than a pair of connectors and a short patch, and it is the point: this module is not meant to drive a passive span. The datasheet says so in its own words, giving the target reach as 80 km on an 'Amplified Link - Noise limited'. Reach here is bought with amplifiers and spent on OSNR, not bought with launch power and spent on fibre loss. Comparing this 2 dB with the 11.6 dB of the eLR4 or the 18.5 dB of the BiDi 40 km part would be comparing two different physics. |
| osnr_tolerance_db | 26 | Stated directly: the receiver tolerates an OSNR down to 26 dB in 0.1 nm. This is the figure that sets reach on an amplified line, in place of a loss budget. |
| channel_count | 65 | Arithmetic on the stated frequency range at the tighter spacing: (196.1 - 191.3) THz / 75 GHz + 1 = 65 channels, assuming both endpoints usable. At 100 GHz the same arithmetic gives 49. The datasheet states the range and the two spacings but not a channel count. |

## Gemessene Chargen

Noch keine gemessenen Chargen veröffentlicht. Die Werte unten sind Datenblattgrenzen.

## Kodierungs-Kompatibilitätsregister

Quelle: No coding data is held for this module. It arrived with a datasheet and no compatibility list, and it is not in the GBC Photonics coding register snapshot of 2026-07-03. Host support matters more than usual for a coherent module: beyond accepting the coding, a host has to provision the channel frequency, the grid spacing and the transmit power, and to supply 16.5 W and the cooling for it. An empty register is published rather than an assumed one. Snapshot 2026-09-17.

| Hersteller des Hosts | OEM-Teilenummer | Status | Anmerkungen |
|---|---|---|---|

## Host-Modelle mit passenden Ports

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Hersteller des Hosts | Kodierung | Modelle | Ports | Getestet |
|---|---|---|---|---|

## Testprotokolle

-
