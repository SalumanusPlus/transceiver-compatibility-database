# Q28SSLOBSE010CGP - GBC Photonics QSFP28 100G-LR1

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 SINGLE LAMBDA LR1 1310 nm 10km LC SINGLE RATE 100GbE Single Mode EML

- Źródło: [`data/modules/Q28SSLOBSE010CGP.json`](../../../data/modules/Q28SSLOBSE010CGP.json)
- Karta katalogowa: [v.210401.01E](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-single-lambda-lr1-1310-nm-10k-3077-100000-22984.pdf) (retrieved 2026-09-17)

## Karta katalogowa

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / 100G Lambda MSA, 100G-LR specification; QSFP28 MSA |
| Standard | 100G-LR1 |
| Lanes x rate | 1 x 106.25 Gb/s (PAM4) |
| Transmitter / receiver | EML / not stated |
| Fiber / reach | SMF / SMF 10000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 4.0 W |
| Wavelength lane1 | min 1304.5, typ 1310, max 1317.5 nm |
| TX signaling_speed_gbd_typ | 53.125 |
| TX center_wavelength_nm | min 1304.5, typ 1310, max 1317.5 |
| TX smsr_db_min | 30 |
| TX extinction_ratio_db_min | 3.5 |
| TX oma_dbm | min 0.7, max 4.7 |
| TX avg_launch_power_dbm | min -1.4, max 4.5 |
| TX oma_outer_minus_tdecq_dbm_min_er_ge_4_5 | -0.7 |
| TX oma_outer_minus_tdecq_dbm_min_er_lt_4_5 | -0.6 |
| TX oma_outer_minus_tdecq_note | Two limits, selected by the transmitter's extinction ratio: -0.7 dBm when ER is 4.5 dB or better, -0.6 dBm when it is below. The datasheet's own ER minimum is 3.5 dB, so a compliant module can fall in either case. |
| TX tdecq_db_max | 3.4 |
| TX optical_return_loss_tolerance_db_max | 15.6 |
| TX note | Datasheet note 1: the minimum average launch power is informative and not the principal indicator of signal strength — a transmitter below it cannot be compliant, but being above it does not make one compliant. Note 4 reads 'Transmitter reflectance is defined looking into the transmitter', but it is attached to the optical return loss tolerance row and there is no transmitter reflectance row in the table. The note is orphaned. |
| RX signaling_speed_gbd_typ | 53.125 |
| RX center_wavelength_nm | min 1304.5, typ 1310, max 1317.5 |
| RX damage_threshold_dbm_min | 5.5 |
| RX receive_power_oma_outer_dbm_max | 4.7 |
| RX avg_receive_power_dbm | min -7.7, max 4.5 |
| RX sensitivity_oma_outer_dbm_max | -6.1 |
| RX reflectance_db_max | -26 |
| RX los_assert_dbm_min | -30 |
| RX los_deassert_dbm_max | -15 |
| RX los_hysteresis_db_min | 0.5 |
| RX note | Datasheet note 5: sensitivity is specified at 2.4 x 10^-4 BER, pre-FEC. This datasheet gives no stressed receiver sensitivity, unlike the QSFP-DD DR4 module in this dataset, so no stressed budget can be derived. |

## Wartości wyliczone (nie zmierzone)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 6.8 | tx.oma_dbm.min - rx.sensitivity_oma_outer_dbm_max = 0.7 - (-6.1) |
| tdecq_adjusted_budget_db | 5.4 | tx.oma_outer_minus_tdecq_dbm_min_er_ge_4_5 - rx.sensitivity_oma_outer_dbm_max = -0.7 - (-6.1). For a transmitter with ER below 4.5 dB the figure is 5.5 dB, from -0.6. |
| msa_channel_insertion_loss_db |  | The 100G Lambda MSA 100G-LR specification states the channel insertion loss allowance. No copy of the MSA document is held here, so the figure is left null rather than filled from memory. |

## Zmierzone partie

Brak opublikowanych pomiarów partii. Poniższe wartości to limity z karty katalogowej.

## Rejestr kompatybilności kodowań

Źródło: Compatibility list published on the Salumanus product page for this module, read 2026-09-17. This is NOT the GBC Photonics coding register snapshot used for Q28SSLOLQE010CGP: there are no register row ids behind these rows, and no lab or field confirmation is held for any of them. Every host row is therefore status=untested. Three of the seven entries carry a part number. Snapshot 2026-09-17.

| Producent hosta | Numer części OEM | Status | Uwagi |
|---|---|---|---|
| GBC Photonics | - | ✅ kompatybilny | Native coding, factory default. The product page labels this row 'ex. Cisco&Others' but gives no part number, as on the SWDM4 module. |
| Ciena | 160-9433-900 | ➖ nietestowany |  |
| Cisco | QSFP-100G-LR-S | ➖ nietestowany | This part is already listed in data/oem-modules/100gbase-lr4-qsfp28.json as a variant of LR4 with no coding in that register. It is not an LR4 part: it is single-lambda PAM4, which is what this module is. The coding lives here. |
| Edgecore | ET7402-LR1 | ➖ nietestowany |  |
| Extreme | - | ➖ nietestowany | Listed with no Extreme part number. |
| Juniper | - | ➖ nietestowany | Listed as a generic 100G QSFP28 port with no separate Juniper part number. |
| NVIDIA / Mellanox | - | ➖ nietestowany | Listed with no Mellanox part number. |

## Numery części OEM: 100G-LR1 QSFP28

OEM part numbers marketed for single-wavelength 100G over 10 km SMF (1310 nm, 53.125 GBd PAM4, LC duplex, host FEC required). The interface has three names in circulation — 100G-LR in the 100G Lambda MSA, 100GBASE-LR1 in IEEE 802.3cu Clause 140, and both in vendor catalogues — which is why Cisco's part is QSFP-100G-LR-S and Edgecore's is ET7402-LR1 for the same thing. relation=equivalent means the same single-wavelength 10 km link. Extreme, Juniper and NVIDIA / Mellanox appear in the coding register with no part number of their own, and so does the GBC row. Do not confuse these parts with 100GBASE-LR4: LR4 reaches the same 10 km with four 25G NRZ carriers and no FEC requirement, and the two do not interoperate.

| Producent hosta | Numer części OEM | Relacja | Kodowanie | Karta katalogowa | Uwagi |
|---|---|---|---|---|---|
| Ciena | 160-9433-900 | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Cisco | QSFP-100G-LR-S | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |
| Edgecore | ET7402-LR1 | odpowiednik | ➖ nietestowany | - | Part number taken from the vendor published compatibility list; OEM datasheet not yet linked. |

## Modele hostów z pasującymi portami

Models whose device-type definition lists 100GBASE-X QSFP28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Producent hosta | Kodowanie | Modele | Porty QSFP28 | Testowane |
|---|---|---|---|---|
| [Ciena](../hosts/ciena.md) | ➖ nietestowany | 7 | 70 | - |
| [Cisco](../hosts/cisco.md) | ➖ nietestowany | 54 | 814 | - |
| [Edgecore](../hosts/edgecore.md) | ➖ nietestowany | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ➖ nietestowany | 34 | 336 | - |
| [Juniper](../hosts/juniper.md) | ➖ nietestowany | 86 | 1826 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ➖ nietestowany | 10 | 248 | - |

## Rekordy testów

-
