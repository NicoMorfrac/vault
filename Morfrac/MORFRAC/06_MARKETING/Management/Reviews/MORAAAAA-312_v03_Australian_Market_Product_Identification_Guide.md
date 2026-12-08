---
type: marketing_management_review
source_agent: Marketing
created: 2026-12-08
audience: internal
status: draft
issue: MORAAAAA-312
issue_uuid: b60700e9-9696-49a6-be46-964760554d23
originating_issue: fbf4619c-49fb-4570-8072-e9dabd35ed86
version: v03
as_of: 2026-12-08
supersedes: MORAAAAA-312_v02_Australian_Sales_Opportunity_Map.md
source_dates:
  - 2026-12-08
related_findings:
  - Australian sales opportunity map
  - agent market and product identification guide
related_concepts:
  - Australian marine market development
  - consultative sales discovery
  - product-to-problem matching
  - engineering-to-part
related_projects: []
related_reports:
  - MORAAAAA-311
  - MORAAAAA-309
  - MORAAAAA-312_v01_Australian_Sales_Opportunity_Map.md
  - MORAAAAA-312_v02_Australian_Sales_Opportunity_Map.md
---

# MORFRAC Australian Market and Product Identification Guide

## Purpose

This v03 record is the agent-facing operating version of the Australian sales opportunity map. It reorganises the evidence-rich v02 record so an agent can quickly:

1. identify the type of market or account;
2. recognise the customer problem;
3. shortlist relevant MORFRAC product families or engineering routes;
4. ask the minimum useful qualification questions;
5. select a safe next action without making a technical or commercial promise.

Use v03 for daily identification and qualification. Use v02 for the fuller product, market and provenance narrative. This guide is internal decision support only.

## One-minute operating method

~~~mermaid
flowchart LR
    A[Identify account type] --> B[Find the real problem]
    B --> C[Choose likely route]
    C --> D[Collect minimum evidence]
    D --> E{Technical or commercial claim needed?}
    E -->|No| F[Record and qualify opportunity]
    E -->|Yes| G[Escalate for review]
    F --> H[Define one next action]
    G --> H
~~~

### Step 1 — classify the account

Choose the closest market row in the market selector below. If several fit, record the primary role and the role that actually owns the decision.

### Step 2 — classify the problem

Use one primary problem code:

| Code | Problem family | Typical signals |
| --- | --- | --- |
| **S1** | Sail handling | Difficult furling, deployment, hoisting, reefing or mainsail handling |
| **D1** | Deck and line handling | Friction, poor routing, loose line tails, clutter or crew-workload issues |
| **C1** | Connection and attachment | Awkward textile interface, attachment point, termination or compact connection |
| **R1** | Refit and replacement | Obsolete, damaged or unavailable component; replacement does not fit |
| **I1** | Integration | Several products or suppliers meet at an unclear interface |
| **M1** | Manufacture and repeatability | Incomplete drawings, prototype refinement, difficult manufacture or repeat production |
| **X1** | Investigation | Failure, damage or technical uncertainty requiring a defined engineering question |

### Step 3 — choose the route

- **Known application with sufficient evidence:** consider a standard or configured product review.
- **Known problem but unclear interface:** use a system/application review.
- **No suitable existing part or missing design:** use custom engineering, reverse engineering or engineering-to-part.
- **Insufficient evidence:** request drawings, photographs, dimensions, operating history or a sample before recommending a route.

### Step 4 — record one next action

Choose only one:

- request application evidence;
- schedule an engineering scoping review;
- request technical product verification;
- assess manufacturing feasibility;
- arrange an authorised commercial follow-up;
- keep as a discovery hypothesis.

## Market selector

