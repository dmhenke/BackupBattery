# Backup Battery Systems for an Ambulatory Surgery Center: Code Review & Commercial UL 9540 Comparison

**Reference site:** Oculus Surgery Center, LLC — 214 W 1500 S, Ste 200, Bountiful, UT 84010 (same building as Utah Eye Centers, Ste 300). Utility: Rocky Mountain Power.

*Prepared December 9, 2026. This is a planning-level review. It is not an engineering design or legal opinion. Prices change frequently, and most commercial systems are sold by quote only.*

---

## 1. Bottom Line

1. **For a Utah-licensed ASC, a battery cannot legally replace the emergency generator.** Utah's ASC construction rule requires an **on-site emergency generator** ([Utah R432-13-5](https://www.law.cornell.edu/regulations/utah/Utah-Admin-Code-R432-13-5)). The operating rule repeats the requirement and sets generator testing intervals ([R432-500-26](https://www.law.cornell.edu/regulations/utah/Utah-Admin-Code-R432-500-26)). Two federal pathways allow battery-supplied emergency power for ASCs:
   - CMS S&C 07-21 allows batteries in ASCs only if they meet every Type 1 EES requirement and comply with NEC Article 700 and NFPA 111. CMS itself expects most ASCs will still need a generator ([CMS S&C 07-21](https://cms.gov/Medicare/Provider-Enrollment-and-Certification/SurveyCertificationGenInfo/Downloads/SCLetter07-21.pdf)).
   - CMS QSO-23-11 is a categorical waiver that allows NFPA 99-2021 alternate sources (battery, fuel cell, health-care microgrid) without a generator ([CMS QSO-23-11](https://www.cms.gov/files/document/qso-23-11-lsc.pdf)).

   Neither pathway overrides the Utah **licensing** requirement unless the state grants a variance.
2. **The ASC must have a Type 1 essential electrical system (EES).** Utah requires every licensed ASC to be equipped for general anesthesia ([R432-13-3](https://dlbc.utah.gov/wp-content/uploads/R432-13.pdf)). CMS (through NFPA 99-2012) requires a Type 1 EES wherever general anesthesia or electrical life support is used ([CMS S&C 07-21](https://cms.gov/Medicare/Provider-Enrollment-and-Certification/SurveyCertificationGenInfo/Downloads/SCLetter07-21.pdf); [Joint Commission FAQ](https://jointcommission.org/standards/standard-faqs/home-care/environment-of-care-ec/000001254)). This holds even though most cataract cases run under topical anesthesia or MAC.
3. **Where a battery does add value.** It works as a *supplement* to the generator:
   - **Zero-interruption ride-through** for operating-room equipment. The generator/ATS path is allowed up to 10 seconds to restore power; a dropout mid-phaco is the real clinical risk.
   - **Generator-hybrid operation** to reduce generator run hours and fuel during long outages.
   - **Demand-charge reduction** on the commercial tariff.
   - **Resilience for non-EES loads** such as HVAC, clinic, and IT.

   Those uses determine the right products, which are listed in Section 5.

---

## 2. What Is Known vs. Unknown About the Facility

| Item | Status |
|---|---|
| Entity | Oculus Surgery Center, LLC. Ophthalmology ASC; NPI enumerated Oct 2024 ([NPIScan](https://npiscan.com/npi/1982423943), [Incerto](https://incerto.ai/health/ascs/oculus-surgery-center-llc-8927)) |
| Affiliation | Mailing address is 4360 Washington Blvd, Ogden, the Utah Eye Centers–Mount Ogden address ([NPIScan](https://npiscan.com/npi/1982423943), [Intermountain directory](https://doctors.intermountainhealth.org/specialty/Comprehensive%20Ophthalmology/near/Bountiful%2C%20UT)). This suggests a common owner or operator with Utah Eye Centers (Ste 300) |
| Minimum ORs | Utah requires ≥ 2 Class C operating rooms ([R432-13-3](https://dlbc.utah.gov/wp-content/uploads/R432-13.pdf)) |
| **Unknown — needed before sizing** | (a) Existing generator: size (kW), fuel, and whether it is shared with Ste 300; (b) service voltage (208Y/120 vs 480Y/277); (c) 12 months of RMP 15-minute interval data; (d) EES load list (life safety / critical / equipment branches); (e) whether OR HVAC is on the equipment branch; (f) the landlord's position on a pad-mounted battery cabinet |

---

## 3. Regulatory Framework (Utah ASC)

| Requirement | Source | Effect on a battery |
|---|---|---|
| On-site emergency generator required | [R432-13-5(3)](https://www.law.cornell.edu/regulations/utah/Utah-Admin-Code-R432-13-5); [R432-500-26](https://www.law.cornell.edu/regulations/utah/Utah-Admin-Code-R432-500-26) | Battery can only supplement the generator |
| CMS Conditions for Coverage incorporate **NFPA 99-2012** and **NFPA 101-2012** | [42 CFR 416.44](https://www.ecfr.gov/current/title-42/chapter-IV/subchapter-B/part-416/subpart-C/section-416.44) | Type 1 EES with life safety, critical, and equipment branches |
| Batteries allowed as the EES source only if they meet all Type 1 requirements plus NEC 700 and NFPA 111 | [CMS S&C 07-21](https://cms.gov/Medicare/Provider-Enrollment-and-Certification/SurveyCertificationGenInfo/Downloads/SCLetter07-21.pdf) | Federally possible, but impractical at ASC scale and blocked by Utah rule |
| Categorical waiver to NFPA 99-2021: battery, fuel cell, or microgrid permitted without a generator | [CMS QSO-23-11](https://www.cms.gov/files/document/qso-23-11-lsc.pdf) | Requires formal election, a commissioning plan, recommissioning every 5 years, and a dedicated 90-minute backup for the microgrid controller. Utah licensing would still need a variance |
| Fire code: **2021 IFC** (Utah State Fire Code) | [Utah State Fire Marshal](https://firemarshal.utah.gov/applications-and-forms/current-code-books/) | IFC §1207 applies to lithium-ion ESS **> 20 kWh** ([Austin FD summary of 2021 IFC](https://www.AustinTexas.gov/sites/default/files/files/Fire/Prevention/Plans_Review/79189736_Stationary%20LiB%20ESS%20Plan%20Review%20Submittal_10172023.pdf)). Nonresidential units are limited to **50 kWh** with 3 ft spacing unless UL 9540A data supports otherwise ([UL](https://msc.ul.com/news/ul-9540-energy-storage-system-ess-requirements-evolving-meet-industry-and-regulatory-needs)). Indoor ESS rooms need rated separation, and 600 kWh is the indoor maximum quantity that triggers further review |
| One transfer switch is permitted if the EES load is ≤ 150 kVA | NFPA 99 ([EC&M](https://www.ecmweb.com/design/article/20894144/ambulatory-surgical-centers-and-emergency-power)) | Typical of a 2–3 OR ophthalmic ASC; simplifies the hybrid design |

**Practical siting conclusion.** The suite is on an upper floor of a multi-tenant building. An indoor lithium ESS above 20 kWh would require a dedicated fire-rated room under IFC §1207, which is unrealistic in a leased suite. The realistic options are:
- an **outdoor pad-mounted cabinet** (landlord approval required), or
- **point-of-use medical UPS units below 20 kWh each** inside the ORs.

---

## 4. Battery Roles and Illustrative Sizing

*These kW figures are placeholders to be replaced with interval-meter and branch-panel data. kWh nameplate ≈ usable kWh ÷ (0.90 depth of discharge × 0.95 conversion efficiency) ≈ usable × 1.17.*

| Role | What it covers | Illustrative load × time | Usable / nameplate | Fits |
|---|---|---|---|---|
| **A. OR ride-through** (highest clinical value) | Phaco/vitrectomy consoles, microscopes, monitors, anesthesia workstation, and OR lights through the generator transfer, or long enough to finish a case | ~3–5 kW per OR × 15–30 min | ≤ 5 kWh per OR | Online double-conversion medical UPS per OR, installed under NFPA 99 and the equipment manufacturer's guidance. Each unit stays under the 20 kWh IFC threshold. Check each console's manual: anesthesia workstations usually carry internal batteries, while many phaco consoles do not |
| **B. Critical-branch support / generator hybrid** | Life safety + critical branches; lets the generator start late or cycle | ~25 kW × 2 h | 50 / ~58 kWh | One 55–60 kWh commercial cabinet + 30 kW inverter (Sol-Ark L3 HVR-60 + 30K-3P-208V) |
| **C. Whole-suite resilience + demand management** | Adds OR HVAC (high air-change rates and humidity control are usually the dominant loads) and the clinic | ~75 kW × 4 h | 300 / ~350 kWh | Several L3 racks across 2–3 inverters, *or* one 480 V C&I cabinet (Sungrow 255CS ×1–2, Fortress eSpire Mini). Must be outdoors |

---

## 5. Commercial UL 9540 Systems Compared

| System | Capacity / power | Voltage | UL status (verify certificate) | Price seen | Notes |
|---|---|---|---|---|---|
| **Sol-Ark L3 HVR-60** (outdoor) / **L3 HV-40, HV-60** (indoor) | 61.44 kWh nameplate (55.3 usable) per HVR rack; 40.96 kWh HV-40. Up to 6 HVR racks (~369 kWh) per inverter; 30 kW (208 V) or 60 kW (480 V) inverters ([Sol-Ark](https://sol-ark.com/commercial-energy-solutions/l3-series-lithium-battery-energy-storage/hvr-outdoor-battery/), [datasheet](https://sol-ark.com/wp-content/uploads/2024/05/SK150-0021-008_L3_Series_208V_Datasheet.pdf)) | **208 V native** (30K) or 480 V (60K) | UL 9540 **3rd Ed.** system listing by SGS ([certificate](https://sol-ark.com/wp-content/uploads/2024/06/L3_HVR_UL9540_Certificate_of_Compliance.pdf)) | L3 HV-60 + 60K inverter: **~$26,400** (~$430/kWh incl. inverter, hardware only) ([The Solar Store](https://thesolarstore.com/products/sol-ark-l3-hv-60kwh-60k-commercial-indoor-energy-storage-system)) | Best fit for **Role B**. Native 208 V avoids a transformer. Generator-integration features are standard on Sol-Ark. 10-yr / 196 MWh warranty ([SES](https://www.solarelectricsupply.com/commercial-solar-systems/208v-commercial-battery-energy-storage-systems)) |
| **Pytes HV48100** (8S/12S indoor; SE outdoor with integrated suppression) | Up to 6 cabinets (240–360 kWh) per inverter | Pairs with Sol-Ark 60K-3P-480V, Solis 3-phase | **UL 9540 Ed. 3** for named inverter pairings ([Pytes guide](https://www.solar-electric.com/lib/wind-sun/pytes-hv-series-guide.pdf)) | Quote | Alternative battery on the Sol-Ark 480 V platform |
| **Fortress eSpire Nano** (FP-Nano-S12-O) | 61.44 kWh, outdoor, integrated HVAC and fire detection | HV DC; needs a compatible inverter | UL 1973, **UL 9540**, 9540A ([listing](https://www.solar-electric.com/fortress-power-fp-nano-s12-o-60kw-outdoor-battery-modular.html)) | **$37,320** battery only (~$607/kWh) | 10 yr / 70% at 8,000 cycles |
| **Fortress eSpire Mini 90** | 90 kW / 184 kWh (to 266 kWh; 532 kWh with 2 units) | **480 V**; 208 V needs a step-down transformer | UL 9540, 9540A, 1973, 1741-SB ([listing](https://www.solar-electric.com/fortress-espire-mini-90-ess-cabinet-outdoor-hybrid-energy-storage-system.html)) | Quote | Role C, all-in-one, if the building has 480 V service |
| **Sungrow PowerStack 255CS** | 125 kVA / 257 kWh, liquid-cooled, all-in-one | **480 V** | UL 9540, UL 9540A, NFPA 855/69 compliant ([datasheet](https://info-support.sungrowpower.com/application/pdf/2025/06/05/DS_20250416_ST255CS-2H-US_Datasheet_V1_EN.pdf)) | Quote | Grid-forming, black-start capable. Chinese manufacturer: check FEOC eligibility for the 48E credit (Section 6) |
| **Discover AES CAB-210** | 212 kWh nameplate / 209 kWh usable, outdoor | **208 V 3-phase** ([listing](https://www.solar-electric.com/discover-energy-system-cab-210hv-outdoor-ci-energy-storage-cabinet.html)) | UL 9540 status not stated in listing; **verify** | Quote | Role C option native to 208 V |
| **Enphase IQ Battery C80** *(pre-order; ships H1 2027)* | 80 kWh usable; **33 kVA @ 208 V** or 40 kVA @ 480 V; scales to 2 MWh ([Solar Power World](https://www.solarpowerworldonline.com/2026/08/enphase-shipping-its-1st-commercial-batteries-in-2027/)) | 208 V or 480 V, AC-coupled | Announced as UL 3141 and **UL 9540A**; a **UL 9540 listing has not been announced** | Not published | 15 yr / 7,000 cycles ([pv magazine](https://www.pv-magazine.com/2026/08/25/enphase-enters-commercial-battery-storage-market-announces-iq-battery-c80/)). U.S.-made, stated FEOC-compliant. Do not specify until it is UL 9540 listed and shipping |
| *Light-commercial alternatives* | FranklinWH aPower 2 (supports 120/208 V; 15 kWh / 10 kW per unit) and EcoFlow OCEAN Pro (24 kW) | Single-phase only | UL 9540 | See residential report | Workable only for a single-phase subpanel, e.g., Role A/B loads on two legs of a 208 V service |
| *Out of scale* | Tesla Megapack and other utility-class containers | — | — | — | MWh-class; not appropriate for one suite |

---

## 6. Incentives and Economics (Business Owner)

- **Federal ITC (§48E).** Unlike homeowners, a business that owns a battery can still claim the investment credit. For systems under 1 MW the base credit is 30% ([SEIA](https://www.seia.org/initiatives/tax-policy)). The OBBBA placed-in-service deadline does not apply to storage ([SEIA fact sheet](https://seia.org/wp-content/uploads/2025/07/OBBB-fact-sheet_july-2025.pdf)). However, OBBBA **foreign-entity-of-concern (FEOC)** rules apply to storage projects starting construction after 2025 ([Deloitte summary](https://mn.gov/commerce-stat/energy/pay-resources/2_One%20Big%20Beautiful%20Bill%20%28OBBB%29%20Act%20%28H.R.1%29%20FINAL.pdf)). Have the tax advisor confirm eligibility for the specific make before purchase.
- **RMP Wattsmart Battery (commercial).** Residential and commercial incentives were revised **effective June 15, 2026** ([summary](https://grantedai.com/grants/wattsmart-battery-program-rocky-mountain-power-ea4bdcfb)). Get the current commercial schedule from RMP. Earlier program materials cited $600/kW for commercial batteries ([Utah PMN](https://www.utah.gov/pmn/files/877173.pdf)). Enrolling gives RMP dispatch rights, so the *reserved* state of charge for medical backup must be written into the enrollment.
- **Demand charges.** Peak shaving on the commercial tariff is the main recurring revenue stream for Roles B and C. Quantify it from 15-minute interval data before committing.

---

## 7. Recommendation

1. **Start with Role A.** An online medical-grade UPS in each OR addresses the dominant clinical risk at the lowest cost, with no fire-code battery room and no landlord negotiation. Have the biomedical engineer confirm runtime against each console's power draw.
2. **Add Role B if the interval data supports it.** A **Sol-Ark 30K-3P-208V + L3 HVR-60** (outdoor, UL 9540 3rd Ed.), coordinated with the existing generator and ATS by the electrical engineer of record.
   - Gives about 2 hours of critical-branch support, generator-hybrid operation, and demand shaving.
   - Hardware is roughly $30–40k before installation, 48E credit, and incentives.
3. **Pursue Role C or a generator replacement only if** Utah DHHS grants a variance from R432-13-5, *and* the facility elects the CMS QSO-23-11 waiver with full NFPA 99-2021 and NEC-2023 compliance documentation. Expect a microgrid-scale project (≥300 kWh, 480 V, commissioning agent) rather than a product purchase.

---

## 8. Finding UL 9540-Listed Commercial Systems

The sources are the same as in the residential report: **UL Product iQ** (category FTBW; UL Solutions certifications only) and the **CEC Solar Equipment Lists, Energy Storage System list**, which accepts any OSHA-recognized lab.

For commercial projects, also request two documents from each vendor: the **UL 9540A test report**, which the fire marshal will use under IFC §1207 to approve unit spacing and the >50 kWh cabinets, and a site-specific hazard mitigation analysis.
