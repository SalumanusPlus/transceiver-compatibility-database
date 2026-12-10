# Q28SSLOLQD010CGP - GBC Photonics QSFP28 100GBASE-LR4

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 LR4 1310nm 10km LC SINGLE RATE 100GbE Single Mode DML+PIN

- Źródło: [`data/modules/Q28SSLOLQD010CGP.json`](../../../data/modules/Q28SSLOLQD010CGP.json)
- Karta katalogowa: [v.200903.01](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-lr4-1310nm-10km-lc-single-rat-2372-100000-20638.pdf) (retrieved 2026-09-18)
- [Strona produktu · GBC Photonics](https://gbcphotonics.com/en/qsfp28-100g/1472-qsfp28-lr4.html)

## Karta katalogowa

| Parameter | Value |
|---|---|
| Form factor / MSA | QSFP28 / QSFP28 MSA |
| Standard | 100GBASE-LR4 (IEEE 802.3 Clause 88 (100GBASE-LR4)) |
| Lanes x rate | 4 x 25.78 Gb/s (NRZ) |
| Transmitter / receiver | DML (DFB) / PIN + TIA array |
| Product page conflict | transmit wavelength — page says Długość fali TX: 1310 nm, datasheet says four LAN-WDM lanes at 1295.56, 1300.05, 1304.58 and 1309.14 nm; the datasheet is followed |
| Product page conflict | module type and transmission type — page says Typ modułu: Duplex; Typ transmisji: Duplex, datasheet says duplex LC receptacles, four LAN-WDM lanes multiplexed; the partly correct is followed |
| Fiber / reach | SMF / SMF 10000 m |
| Connector | LC duplex |
| DDM | yes |
| Case temperature | 0 to 70 °C |
| Supply voltage | min 3.135, typ 3.3, max 3.465 V |
| Power draw max | 3.5 W |
| Wavelength lane0 | min 1294.53, typ 1295.56, max 1296.59 nm |
| Wavelength lane1 | min 1299.02, typ 1300.05, max 1301.09 nm |
| Wavelength lane2 | min 1303.54, typ 1304.58, max 1305.63 nm |
| Wavelength lane3 | min 1308.09, typ 1309.14, max 1310.19 nm |
| TX signaling_speed_gbps_per_lane_typ | 25.78 |
| TX data_rate_variation_ppm | min -100, max 100 |
| TX lane_center_wavelengths_nm | lane0 {'min': 1294.53, 'typ': 1295.56, 'max': 1296.59}, lane1 {'min': 1299.02, 'typ': 1300.05, 'max': 1301.09}, lane2 {'min': 1303.54, 'typ': 1304.58, 'max': 1305.63}, lane3 {'min': 1308.09, 'typ': 1309.14, 'max': 1310.19} |
| TX total_avg_output_power_dbm_max | 10.5 |
| TX avg_launch_power_per_lane_dbm | min -4.3, max 4.5 |
| TX oma_per_lane_dbm | min -1.3, max 4.5 |
| TX inter_lane_launch_power_difference_oma_db_max | 5 |
| TX oma_minus_tdp_per_lane_dbm_min | -2.3 |
| TX tdp_db_max | 2.2 |
| TX smsr_db_min | 30 |
| TX avg_launch_power_off_transmitter_per_lane_dbm_max | -30 |
| TX rin_db_hz_max | -130 |
| TX reflectance_db_max | -12 |
| TX optical_return_loss_tolerance_db_max | 20 |
| TX extinction_ratio_db_min | 3.5 |
| TX extinction_ratio_note | 3.5 dB, against 4.0 dB on the EML sibling. The one optical figure where the two variants differ. |
| TX eye_mask | X1 0.25, X2 0.4, X3 0.45, Y1 0.25, Y2 0.28, Y3 0.4 |
| RX signaling_speed_gbps_per_lane_typ | 25.78 |
| RX damage_threshold_per_lane_dbm_min | 5.5 |
| RX lane_center_wavelengths_nm | identical to the transmit table |
| RX avg_receive_power_per_lane_dbm | min -10.6, max 4.5 |
| RX receive_power_oma_per_lane_dbm_max | 4.5 |
| RX sensitivity_oma_per_lane_dbm_max | -8.6 |
| RX electrical_upper_cutoff_frequency_ghz_max | 31 |
| RX electrical_cutoff_note | A 3 dB electrical upper cutoff per lane, a row the EML sibling's record does not hold. |
| RX stressed_sensitivity_oma_per_lane_dbm_max | -6.8 |
| RX optical_return_loss_db_max | -26 |
| RX los_assert_dbm_min | -25 |
| RX los_deassert_dbm_max | -12 |
| RX los_hysteresis_db_min | 0.5 |
| RX vecp_db_typ | 1.8 |
| RX j2_jitter_ui_typ | 0.3 |
| RX j9_jitter_ui_typ | 0.47 |

## Wartości wyliczone (nie zmierzone)

| Value | Result | Basis |
|---|---|---|
| oma_link_budget_db | 7.3 | tx.oma_per_lane_dbm.min - rx.sensitivity_oma_per_lane_dbm_max = -1.3 - (-8.6) |
| stressed_oma_link_budget_db | 5.5 | tx.oma_per_lane_dbm.min - rx.stressed_sensitivity_oma_per_lane_dbm_max = -1.3 - (-6.8) |
| ieee_channel_insertion_loss_db | 6.3 | IEEE 802.3 Clause 88, 10 km SMF at 1295-1310 nm. Carried from the EML sibling's record, which cites the same clause for the same PMD; this is a property of the standard and not of either module. |

## Zmierzone partie

Brak opublikowanych pomiarów partii. Poniższe wartości to limity z karty katalogowej.

## Rejestr kompatybilności kodowań

Źródło: Compatibility list published on the Salumanus product page for this module, read 2026-09-18. Nineteen entries, most with real OEM part numbers — the longest published list in this dataset and the only one that approaches a vendor register in size. It is still not one: no register row ids, no lab or field confirmation, so every host row is status=untested. **Do not read the EML sibling's register across.** Q28SSLOLQE010CGP is backed by the GBC coding register with thirty graded rows, and the two lists differ in both directions. The register carries nine vendors this page does not (Alcatel-Lucent, Aruba, Emerge, H3C, Intel, NVIDIA / Mellanox, Nokia, Palo Alto Networks, UfiSpace) and — more important for a buyer — it carries **two incompatible findings**, Ciena XCVR-Q10V01 and H3C JL275A, which a published list has no way of expressing. This page carries three entries the register does not: a Cisco ASR part number, Huawei 02312KDM and PacketLight. The page's raw text also contains the word "Ukryj", the Polish label of its own show/hide control. It is a user-interface artefact and is not a vendor; it is recorded here so that a later reader of the extract does not mistake it for one. Snapshot 2026-09-18.

| Producent hosta | Numer części OEM | Status | Uwagi |
|---|---|---|---|
| GBC Photonics | Q28SSLOLQD010CGP | ➖ nietestowany | Native coding, factory default. This row carries the module's own part number — the DML variant's, not the EML sibling's. |
| Arista | QSFP-100G-LR4 | ➖ nietestowany | Also in the EML sibling's vendor register, graded compatible there. |
| Ciena | XCVR-Q10V31 | ➖ nietestowany | Also in the EML sibling's register, graded compatible. Note that the register additionally carries Ciena XCVR-Q10V01 as **incompatible**; this published list names only the working part, so it warns of nothing. |
| Cisco | QSFP-100G-LR4-S | ➖ nietestowany | Also in the EML sibling's register, graded compatible. |
| Cisco | QSFP28-100G-LR4 | ➖ nietestowany | The page lists this under a separate CISCO ASR heading, not under CISCO. Recorded under the canonical vendor name with the platform distinction kept here: ASR-family routers are being offered a different part number from the QSFP-100G-LR4-S row above, which is a real coding distinction and not a duplicate. This part number does not appear against Cisco in the EML sibling's register at all. |
| Dell | QSFP28-100G-LR4 | ➖ nietestowany | Also in the EML sibling's register, graded untested there as well. |
| Dell | 407-BCDH | ➖ nietestowany | Also in the EML sibling's register, graded compatible. |
| Dell | 407-BCDH-I | ➖ nietestowany | Also in the EML sibling's register, graded compatible. The -I suffix is Dell's industrial-temperature variant; this module is commercial-temperature only, so the coding may exist while the temperature grade does not match. |
| Edgecore | ET7402-LR4 | ➖ nietestowany | Also in the EML sibling's register, graded compatible. |
| Edgecore | - | ➖ nietestowany | Listed as a generic 100G QSFP28 port with no separate Edgecore part number. A second Edgecore row alongside the named part above. |
| Extreme | 10403 | ➖ nietestowany | Also in the EML sibling's register, graded compatible. |
| Fortinet | FN-TRAN-QSFP28-LR | ➖ nietestowany | The page writes the vendor as FORTINET [FORTIGATE]; the bracket is the platform family, not part of the vendor name. Also in the EML sibling's register, graded compatible. |
| Huawei | 02311KNU | ➖ nietestowany | Also in the EML sibling's register, graded compatible. |
| Huawei | 02312BSS | ➖ nietestowany | Also in the EML sibling's register, graded compatible. |
| Huawei | 02312KDM | ➖ nietestowany | **Not in the EML sibling's register.** A Huawei part number this published list carries and the register does not. |
| Infinera | TOM-100G-Q-LR4 | ➖ nietestowany | Also in the EML sibling's register, graded compatible. |
| Juniper | 740-073859 (QSFP-100G-LR4-D) | ➖ nietestowany | Both Juniper identifiers. The EML sibling's register carries the same pair written the other way round, as QSFP-100G-LR4-D (740-073859), and grades it compatible. |
| MikroTik | Q28+31DLC10D | ➖ nietestowany | Also in the EML sibling's register, graded untested there as well. |
| PacketLight | - | ➖ nietestowany | Listed with no PacketLight part number. **Not in the EML sibling's register.** PacketLight appears only once elsewhere in this dataset. |

## Modele hostów z pasującymi portami

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Producent hosta | Kodowanie | Modele | Porty | Testowane |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ➖ nietestowany | 143 | 2963 | - |
| [Ciena](../hosts/ciena.md) | ➖ nietestowany | 7 | 70 | - |
| [Cisco](../hosts/cisco.md) | ➖ nietestowany | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ➖ nietestowany | 11 | 99 | - |
| [Edgecore](../hosts/edgecore.md) | ➖ nietestowany | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ➖ nietestowany | 34 | 336 | - |
| [Fortinet](../hosts/fortinet.md) | ➖ nietestowany | 15 | 126 | - |
| [Huawei](../hosts/huawei.md) | ➖ nietestowany | 20 | 192 | - |
| [Infinera](../hosts/infinera.md) | ➖ nietestowany | 1 | 12 | - |
| [Juniper](../hosts/juniper.md) | ➖ nietestowany | 86 | 1826 | - |
| [MikroTik](../hosts/mikrotik.md) | ➖ nietestowany | 6 | 28 | - |

## Rekordy testów

-