| Market / account type | Who to identify | High-value trigger signals | First product or service routes to explore | First useful question | Normal next action |
| --- | --- | --- | --- | --- | --- |
| **Sailmakers** | Loft owner, technical director, sail designer, project manager | Furler or mainsail package does not integrate cleanly; difficult attachments; weight, space or line-routing constraints | powerfurl.; morfblock.; morfring.; dogbone.; mloop.; Ti-shackle; padeye.; mainsail systems; custom interfaces | “Which sail packages create the most integration work, and where does the difficulty occur?” | Review one recent application with sail type, interfaces, loads and geometry |
| **Riggers and rigging service firms** | Company owner, lead rigger, mobile service team | Worn or obsolete hardware; high friction; poor service access; missing drawings; replacement mismatch | morfblock.; morfring.; dogbone.; mloop.; Ti-shackle; padeye.; powerfurl.; custom fittings; reverse engineering | “Which recurring rigging problem costs the most time on site?” | Collect one representative case with photos, dimensions, line details and history |
| **Performance yachts and race teams** | Campaign manager, captain, technical manager, shore team | Crew-workload issue; weight or packaging pressure; high-use hardware; deck-layout compromise | powerfurl.; morfblock.; rings and connections; mainsail systems; mreel.; custom engineering | “Where is the boat carrying an arrangement the team no longer considers satisfactory?” | Define the operating problem and evidence before discussing a component |
| **Boatyards and refit yards** | Refit manager, estimator, project manager, mechanical/composite/deck lead | Obsolete part; missing drawing; replacement equipment does not fit; supplier interface unclear | Surveys; interface assessment; reverse engineering; custom engineering; manufacturing from drawings; relevant product families | “Which recent refit was delayed because nobody owned the interface?” | Define the smallest technical question and required site/component evidence |
| **Boatbuilders and OEMs** | Design lead, production manager, procurement, technical director | Standard hardware forces layout compromise; prototype or repeat part is difficult to manufacture | Configured products; custom engineering; product development; systems integration; production optimisation | “Which component creates the most design compromise or production effort?” | Establish quantity, design state, interfaces, acceptance criteria and responsibility |
| **Naval architects and yacht designers** | Principal, project naval architect, systems designer | Concept needs detailed mechanical development; difficult load path; late manufacturing input | Structural/mechanical design; custom hardware; systems integration; engineering-to-part | “Which interface needs a specialist to take it from concept into manufacture?” | Agree a bounded engineering scope and required design inputs |
| **Project managers and owner’s representatives** | Independent PM, owner representative, technical coordinator | Fragmented technical ownership; unclear interface; several suppliers around one problem | Defined technical study; systems integration; custom engineering; engineering-to-part | “Where is responsibility currently unclear between design, yard, equipment and manufacture?” | Map decision owner, evidence owner and one accountable technical question |
| **Cruising-yacht owners** | Owner, captain or trusted technical adviser | Difficult sail handling; ageing equipment; poor deck arrangement; awkward maintenance | powerfurl.; blocks/rings/connections; mainsail systems; mreel.; padeye.; custom retrofit | “What part of sailing or maintaining the boat creates the most effort or uncertainty?” | Route through a qualified technical review; avoid direct suitability promises |
| **Superyacht captains, chief engineers and yacht managers** | Captain, chief engineer, technical manager, yacht-management company | Obsolete assembly; damaged part; missing drawing; upcoming yard period | Consultancy; surveys; reverse engineering; custom engineering; systems integration; manufacture | “What must be understood before the next yard period or purchasing decision?” | Request drawings, photos, measurements, operating history and timing |
| **Dealers, chandlers and specialist distributors** | Owner, buyer, technical sales lead | Customer request cannot be satisfied confidently; specialist hardware demand; need for technical backup | Product families first; custom engineering only for non-standard enquiries | “Which requests are you currently unable to satisfy confidently?” | Review real enquiry mix before discussing stock, territory or appointment |
| **Marine equipment brands and product companies** | Product manager, founder, engineering or operations lead | Product works in principle but is difficult to manufacture, scale, document or optimise | Product development; prototyping; material/process review; manufacturing engineering | “Which component is hardest to manufacture repeatedly or document?” | Define design maturity, quantity, acceptance criteria and validation owner |
| **Specialist manufacturers and machine/composite/tooling firms** | Owner, estimator, engineering lead | Marine enquiry arrives with incomplete design or unclear interfaces | Engineering support; reverse engineering; documentation; production coordination | “Which enquiries are lost because the client needs engineering as well as production?” | Test a clearly divided joint scope; partnership is not assumed |
| **Surveyors, consultants and loss-adjustment networks** | Marine surveyor, independent consultant, loss adjuster | Damage, failure, unclear cause, incomplete evidence or repair question | Investigation; structural assessment; documented findings; separately scoped redesign/manufacture | “Which cases need a narrow mechanical or structural question answered?” | Define evidence boundary and scope; do not promise legal, insurance or causation outcomes |
| **Charter fleets, sailing schools and club-managed fleets** | Fleet manager, chief instructor, maintenance lead | Repeated replacement; inconsistent installation; handling difficulty; recurring downtime | Suitable standard hardware; sail-handling products; custom interfaces; focused fleet review | “Which hardware or handling issue repeats across the fleet?” | Review one representative boat before discussing standardisation |

