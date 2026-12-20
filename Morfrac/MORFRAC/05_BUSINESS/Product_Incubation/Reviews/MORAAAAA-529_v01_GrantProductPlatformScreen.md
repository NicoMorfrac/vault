---
type: product_incubation_screen
source_agent: STRATEGIC/PRODUCT_INCUBATION
created: 2026-12-20
audience: internal
confidentiality: internal
status: working_analysis
issue_id: MORAAAAA-529
project_name: Market evaluation for new product
revision: v01
related_findings:
  - "[[MORAAAAA-99_Decisions_PrototypeGate]]"
  - "[[MORAAAAA-103_Bearing_BlockComparison]]"
related_concepts:
  - "[[Mooring Energy Management Node]]"
  - "[[Auxiliary-Mast Vibration Isolation Platform]]"
  - "[[Rigging Load-Event Witness Platform]]"
  - "[[Textile-Terminal Health Interface]]"
  - "[[Yard Load-Equalisation Plate Platform]]"
  - "[[Jury-Rig Load-Transfer Kit]]"
related_projects:
  - "[[LowFrictionSailHandlingSimplificationRetrofitKit]]"
  - "[[MORFRACBlockVsCompetitor]]"
  - "[[MORFRAC-B2B-Engineering-to-Manufacturing]]"
related_reports:
  - "[[2026-12-20_MORAAAAA-529_GrantProductPlatformScreen]]"
---

# Grant product-platform incubation screen

## Objective and boundary

Internal working screen of six R&D-rich marine hardware platforms for a 12-month demonstrator. This is not engineering sign-off, a cost/price assessment, a release recommendation, or authority for contact, spend, manufacture, or external disclosure.

Excluded from the screen: sail-handling/low-friction retrofit work, serviceability-risk-reduction offers, furling-boom partnerships or upgrades, bearing/block redesign, forward-hatch roller redesign, listed active-project themes, and generic engineering-to-manufacturing services.

## Evidence basis and limits

**Evidence.** The authorised active-project indices identify the low-friction sail-handling and block/bearing areas as existing work; the former lacks a complete numerical load case and is FAIL at its prototype gate, while the latter is an existing bearing-comparison theme. Public product pages confirm that installed mooring compensators, rig-tension gauges, textile terminals, mast vibration treatments, and lifting equaliser plates already exist. Sources were accessed 2026-12-20; dated internal records are cited below.

**Hypothesis.** No authorised evidence establishes user demand, addressable volume, willingness to pay, certification route, load spectrum, or MORFRAC manufacturing capacity for any platform below. Statements about buyer fit, novelty, and 12-month demonstrator scope are incubation hypotheses only.

**Duplicate-control limitation.** A list of existing Product Incubation reviews was requested but denied by scoped source control; this screen therefore cannot certify that no equivalent historical concept exists. The proposed titles and boundaries should be checked against the controlled concept index before any subsequent development record.

## Ranked screen

