# Q28SMM85QV010CGP - GBC Photonics QSFP28 100GBASE-SR4

> Oryginalne uwagi po angielsku. Labels translated, notes and free text kept in English (no native technical reviewer signed off yet).

QSFP28 SR4 850nm 100m MPO SINGLE RATE 100GbE Multi Mode VCSEL+PIN

- Źródło: [`data/modules/Q28SMM85QV010CGP.json`](../../../data/modules/Q28SMM85QV010CGP.json)
- Karta katalogowa: [v.200903.01](https://salumanusplus.com/img/Produkty_Dokumenty/modul-optyczny-gbcphotonics-modul-optyczny-qsfp28-sr4-850nm-100m-mpo-single-rat-2371-100000-20582.pdf) (retrieved 2026-09-17)
- Product page: https://gbcphotonics.com/en/qsfp28-100g/1418-qsfp28-sr4.html

## Karta katalogowa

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

## Wartości wyliczone (nie zmierzone)

| Value | Result | Basis |
|---|---|---|
| fec_link_budget_db | 2.6 | tx.launch_power_per_lane_dbm.min - rx.sensitivity_avg_dbm_max_fec = -8.4 - (-11.0) |
| uncoded_link_budget_db | -0.9 | tx.launch_power_per_lane_dbm.min - rx.sensitivity_avg_dbm_max_uncoded = -8.4 - (-7.5). Negative: at the worst-case end of the launch window the link does not close at all without RS-FEC, before any fibre or connector loss is counted. |
| ieee_channel_insertion_loss_db |  | IEEE 802.3bm Clause 95 states the channel insertion loss allowance for OM3 and OM4 separately. No copy of the standard is held here, so the figures are left null rather than filled from memory. |

## Zmierzone partie

Brak opublikowanych pomiarów partii. Poniższe wartości to limity z karty katalogowej.

## Rejestr kompatybilności kodowań

Źródło: GBC Photonics coding/compatibility register maintained by the vendor engineering team. Status meanings: compatible = coding released and in use; conditional = works with a documented restriction; untested = coding exists, no lab or field confirmation; incompatible = confirmed not to work. Rows marked vendor-published-list come from the vendor product page and have no register row behind them. Snapshot 2026-07-03.

| Producent hosta | Numer części OEM | Status | Uwagi |
|---|---|---|---|
| Arista | QSFP-100G-SR4 | ✅ kompatybilny | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Aruba (HPE) | 845966-B21 | ❌ niekompatybilny | Host requires a checksum that cannot be computed for this module. |
| Aruba (HPE) | JL309A | ⚠️ warunkowo | Host validates a serial-number based checksum. Modules are programmed to order for this host (lead time approx. 72 h); confirm availability before ordering. The register also carries an incompatible entry for another hardware or coding series of this part. |
| Broadcom | - | ✅ kompatybilny |  |
| Brocade | 100G-QSFP28-SR4 | ✅ kompatybilny |  |
| Cisco | QSFP-100G-SM-SR | ➖ nietestowany | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Cisco | QSFP-100G-SR4-S | ✅ kompatybilny | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Dell | - | ❌ niekompatybilny | Confirmed incompatible in the register; no reason recorded. |
| Dell | QSFP28-100G-SR4 | ✅ kompatybilny | Reported working at a customer site (GPL hardware series). The register also carries an incompatible entry for another hardware or coding series of this part. |
| ECI | OTR100Q28-SR4 | ✅ kompatybilny |  |
| Edgecore | ET7402-SR4 | ✅ kompatybilny | Tested on Edgecore AS9716-32D with both GPL and GPH hardware series; both link up. The register also carries an incompatible entry for another hardware or coding series of this part. |
| Emerge | - | ✅ kompatybilny |  |
| Extreme | 100G-QSFP28-SR4-I | ✅ kompatybilny | Works on Extreme X690, X695 and X870 after upgrading EXOS to 32.6.x or 32.7.x; identification is incomplete but the link works. The register also carries an incompatible entry for another hardware or coding series of this part. |
| GBC Photonics | Q28SMM85QV010CGP | ✅ kompatybilny | Native (factory) coding. |
| H3C | JL274A | ❌ niekompatybilny | Host requires a checksum that cannot be computed for this module. |
| Huawei | 02311GBW | ✅ kompatybilny | Status set on the basis of a compatibility document supplied by the customer's engineer (2022). |
| Huawei | 02313URQ | ✅ kompatybilny |  |
| Infinera | TOM-100G-Q-SR4 | ✅ kompatybilny | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Ixia | QSFP28-SR4-XCVR | ➖ nietestowany |  |
| Juniper | JNP-QSFP-100G-SR4 | ✅ kompatybilny | Status set on the basis of a compatibility document supplied by the customer's engineer (2022). The register also carries an incompatible entry for another hardware or coding series of this part. |
| Juniper | QSFP-100GBASE-SR4 | ✅ kompatybilny | Status set on the basis of a compatibility document supplied by the customer's engineer (2022). The register also carries an incompatible entry for another hardware or coding series of this part. |
| Nokia | 1AB474800004 | ✅ kompatybilny |  |
| NVIDIA / Mellanox | MMA1B00-C100D | ✅ kompatybilny | The register also carries an incompatible entry for another hardware or coding series of this part. |
| Palo Alto Networks | PAN-QSFP28-100GBASE-SR4 | ➖ nietestowany |  |
| Supermicro | TRX-100GbE-SR4-FIN | ➖ nietestowany |  |
| UfiSpace | - | ✅ kompatybilny | Tested at a customer site: hardware series GPH23 works; earlier series GPH21 showed link flapping. |
| ZTE | 033030600022 | ➖ nietestowany |  |

## Numery części OEM: 100GBASE-SR4 QSFP28

OEM part numbers marketed for 100GBASE-SR4 QSFP28 (4 x 25G parallel, 850 nm VCSEL, MPO, 70 m OM3 / 100 m OM4, RS-FEC required) and their nearest variants. relation=equivalent means the same IEEE PMD and reach; relation=variant means a different PMD, reach or temperature range and is listed to prevent wrong substitutions. Broadcom, Emerge and UfiSpace appear in the coding register for this module with no part number of their own and so have no row here.

| Producent hosta | Numer części OEM | Relacja | Kodowanie | Karta katalogowa | Uwagi |
|---|---|---|---|---|---|
| Alcatel-Lucent Enterprise | QSFP-100G-SR4 | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.al-enterprise.com/-/media/assets/internet/documents/omniswitch-aos-release-810r1-transceivers-user-guide-rev-a-en.pdf) | no coding for this exact part number in the register |
| Allied Telesis | AT-QSFP28-SR4 | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Arista | QSFP-100G-SR4 | odpowiednik | ✅ kompatybilny | - |  |
| Arista | QSFP-100G-SR4-E | wariant | · brak kodowania w rejestrze | - | vendor suffix (extended); confirm before substituting; no coding for this exact part number in the register |
| Arista | QSFP-100G-XSR4 | wariant | · brak kodowania w rejestrze | - | extended-reach SR4 (300 m class); different optics; no coding for this exact part number in the register |
| Aruba (HPE) | 845966-B21 | odpowiednik | ❌ niekompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| Aruba (HPE) | JL309A | odpowiednik | ⚠️ warunkowo | - |  |
| Brocade | 100G-QSFP28-SR4 | odpowiednik | ✅ kompatybilny | - |  |
| Cisco | QSFP-100G-SM-SR | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Cisco | QSFP-100G-SR4 | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Cisco | QSFP-100G-SR4-S | odpowiednik | ✅ kompatybilny | - |  |
| Dell | QSFP28-100G-SR4 | odpowiednik | ✅ kompatybilny | - |  |
| ECI | OTR100Q28-SR4 | odpowiednik | ✅ kompatybilny | - |  |
| Edgecore | ET7402-SR4 | odpowiednik | ✅ kompatybilny | [Karta katalogowa](https://www.edge-core.com/products/transceivers-switch/) |  |
| Extreme | 100G-QSFP28-SR4-I | wariant | ✅ kompatybilny | - | industrial temperature range version (-40 to 85 C); this module is 0 to 70 C |
| H3C | JL274A | odpowiednik | ❌ niekompatybilny | - | part number known only from the coding register; OEM datasheet not yet linked |
| H3C | QSFP-100G-SR4-MM850 | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-A | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-B-CM | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-CM | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-SR4-MM850-H | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | H3C alternate-source suffix of the same part; no coding for this exact part number in the register |
| H3C | QSFP-100G-eSR4-MM850 | wariant | · brak kodowania w rejestrze | [Karta katalogowa](https://www.h3c.com/en/d_202303/1807841_294551_0.htm) | extended-reach SR4 (300 m class); different optics; no coding for this exact part number in the register |
| Huawei | 02311GBW | odpowiednik | ✅ kompatybilny | - |  |
| Huawei | 02313URQ | odpowiednik | ✅ kompatybilny | - |  |
| Huawei | QSFP28-100G-SR4 | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Infinera | TOM-100G-Q-SR4 | odpowiednik | ✅ kompatybilny | - |  |
| Ixia | QSFP28-SR4-XCVR | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Juniper | 740-061405 (JNP-QSFP-100G-SR4) | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Juniper | QSFP-100G-SR4-C | odpowiednik | · brak kodowania w rejestrze | - | no coding for this exact part number in the register |
| Juniper | QSFP-100G-SR4-T2 | wariant | · brak kodowania w rejestrze | - | vendor temperature/tier suffix, confirm before substituting; no coding for this exact part number in the register |
| Juniper | QSFP-100GBASE-SR4 | odpowiednik | ✅ kompatybilny | - |  |
| Nokia | 1AB474800004 | odpowiednik | ✅ kompatybilny | - |  |
| NVIDIA / Mellanox | MMA1B00-C100D | odpowiednik | ✅ kompatybilny | - |  |
| Palo Alto Networks | PAN-QSFP28-100GBASE-SR4 | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Supermicro | TRX-100GbE-SR4-FIN | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| ZTE | 033030600022 | odpowiednik | ➖ nietestowany | - | part number known only from the coding register; OEM datasheet not yet linked |
| Zyxel | QSFP100G-SR4 | odpowiednik | · brak kodowania w rejestrze | [Karta katalogowa](https://www.zyxel.com/global/en/products/switch/fiber-transceiver-accessories-fiber-accessory/specifications) | no coding for this exact part number in the register |

## Modele hostów z pasującymi portami

Models whose device-type definition lists 100gbase-x-qsfp28 ports (netbox devicetype-library). A row means: port type matches and a coding for this vendor exists in the register. It is not a test result; tested models are in the test records.

| Producent hosta | Kodowanie | Modele | Porty | Testowane |
|---|---|---|---|---|
| [Arista](../hosts/arista.md) | ✅ kompatybilny | 143 | 2963 | - |
| [HPE / Aruba](../hosts/hpe-aruba.md) | ⚠️ warunkowo | 22 | 174 | - |
| [Cisco](../hosts/cisco.md) | ✅ kompatybilny | 54 | 814 | - |
| [Dell](../hosts/dell.md) | ✅ kompatybilny | 11 | 99 | - |
| [Edgecore](../hosts/edgecore.md) | ✅ kompatybilny | 8 | 82 | - |
| [Extreme Networks](../hosts/extreme.md) | ✅ kompatybilny | 34 | 336 | - |
| [Huawei](../hosts/huawei.md) | ✅ kompatybilny | 20 | 192 | - |
| [Infinera](../hosts/infinera.md) | ✅ kompatybilny | 1 | 12 | - |
| [Juniper](../hosts/juniper.md) | ✅ kompatybilny | 86 | 1826 | - |
| [NVIDIA / Mellanox](../hosts/nvidia-mellanox.md) | ✅ kompatybilny | 10 | 248 | - |
| [Nokia](../hosts/nokia.md) | ✅ kompatybilny | 8 | 246 | - |
| [Palo Alto Networks](../hosts/palo-alto.md) | ➖ nietestowany | 19 | 86 | - |
| [UfiSpace](../hosts/ufispace.md) | ✅ kompatybilny | 4 | 67 | - |

## Rekordy testów

-