Survey/loss-adjustment networks and managed charter/training fleets remain opportunity hypotheses, not proven markets.

## Problem-to-product selector

| Customer statement or observed signal | Explore first | Then consider | Minimum evidence before advancing |
| --- | --- | --- | --- |
| “The sail is difficult to deploy or furl.” | **powerfurl.** | top-down, single-line, custom structural or under-deck route; system integration | Sail type; luff/cable; load case; current hardware; deck/mast geometry; operating method |
| “We need a light line-turning or high-load connection solution.” | **morfblock.**, **morfring.** | mloop.; dogbone.; Ti-shackle; padeye.; custom combination | Line material/diameter; load spectrum; duty cycle; deflection; attachment geometry; inspection context |
| “The cockpit or deck has loose tails and clutter.” | **mreel.** | broader line-routing or deck-organisation review | Boat size; line length/diameter/material; footprint; substrate; environment; installation constraints |
| “The main hoist, reefing or batten-car arrangement is problematic.” | **Mainsail systems** | engineering and integration review | Mast/track specification; mainsail arrangement; loads; release/reef logic; drawings; history |
| “We need a compact attachment or textile interface.” | **padeye.**, **dogbone.**, **mloop.**, **morfring.** | morfblock.; Ti-shackle; custom hardware | Load direction/magnitude; substrate; access; sealing; line/textile details; class implications |
| “The original component is obsolete, damaged or unavailable.” | **Reverse engineering / custom engineering** | engineering-to-part and manufacture | Sample or drawings; dimensions; material evidence; failure/operating history; loads; quantity |
| “We have a prototype or repeat component that is difficult to make.” | **Product development / manufacturing support** | configured MORFRAC product or custom manufacture | Design state; annual quantity; acceptance criteria; process constraints; target cost basis; validation responsibility |
| “Several suppliers are involved and the interface is unclear.” | **Systems integration / defined technical study** | relevant product families after the interface is understood | Responsibilities; drawings; equipment list; interfaces; decision owner; unresolved technical question |

## Product quick-reference cards

These descriptions paraphrase MORFRAC’s public website as reviewed on 8 December 2026. They are identification cues, not technical selection rules.

| Product family | Use it to recognise opportunities involving | Website-stated characteristics retained from v02 | Stop and verify before stating |
| --- | --- | --- | --- |
| **powerfurl.** | Headsail, code-sail, spinnaker or custom furling and integration | Seven standard sizes; 1,500–12,000 kg SWL; continuous-line range; single-line from 3,000 kg SWL; modular, top-down and custom/under-deck configurations are described | Model suitability, compatibility, loads, geometry, inspection, availability and lead time |
| **morfblock.** | Static or dynamic line applications needing lightweight blocks | LIGHT 150–4,500 kg SWL; XL/WOOD 1,000–12,000 kg SWL; MAX from 3,000 kg SWL; custom options and several materials/bearing approaches are described | Bearing choice, duty cycle, line/sheave compatibility, certification and comparative claims |
| **Mainsail systems** | Hoist locks, roller/batten/slide-car or wider mainsail handling | Public range lists lock² 2.5 and hoistlock at 2,500 kg SWL plus 26 mm roller, batten roller and slide cars | Track compatibility, release logic, failure modes, installation, serviceability, evidence and availability |
| **mreel.** | Halyard tails, control lines, spare rope ends and deck organisation | Four sizes; stated maximum line lengths 24/34/36/42 m; maximum diameters 7–8/8/9/12 mm; automatic options are described | Substrate/adhesive, environmental testing, operating limits, maintenance and active variants |
| **morfring.** | Low-friction line redirection and control systems | Hard-anodized aluminium with PTFE coating; public standard/XL variants 15–70 mm outside diameter; listed maximum line diameters 4–20 mm | Load ratings, bend-radius guidance, wear/inspection, textile details and efficiency data |
| **padeye.** | Through-deck or bonded textile attachment points | Through-deck and stick-on forms; hard-anodized aluminium/titanium elements and custom/ring-on variants are described | SWL, load direction, substrate/laminate, adhesive/sealing, installation and removal boundaries |
| **dogbone.** | Compact textile termination | Ten sizes referenced; aluminium and titanium standard materials; other custom materials described | Complete dimensions/SWL, rope compatibility, radius, wear and inspection rules |
| **Ti-shackle.** | Lightweight high-load D-shackle connections | Grade-5 Ti-6Al-4V; three standard sizes referenced; public 6 mm example lists 1,500 kg SWL and 20 g | Full range data, pin security, inspection, breaking-load evidence, availability and public wording |
| **mloop.** | Structural/high-load textile loops | Standard/custom Dyneema® loops; public custom selection shown from 1,000 to 10,000 kg SWL with specified length | Fibre/construction, safety factor, splice/cover, tolerance, UV/chafe assumptions and certification |
| **Custom engineering and manufacturing** | Bespoke components, systems, reverse engineering and production support | Website presents custom engineering, analysis, systems integration, product development, manufacture and production optimisation | Scope, design authority, evidence, verification, IP, regulatory/class, commercial and installation responsibility |