| Rank | Platform / classification | Intended user and buyer | Nontrivial novelty hypothesis | Manufacturing / integration leverage | Alternative baseline | 12-month decision |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Mooring Energy Management Node / MODULAR_SYSTEM | Cruising yachts; owners, yards, marina operators | Replaceable textile-energy cassette plus progressive mechanical load path and visual service-state indication, rather than a fixed rubber snubber | CNC body/pins, textile loops/cassettes, corrosion-resistant assembly; modular families by line class | EPDM/316 rope compensators are established | GO_AFTER_VALIDATION |
| 2 | Auxiliary-Mast Vibration Isolation Platform / NEW_PRODUCT | Cruising yachts with wind-generator/radar/antenna poles; builders and refit yards | Tuned, adjustable passive isolator cartridge with measurable mount transmissibility and replaceable damping element | CNC mounts/sleeves, elastomer sourcing, optional textile restraint; avoids electronics | Rubber-isolated or coated vibration-damping masts exist | GO_AFTER_VALIDATION |
| 3 | Rigging Load-Event Witness Platform / PLATFORM_TECHNOLOGY | Riggers, race teams, performance-cruising owners | Installed mechanical witness that records a threshold-load excursion without battery, app, or continuous electronics | Precision-machined housing, calibrated flexure/sacrificial indicator, sealed inspection window | Handheld rig-tension gauges measure setup tension; they do not establish the proposed installed event record | HOLD |
| 4 | Textile-Terminal Health Interface / PRODUCT_IMPROVEMENT | Textile-rigging installers and offshore racers | Replaceable chafe/UV inspection cartridge and controlled bend-radius interface integrated with an existing terminal geometry | Textile work, CNC/turned fittings, existing pin/eye interfaces; must not become a new standing-rigging certification claim | Textile terminals, lashing fittings, and resin-moulded terminals are established | HOLD |
| 5 | Yard Load-Equalisation Plate Platform / OEM_PRODUCT | Yacht yards, transport/loadmasters, lifting-equipment integrators | Compact multi-point equalisation plate with controlled articulation and traceable configuration keying for repetitive yacht-handling geometries | CNC plate/pins, textile soft lashing interfaces; OEM/integrator fit is more credible than direct retail | Equaliser plates and soft lashings are already used for yacht transport | HOLD |
| 6 | Jury-Rig Load-Transfer Kit / ACCESSORY | Offshore owners, professional riggers, safety-equipment distributors | Pre-engineered, reconfigurable textile-and-metal kit for temporary non-navigation load transfer after a rig incident | Textile loops, pins/dogbones, labelled configuration aids; high variant and liability burden | Emergency shroud kits and textile-rig fittings already exist | REJECT |

## Platform notes

### 1. Mooring Energy Management Node — GO_AFTER_VALIDATION

- **Problem / buyer hypothesis:** owners and marinas may seek lower snatch loading and a serviceable dockline subsystem without changing deck hardware.
- **Novelty baseline:** Ocean’s product uses EPDM compression with rope reeved through a device; commodity rubber snubbers also exist. The possible differentiator is not “a mooring compensator,” but a calibrated, replaceable energy-management cassette with an explicit service-state mechanism.
- **Main risks:** no verified mooring load spectrum; dynamic fatigue, rope heat/chafe, UV/salt ageing, fail-safe load path, misuse by incorrect reeving, and deck-fitting overload. It must not be described as load-rated until engineering review.
- **Minimum validation:** define one representative boat/line/environment envelope; bench cyclic-load comparison against an established compensator; measure displacement, peak load transmission, heat and rope damage; salt/UV ageing screen; define safe failure mode and inspection interval.
- **Evidence vs hypothesis:** competition is evidenced by Ocean and Sheridan pages; user pain, performance advantage, and repeatable manufacture are hypotheses.

### 2. Auxiliary-Mast Vibration Isolation Platform — GO_AFTER_VALIDATION

- **Problem / buyer hypothesis:** auxiliary mast vibration from wind-generator/radar/antenna installations can transmit noise and vibration into cruising vessels.
- **Novelty baseline:** eMarine markets vibration-absorbing mast treatment and rubber isolators; IstaBreeze sells a mast vibration damper. Differentiation must be a demonstrably tunable, serviceable mount platform—not an undifferentiated damper.
- **Main risks:** resonance can worsen at an untested frequency; corrosion, fatigue, installation geometry, stability of the attached device, and vessel-specific interfaces. No static or dynamic load claim is supportable yet.
- **Minimum validation:** select one non-safety-critical auxiliary mast use case; obtain a defined excitation/mass envelope; instrument baseline and prototype transmissibility on a bench rig; conduct salt-spray/UV and fatigue cycling; installation review by Engineering before any afloat test.
- **Evidence vs hypothesis:** installed vibration treatment/dampers are evidenced publicly; size of the buyer problem, tuning benefit, and MORFRAC fit are hypotheses.

### 3. Rigging Load-Event Witness Platform — HOLD

- **Problem / buyer hypothesis:** a rigger or performance owner may value evidence of a prior overload event between inspections.
- **Novelty baseline:** Spinlock offers mechanical and electronic rig-tension gauges for setup/measurement. An installed, no-power threshold witness is a distinct proposed function, but prior-art/IP mapping is absent.
- **Main risks:** calibration drift, false trips, reset/tamper, environmental sealing, installation-induced load alteration, legal interpretation of an “event,” and safety-critical misuse.
- **Minimum validation:** define a single rope or wire geometry and threshold; bench calibrate repeated cycles, temperature and salt exposure; test whether installation affects the rig line; perform patent/standards review before concept disclosure.
- **Evidence vs hypothesis:** existing gauges are evidenced; need for an installed witness and defensible novelty are hypotheses.

### 4. Textile-Terminal Health Interface — HOLD

- **Problem / buyer hypothesis:** textile-rig users may need a more inspectable, replaceable abrasion/UV interface at a terminal.
- **Novelty baseline:** Den-Ran, Armare, Colligo-channel products, and standard textile terminals demonstrate a crowded baseline. The only candidate novelty is a defined removable interface that preserves bend radius and exposes wear state.
- **Main risks:** fibre creep, hidden damage, local heat and abrasion, water retention, incorrect assembly, certification/liability, and competing lower-complexity solutions.
- **Minimum validation:** select one fibre/diameter/load envelope; compare bend radius, abrasion, water retention and cyclic strength against a baseline terminal; define inspection acceptance/rejection criteria; secure independent rigging/engineering review.
- **Evidence vs hypothesis:** textile-standing-rigging and terminal offerings are evidenced; the inspection gap and advantage are hypotheses.

### 5. Yard Load-Equalisation Plate Platform — HOLD

- **Problem / buyer hypothesis:** repeat yacht-yard or transport geometries may benefit from a compact, controlled equalisation interface that reduces configuration error.
- **Novelty baseline:** Peters & May publicly describes equaliser plates for multiple lifting points and soft lashings near yachts. The candidate would need configuration control/traceability and a repeatable interface, not another generic equaliser plate.
- **Main risks:** lifting-law and insurance exposure, every-vessel geometry variation, overload from unequal sling angles, traceability/calibration, proof testing, and extremely high consequence of failure.
- **Minimum validation:** select one non-production demonstrator geometry; derive load cases and acceptance criteria with qualified lifting/engineering review; perform controlled proof/fatigue testing only under an approved test plan; verify applicable compliance route before a product decision.
- **Evidence vs hypothesis:** equaliser-plate use is evidenced; the product gap and feasible controlled-use case are hypotheses.

### 6. Jury-Rig Load-Transfer Kit — REJECT

- **Reason:** emergency shroud kits and textile fittings already address the category, while vessel geometry, load paths, instructions, and safety liability drive excessive variants and support burden for a 12-month general platform. A generic kit would risk implying applicability where no verified load path exists.
- **What would change the result:** a tightly bounded OEM class application with known geometry, loads, installation responsibility, and an identified certification/insurance route.
- **Evidence vs hypothesis:** existing category offerings are evidenced; any commercial advantage is unsubstantiated.

## Cross-cutting feasibility and reuse

Potential leverage is limited to conceptual compatibility with CNC milling/turning, corrosion-resistant metal components, pins/dogbones, textile assemblies, and modular replaceable parts. This is not verification that components, suppliers, inspection capability, tolerances, material selection, or repeatable manufacturing are available. The existing bearing-block analysis is excluded and must not be reused as product-load validation.

## Minimum 12-month demonstrator sequence