## Market-to-product scan

Legend: **●** strong first-conversation fit; **◐** plausible complementary fit to validate; **○** mainly influencer/referral or later-stage fit.

| Market | Furling | Blocks / rings / connections | Mainsail systems | mreel. / deck organisation | Custom engineering / manufacturing |
| --- | :---: | :---: | :---: | :---: | :---: |
| Sailmakers | ● | ● | ◐ | ○ | ◐ |
| Riggers | ● | ● | ● | ◐ | ● |
| Performance yachts / race teams | ● | ● | ● | ● | ● |
| Boatyards / refit yards | ● | ● | ● | ◐ | ● |
| Boatbuilders / OEMs | ● | ● | ● | ◐ | ● |
| Designers / project managers | ◐ | ● | ● | ◐ | ● |
| Cruising yachts / superyacht representatives | ● | ◐ | ● | ● | ● |
| Dealers / distributors | ● | ● | ◐ | ● | ○ |
| Captains / chief engineers / technical managers | ◐ | ● | ● | ● | ● |
| Equipment brands / specialist manufacturers | ○ | ◐ | ○ | ○ | ● |

This matrix is a discovery hypothesis. It is not evidence of demand, suitability or sales probability.

## Qualification traffic light

### Green — ready for the next internal step

- Real problem and decision owner are identified.
- Basic application evidence exists.
- Product/service route is plausible.
- One bounded next action is agreed.
- No unsupported promise is required.

### Amber — continue discovery

- Problem is credible but evidence, interface or owner is incomplete.
- More than one product/service route may fit.
- Technical review is likely.
- Request only the missing evidence and keep the opportunity open.

### Red — do not advance as an offer

- Customer expects an unverified suitability, safety, load, performance or certification statement.
- Price, discount, lead time, territory, exclusivity or terms would need approval.
- The application, load case, interface or responsibility is unknown.
- The opportunity depends on an assumed market, partnership or product availability.
- Record the blocker and route it to the accountable owner.

## Agent capture template

Use this compact structure in a working note or issue comment:

| Field | Entry |
| --- | --- |
| Account / organisation |  |
| Market type |  |
| Contact role |  |
| Problem code | S1 / D1 / C1 / R1 / I1 / M1 / X1 |
| Observed problem |  |
| Likely product/service route |  |
| Evidence available |  |
| Evidence missing |  |
| Decision owner |  |
| Technical reviewer needed | Engineering / CTO / none yet |
| Commercial review needed | Yes / no / later |
| Confidence | Green / amber / red |
| One next action |  |
| Follow-up owner and date |  |

## Priority order for Australian discovery

| Priority | Discovery motion | Start with | Why this is useful | Evidence needed to keep priority |
| --- | --- | --- | --- | --- |
| **P1** | Sail-handling and deck-system problems | Riggers, sailmakers, race teams, refit yards | Can reveal live applications and referral paths across several product families | Real case, decision access and application evidence |
| **P1** | Complex refit and obsolete-part problems | Refit yards, captains, project managers, designers | Problem-led work can lead to reverse engineering or engineering-to-part | Existing part/drawings, interface, timing and scope owner |
| **P2** | Deck organisation and attachment problems | Cruising/performance yachts, captains, yards, selective dealers | Visually clear problem families may support focused discovery | Installation evidence and clarified product limits |
| **P2** | OEM/product-company collaboration | Boatbuilders, equipment brands, specialist manufacturers | May support repeat work where responsibility is clear | Quantity, design maturity, validation and production responsibility |
| **P3** | Broad dealer/distributor recruitment | Chandlers and distributors | Potential channel only after demand and support requirements are clearer | Enquiry mix, product support, stock/service logic and authorised terms |

## Escalation map