1. **Months 0–2 — opportunity and novelty gate:** interview-free desk review only within authorised sources; define use case, competitor map, prior-art/IP screen, safety classification, and a single representative envelope.
2. **Months 2–4 — architecture gate:** documented interfaces, preliminary failure modes, load/geometry inputs, material candidates, inspection concept, and manufacturing route. No design release.
3. **Months 4–8 — controlled bench demonstrator:** non-commercial bench fixture, baseline comparator, instrumentation, cyclic/environmental screen, and recorded failure observations under an Engineering-approved test plan.
4. **Months 8–10 — design-for-manufacture/assembly review:** repeatability, tolerance chain, assembly error proofing, inspection burden, supplier capability, and scrap/rework hypotheses.
5. **Months 10–12 — decision package:** evidence-backed GO / HOLD / REJECT only after Engineering, manufacturing, and commercial review. No external trial, production, price, or release is authorised by this report.

## Recommended next actions and ownership

- **Product Incubation:** retain this screen as a working internal shortlist; do not instantiate a product concept until duplicate control is completed.
- **Engineering:** if the owner chooses either top-ranked platform, define one use envelope, load cases, failure modes, and test limits before any prototype work.
- **CNC Manufacturing / Workshop:** assess manufacturability only after architecture and test inputs exist.
- **Business Intelligence / Strategy:** establish evidence of user problem, buyer, alternatives, and commercial relevance; no market-size inference is made here.
- **Human owner:** choose whether one of the two GO_AFTER_VALIDATION candidates merits a scoped follow-on study. This is a later decision, not requested for this screen.

## Sources and dates

Internal authorised evidence:
- [[LowFrictionSailHandlingSimplificationRetrofitKit]] project index, accessed 2026-12-20; linked prototype gate is FAIL with zero complete numerical load cases.
- [[MORAAAAA-99_Decisions_PrototypeGate]], 2026-06-19, accessed 2026-12-20.
- [[MORFRACBlockVsCompetitor]] project index, accessed 2026-12-20; an active bearing/block comparison exists and is excluded.
- [[MORAAAAA-103_Bearing_BlockComparison]], 2026-07-24, accessed 2026-12-20.

Public baseline/alternative sources, accessed 2026-12-20:
- [Ocean Mooring Compensator](https://www.oceanfenders.com/products/ocean-accessories/ocean-mooring-compensator) — EPDM/316/PE-HD compensator.
- [Sheridan Marine mooring compensators](https://www.sheridanmarine.com/product/mooring-compensators) — rubber snubber category.
- [Spinlock Rig-Sense](https://www.spinlock.co.uk/en-GB/eur/products/rig-sense) and [Rig-Sense Pro](https://www.spinlock.co.uk/fr/row/products/rgs-pro-0520) — rig tension measurement baseline.
- [eMarine vibration-absorbing mast](https://emarineinc.com/pages/mast-absorbs-marine-wind-generators-vibration), published 2026-02-16, and [IstaBreeze vibration damper](https://istabreeze.us/vibration-damper/) — auxiliary-mast vibration alternatives.
- [DEN-RAN textile standing rigging](https://www.den-ran.com/en/textile-and-stainless-steel-cables/), [Armare terminal overview](https://static.armareropes.com/wp-content/uploads/2025/03/Armare_Cables_2025_Low_ENG.pdf#page=16), and [Technical Marine Supplies textile fittings](https://www.technicalmarinesupplies.co.uk/Products/textile-fittings) — textile-terminal baseline.
- [Peters & May superyacht transport brochure](https://www.petersandmay.com/wp-content/uploads/2023/10/superyacht-transport-brochure.pdf#page=9) — equaliser plates and soft lashings baseline.

## Related Links

- [[LowFrictionSailHandlingSimplificationRetrofitKit]]
- [[MORFRACBlockVsCompetitor]]
- [[MORFRAC-B2B-Engineering-to-Manufacturing]]
- [[MORAAAAA-99_Decisions_PrototypeGate]]
- [[MORAAAAA-103_Bearing_BlockComparison]]