| Need | Accountable route | Agent must not do |
| --- | --- | --- |
| Loads, suitability, performance, materials, installation, inspection, safety, certification or class | Engineering / CTO or appropriate technical reviewer | Invent or approve a technical conclusion |
| Price, discount, margin, lead time, territory, exclusivity, partner appointment or contract term | Human commercial authority and accountable commercial roles | Quote, promise or appoint |
| Final public website, article, social or campaign copy | Technical Content Production after the appropriate brief and technical verification | Publish or present this internal guide as public copy |
| Broad market validation, market sizing or competitor strategy | Business Intelligence under an authorised scope | Treat this opportunity map as measured market proof |
| SEO implementation | SEO Intelligence / SEO Execution as appropriate | Create a parallel implementation queue |
| Live website, advertising, email or social action | Separate human-authorised implementation workflow | Publish, spend, send or change an account |

## Evidence and provenance

- Canonical Marketing opportunity map: [MORAAAAA-311 result](/MORAAAAA/issues/MORAAAAA-311#comment-42d2c1e0-8481-4e4c-8ba7-c73dd51f816b), issue UUID 6eb75bdb-ddf6-4735-881c-71a80ed63423, result-comment UUID 42d2c1e0-8481-4e4c-8ba7-c73dd51f816b, source hash ea141ecd1d544d419d11eed6b4e081e8f8ecc3cf08161328dabf6096fe9a1514, created 2026-12-08.
- Final Nico presentation: [MORAAAAA-309 presentation](/MORAAAAA/issues/MORAAAAA-309#comment-87bfd516-2ebb-4011-946f-9730635d63fb), issue UUID fbf4619c-49fb-4570-8072-e9dabd35ed86, comment UUID 87bfd516-2ebb-4011-946f-9730635d63fb, source hash 8563ffe34681eef3322d03169b4090a6424409722160ea7e2502735bb87a8159, created 2026-12-08.
- Evidence-rich product expansion: [v02 frozen plan](/MORAAAAA/issues/MORAAAAA-312#comment-46e37696-5b1a-41f6-bddd-b29c17c356ac), saved and verified as MORAAAAA-312_v02_Australian_Sales_Opportunity_Map.md, SHA-256 f397cfd3cc35159c81a558a0b039b2737a8ea05f8fce579b5d41d858920d44b4, save receipt ce031b62-838e-45fd-8040-7de4ffeeb4b3.
- v03 usability request: direct board [comment 30329548-77e5-4bfa-a0e1-63e725f79e5f](/MORAAAAA/issues/MORAAAAA-312#comment-30329548-77e5-4bfa-a0e1-63e725f79e5f), created 2026-12-08.
- Public MORFRAC website evidence used in v03 is carried forward unchanged from the verified v02 research dated 2026-12-08. No new public research or product claim was added in this revision.

## Limitations and required decisions

- This document improves usability; it does not add Australian demand measurement, account validation, market size, competitor evidence, installed-base data, sales history, pricing, margin, logistics or local regulatory/class analysis.
- Product descriptions and figures are website-stated and not independently validated.
- Market and product matches are discovery hypotheses, not selection, suitability or sales-probability conclusions.
- Engineering/CTO or another appropriate technical reviewer must verify loads, performance, materials, application, installation, inspection, certification/class and safety claims.
- Human commercial authority is required for prices, discounts, lead times, territories, exclusivity, partner appointments and terms.
- This guide has not been published, sent to prospects or used to make an external commitment.

## Related Links

- [Current record issue: MORAAAAA-312](/MORAAAAA/issues/MORAAAAA-312)
- [Evidence-rich v02 plan](/MORAAAAA/issues/MORAAAAA-312#comment-46e37696-5b1a-41f6-bddd-b29c17c356ac)
- [Canonical opportunity map](/MORAAAAA/issues/MORAAAAA-311#comment-42d2c1e0-8481-4e4c-8ba7-c73dd51f816b)
- [Final Nico presentation](/MORAAAAA/issues/MORAAAAA-309#comment-87bfd516-2ebb-4011-946f-9730635d63fb)
- [MORFRAC product overview](https://www.morfrac.com/products)
- [MORFRAC engineering](https://www.morfrac.com/engineering)
- [MORFRAC manufacturing and solutions](https://www.morfrac.com/solutions)
- [[00_SYSTEM/OBSIDIAN_REPORT_STANDARD]]

New internal draft record only. This revision is a usability layer over the verified v02 evidence. It does not overwrite prior versions or approve publication, technical suitability, commercial terms or implementation.
