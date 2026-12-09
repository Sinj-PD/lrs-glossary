Lost in a herd of acronyms? CPH, CTS, SAM, NOR… we've rounded them all up in one place. 
Built from the Animal Domain ontology, earlier glossary versions and reference material in this space. Anything marked **(?)** is still a bit of a stray, so help us bring it home. Want the Markdown? Grab it from the repo or export this page in markdown. 
Spotted a mistake or a missing term? Hit **Suggest a change** below.

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · J · [K](#k) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · Q · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w) · X · Y · Z

### <a name="a"></a>A

- <a name="adare"></a>**Adare (now Mail Metrics)**: The supplier that prints cattle [passports](#passport) (Adare SEC, trading as Mail Metrics). [CTS](#cts) sends it batch files by [SFTP](#sftp); a [CDP](#cdp) print gateway is proposed to take over that handoff in phases ([shadow running](#shadow-running), controlled proof, live pass-through, hybrid, then no CTS feed).
- <a name="agent"></a>**Agent**: A delegated external user acting on behalf of the CPH Holder for a [holding](#holding); In [CTS](#cts) today, agents link to [keepers](#keeper) via a Government Gateway Agent ID. Early delegation requirements suggest that neither operations or APHA require delegates to be categorised as agents or those delegates that are not agents.
- <a name="aggregated"></a>**Aggregated / derived state**: A simplified overall status built from an Animal's parallel states (e.g. Alive + [Lost](#lost) + Restricted) for display. It is a view, never the source of truth.
- <a name="ahdb"></a>**AHDB**: Agriculture and Horticulture Development Board. Statutory levy board funded by farmers and manages GB pig traceability via [eAML2](#aml1).
- <a name="ahwp"></a>**AHWP**: Animal Health and Welfare Pathway. [Defra](#defra) directorate initiative (not an [ALB](#alb)) promoting a proactive, preventative approach to livestock health, welfare and biosecurity in England.
- <a name="alb"></a>**ALB**: Arm's Length Body. Bodies within the [Defra](#defra) group, including [APHA](#apha), [RPA](#rpa), [VMD](#vmd), [AHDB](#ahdb), EA and NE. They share [keeper](#keeper) and [holding](#holding) data.
- <a name="alpha"></a>**Alpha / Private Beta / Public Beta**: [GDS](#gds) delivery phases. Here: [Steel Thread](#steel-thread) = Alpha, [MVP](#mvp) = Private Beta, [MLS](#mls) = Public Beta.
- <a name="ames"></a>**AMES**: Animal Movement Enforcement System. Used by Local Authorities.
- <a name="aml1"></a>**AML1 / AML2 / eAML2**: Electronic (Animal) Movement Licence systems. AML1 (sheep) is decommissioned; AML2/eAML2 is still used for GB pig traceability and [LITP](#litp) aims to decommission it. Don't confuse with [AMLS](#amls).
- <a name="amls"></a>**AMLS / AMLS2**: Animal Movement Licensing System (AMLS2 is the current version). Holds common land links, showground and licence data. Being decommissioned, so its [common land](#common-land) and [standstill](#standstill) functions need a new home. Don't confuse with [AMES](#ames) or [AML2](#aml1).
- <a name="animal"></a>**Animal**: "An individual member of a livestock [species](#species) that is subject to identification and traceability requirements." It persists independently of the system recording it, its identifiers and devices, its [holding](#holding), its [keeper](#keeper), [movements](#movement) and regulatory processes. Livestock species kept as pets are in scope; fish, bees, and zoo, exotic or wild animals outside agreed species are not. Provisional definition pending Policy review.
- <a name="animal-collective"></a>**Animal Collective**: Animals managed or regulated as a group rather than individually (e.g. sheep without individual records, counted at Herd level). The existing canonical schema calls it "all animals of a specific [species](#species) on a site", which the drafts think is too narrow. Could mean herd, [flock](#herd), group, batch, consignment or [livestock unit](#livestock-unit); whether it's a business concept or a technical workaround is open. The domain scope also mentions an **Animal Group** with its own identifiers.
- <a name="animal-domain"></a>**Animal Domain**: The bounded context that owns what an Animal is, how it's identified, where it came from, its lineage and lifecycle condition. It references, but doesn't own, [Holdings](#holding), Parties, [Movements](#movement), Disease and Testing, Restrictions and [Markers](#marker). Boundary test: "Does the concept describe the Animal itself, or something involving the Animal?"
- <a name="animal-identifier"></a>**Animal Identifier**: The business identifier value for an Animal (e.g. UK123456789012), which may be official, replacement, previous, imported/foreign or temporary ([NTID](#ntid)). An Animal can have several over its life. "The Animal Identifier identifies the Animal; the [Identification Device](#identification-device) carries it. Neither is the Animal." Whether an identifier can ever be reassigned, or more than one be active, is open.
- <a name="animal-identity-document"></a>**Animal Identity Document**: A document from the relevant authority that records or evidences an Animal's identity or [registration](#registration): currently **Passport** and **NOR**. Has its own lifecycle (issue, replace, cancel, revoke, return); document status is separate from the Animal's state, so a cancelled document doesn't mean the animal is gone. Doesn't establish ownership. What a **Certificate of Registration** is remains an open question (?).
- <a name="animal-life-history"></a>**Animal Life History**: See [ELH](#elh). Phases are **Registration** (birth, import or other [animal registration](#import-registration)), **In-Life** (repeatable [movements](#movement), device replacements, loss episodes, disease tests, restriction periods, identity documents), **End of Life** and **Record Archived**.
- <a name="animal-lineage"></a>**Animal Lineage**: Biological parentage, recorded as links to other Animals: **Sire** (genetic father), **Genetic Dam** (genetic mother) and **Birth Dam** (carried and gave birth). The dams usually match but differ with embryo transfer; the Birth Dam is then a **Surrogate Dam**. Parents needn't be GB-registered. Separate from ownership and keeping.
- <a name="animal-name"></a>**Animal Name**: Optional name an Animal is known by. Not unique, can change, and never replaces the [Animal Identifier](#animal-identifier).
- <a name="apha"></a>**APHA**: Animal and Plant Health Agency. [Defra](#defra) executive agency safeguarding animal and plant health. [LITP](#litp)'s main stakeholder. A major consumer of livestock information, responsible for disease control, inspections and enforcement; operates [SAM](#sam).
- <a name="appeal"></a>**Appeal**: A [keeper](#keeper)'s challenge to a [NOR](#nor) or [late registration](#late-registration) decision. Logged on [HEAT](#heat) and a spreadsheet today; recorded against the [CPH](#cph) in the to-be.
- <a name="application"></a>**Application**: A request to register an animal (a calf birth). Not yet an animal record until validated and recorded.
- <a name="applications-in-suspense"></a>**Applications in suspense**: Applications that failed [CTS](#cts)'s overnight validation and wait for [back office](#back-office) to contact the [keeper](#keeper) and correct them. About 14,000 a year.
- <a name="arams"></a>**ARAMS**: Animal Reporting and Movement Service. Legacy system that historically managed sheep traceability ([movements](#movement) and [holding](#holding) registers).
- <a name="assisted-digital"></a>**Assisted Digital**: Support for users who can't use the digital service themselves, e.g. via helpdesk.

### <a name="b"></a>B

- <a name="ba"></a>**BA**: Business Analyst.
- <a name="back-office"></a>**Back Office / Front Office**: Internal staff-facing side ([Entra ID](#entra-id) sign-in) vs keeper-facing side (One Login with Defra Customer Identity sign-in).
- <a name="bacs"></a>**BACS**: Bankers' Automated Clearing Services. Current way (with cheque) [keepers](#keeper) pay for replacement [passports](#passport); GOV.UK Pay is proposed instead.
- <a name="barcode-labels"></a>**Barcode labels**: Labels [CTS](#cts) issues for [keepers](#keeper) to put on paper forms identifying animals.
- <a name="bau"></a>**BAU**: Business as usual. Terms used to describe how things are operated currently.
- <a name="bcms"></a>**BCMS**: British Cattle Movement Service. Part of [RPA](#rpa); maintains the GB bovine database and manages [CTS](#cts)/[HEAT](#heat). Runs the cattle [back office](#back-office) ([registrations](#registration), [passports](#passport), amendments, NORs, [I&E](#ie) processing), so it's often referred to as "Back Office" in the new system context. The proposed new name of this team will be **Livestock Reporting Service**.
- <a name="beid"></a>**BEID**: Bovine Electronic Identification. Introducing [EID](#eid) for cattle; seen as key to real-time reporting and decommissioning legacy systems.
- <a name="bia"></a>**BIA**: Business Impact Assessment. Assesses operational impact of a change on the [back office](#back-office) (e.g. [NOR](#nor), Ports).
- <a name="birth-registration"></a>**Birth registration**: Registering a calf in [CTS](#cts)/ the new Livestock Services . Must be done within 27 days of [DOB](#dob). The [ontology](#ontology) separates **Birth** (the biological event: Date or Year of Birth, place, birth dam, assisted/multiple birth, embryo transfer) from **Birth Registration** (the regulatory recognition of it).
- <a name="bo"></a>**BO**: Back Office. Internal staff (mostly [BCMS](#bcms)) who process, correct and support. Contrast with [Front Office](#back-office) (the keeper-facing service).
- <a name="bps"></a>**BPS**: Basic Payment Scheme. Former land-based farm subsidy, replaced by Delinked Payments in 2024. Explains why many [keepers](#keeper) know their [CRN](#crn)/[SBI](#sbi).
- <a name="breed"></a>**Breed**: Classification from a shared maintained list, applicable to a [species](#species) (e.g. Dexter, Aberdeen Angus). Hybrids are treated as separate breeds (e.g. Aberdeen Angus Cross); how crossbreeds are represented still needs agreement. "Unknown" differs from "not supplied".
- <a name="bse"></a>**BSE**: Bovine Spongiform Encephalopathy, a [TSE](#tse). Why cattle over 48 months may be tested at [death](#death).
- <a name="btb"></a>**bTB / TB**: Bovine tuberculosis. Major disease in England causing compulsory slaughter (eradicated in Scotland); the eradication programme targets [OTF](#otf) status by 2038. TB testing intervals and disease restrictions are held in [SAM](#sam).
- <a name="bvd"></a>**BVD**: Bovine Viral Diarrhoea. Cattle disease costing the UK sector about £61m a year. See also [PI](#pi).

### <a name="c"></a>C

- <a name="cads"></a>**CADS**: Central Animal Data Store. Cross-nation data store; the future common source of truth for animal data across England, Scotland and Wales. [MVP](#mvp) focuses on bovine data to enable [CTS](#cts) decommissioning; early livestock services run on CTS while CADS matures.
- <a name="cattle-api"></a>**Cattle API / Developer Hub / Keeper Auth (?)**: Product names from the knowledge pack. Their scope, owners and relationships (including whether Keeper Auth and [KRDS](#krds) are the same) are unverified.
- <a name="cbcg"></a>**cBCG**: Cattle Bacille Calmette-Guérin. The candidate cattle [TB](#btb) vaccine; its data must go into [SAM](#sam), which needs upgrades to hold it.
- <a name="ccmt"></a>**CCMT**: Customer Case Management Team. The [RPA](#rpa) team [BCMS](#bcms)/[AMLS](#amls) coordinate with on [CPH](#cph) issuance, [common land](#common-land) and similar.
- <a name="ccoe"></a>**CCOE**: Cloud Centre of Excellence. [Defra](#defra) [GIO](#gio) organisation in charge of infrastructure (outside of [CDP](#cdp)).
- <a name="cdm"></a>**CDM**: Canonical Data Model. Stage 5 of the [ontology](#ontology) lifecycle: the agreed standard representation (names, types, reference data) used to exchange data between products, APIs and events. Not a physical database model.
- <a name="cdp"></a>**CDP**: Core Delivery Platform. [Defra](#defra)'s AWS hosting platform that [KRDS](#krds) and the new Livestock Services run on.
- <a name="ced"></a>**CED**: Central Equine Database. UK horse [passport](#passport) database, available to [Defra](#defra), Passport Issuing Organisations, [FSA](#fsa), local authorities and police.
- <a name="cetas"></a>**CETAS**: Cattle Ear Tag Allocation Service. Legacy system replaced by [LUIS](#luis); [LITP](#litp) plans to archive its data before decommissioning.
- <a name="ci"></a>**CI / Defra CI**: Defra Customer Identity. [Defra](#defra)'s external identity service; sits between [GOV.UK One Login](#govuk-one-login) and Livestock front end services, and hosts the Trusted Third Party capability.
- <a name="cii"></a>**CII**: Cattle Identity Inspection. Cattle identification field visits; the CII database sends discrepancy markers to [CTS](#cts) overnight. **CII4** is the letter warning a [keeper](#keeper) their [inactive holding](#inactive-holding) will close in 14 days. Note: the [I&E](#ie) documents say "Cattle Identification Inspection".
- <a name="cl"></a>**CL**: [Common Land](#common-land) number (e.g. CL1), unique to each common.
- <a name="cla"></a>**CLA**: Core Livestock Application. System operated by [LI Ltd](#li-ltd) for [Defra](#defra) providing England sheep tracking; automatically creates digital records of reported sheep, goat and deer ([SGD](#sgd)) [movements](#movement). Also used, with the "Sheep Bureau", for sheep veterinary attestation.
- <a name="common-land"></a>**Common land**: Shared grazing land with a [CL](#cl) number and a 00-series [CPH](#cph). Three types: contiguous (walk on), non-contiguous (transported) and quasi-common (e.g. marshes). Cattle and sheep reporting differ today.
- <a name="competent-authority"></a>**Competent Authority**: The authority legally responsible for a regulatory function, e.g. receiving [registrations](#registration).
- <a name="cph"></a>**CPH**: County Parish Holding number. Nine-digit location identifier (format CC/PPP/HHHH) for land and buildings used to keep livestock, allocated by [RPA](#rpa). The key identifier for a [holding](#holding) and the scope for most access rules. Special series: 00-series for [common land](#common-land), 8000-series for slaughterhouses. CPH data is inconsistent across [SAM](#sam), [CTS](#cts) and SITI Agri.
- <a name="cph-holder"></a>**CPH Holder**: The person or organisation [SAM](#sam) records as [holding](#holding) authority for a [CPH](#cph); the primary [Steel Thread](#steel-thread) user. Overlaps heavily with [Livestock Owner](#livestock-owner) in SAM. The [ontology](#ontology) drafts stress that CPH Holder and [Keeper](#keeper) are **different roles**: the CPH Holder relates to the Holding/Site, the Keeper to a [Mark](#mark)/[Livestock Unit](#livestock-unit). One [Party](#party) can hold both.
- <a name="cpp-forms"></a>**CPP forms**: Cattle passport/paperwork form codes. **CPP9A** application for a replacement [passport](#passport); **CPP12** a paper source of calf birth applications (?); **CPP35** Notice of [Registration](#registration) issued when an animal can't get a passport; **CPP40** evidence form for Local Authority/Trading Standards [CTS](#cts) access; **CPP52** the current single-page A4 cattle passport.
- <a name="crn"></a>**CRN**: Customer Reference Number. [RPA](#rpa) identifier; at least half of [keepers](#keeper) or their delegates know theirs from subsidy claims. See also [SBI](#sbi).
- <a name="csc"></a>**CSC**: Customer Service Centre. A route [keepers](#keeper) use to make applications by phone.
- <a name="cts"></a>**CTS**: Cattle Tracing System. Legacy back-end built for [Defra](#defra) by IBM and used by [BCMS](#bcms) for GB cattle traceability (births, [movements](#movement), [deaths](#death), [passports](#passport)). Pre-internet design that can't support modern traceability such as [EID](#eid). [LIS](#lis) will replace it; it stays the [system of record](#system-of-record) during early LIS phases.
- <a name="cts-sis"></a>**CTS SIS**: Email service for cattle [keepers](#keeper) to report births, [movements](#movement) and [deaths](#death). Expansion unknown, per the ADU glossary itself. Appears as source "SIS" in Data Attributes.
- <a name="cts-ssl"></a>**CTS SSL / SSL**: (Cattle Tracing Service) Self-Service Line. Automated telephone and voice recognition channel for reporting births (applications), [movements](#movement) and [deaths](#death); run by Eckoh. Analysis recommends keeping it. Not the web security protocol.
- <a name="ctsm"></a>**CTSM**: Cattle Tracing Service Mainframe. The "green screen" version of [CTS](#cts) used by internal staff. Same thing the [I&E](#ie) documents call **CTS Main** (run through Attachmate Reflection).
- <a name="ctso"></a>**CTSO / CTS Online**: Cattle Tracing System Online. Current web service for [keepers](#keeper) and [agents](#agent) to record births (applications), [movements](#movement) and [deaths](#death). Being replaced by the [LIS](#lis) [Front Office](#back-office).
- <a name="ctsws"></a>**CTSWS / CTS WS**: Cattle Tracing System Web Services. Lets farm software and [third-party software](#third-party-software) suppliers submit to [CTS](#cts).
- <a name="cvo"></a>**CVO**: Chief Veterinary Officer. Lead government customer of livestock information, legally responsible for disease outbreak management; the UK CVO is the [competent authority](#competent-authority) for international trade.

### <a name="d"></a>D

- <a name="da"></a>**DA**: Devolved Administrations. Scottish, Welsh and Northern Ireland governments, responsible for animal health and welfare controls; they run their own traceability systems ([ScotEID](#scoteid), [EIDCymru](#eidcymru)).
- <a name="data-owner"></a>**Data Owner / Data Steward**: The Data Owner is accountable for, and approves, the agreed business meaning of a domain's data. Data Stewards and SMEs check operational correctness.
- <a name="ddc"></a>**DDC**: [BCMS](#bcms)'s document handling and scanning provider. Scans returned paper forms such as PPAFs.
- <a name="ddts"></a>**DDTS**: [Defra](#defra)'s Digital, Data and Technology Services. Manages [CADS](#cads) and receives encrypted data extracts.
- <a name="death"></a>**Death (fallen stock vs kill)**: On-farm death is "fallen stock"; slaughterhouse death is a "kill". Same event, different terminology. The [ontology](#ontology)'s candidate End of Life events are **Died on Holding**, **Killed on Holding**, **Killed at Abattoir** and **Presumed Dead** (not yet agreed). Moving to an abattoir is a [Movement](#movement); slaughter is a separate event. Date of Death and Date Death Reported can differ, as can place of death and carcass destination.
- <a name="decision-status"></a>**Decision status (ontology)**: Statuses given to each reviewed concept: **Agreed**, **Agreed with action**, **Needs evidence**, **Semantic conflict**, **Approved** ([Data Owner](#data-owner) accepts for use) and **Agreed not justified** (valid but not worth implementing yet).
- <a name="defra"></a>**Defra**: Department for Environment, Food and Rural Affairs. Owns policy and the [LITP](#litp) programme.
- <a name="delegation"></a>**Delegation**: Granting another user access to act for a [CPH](#cph). Only the CPH Owner can appoint a [Keeper Admin](#keeper-admin) or Agent Admin; delegation depth is limited.
- <a name="diva"></a>**DIVA**: Differentiating Infected from Vaccinated Animals. The diagnostic test approach ([DST-F](#dst-f)) needed for cattle [TB](#btb) vaccination.
- <a name="dob"></a>**DOB**: Date of birth. Drives the 27-day [registration](#registration) deadline.
- <a name="dpia"></a>**DPIA**: Data Protection Impact Assessment. Mandatory UK GDPR risk assessment; must be reviewed when the multi-species service goes live.
- <a name="draft-application"></a>**Draft application**: To-be feature letting a [keeper](#keeper) save an incomplete birth application (minimum: [ear tag](#ear-tag) and [DOB](#dob)) and finish later, with reminders.
- <a name="dsf"></a>**DSF**: Delivering Sustainable Futures. [APHA](#apha) programme transforming disease management capabilities.
- <a name="dst-f"></a>**DST-F**: [DIVA](#diva) Skin Test - Fusion (protein). The DIVA skin test for vaccinated animals; [SAM](#sam) needs upgrading to hold its results.

### <a name="e"></a>E

- <a name="ear-tag"></a>**Ear tag**: Official animal ID: UK + 6-digit [herd mark](#herd-mark) + check digit + 5-digit animal number. Numbers are issued through [LUIS](#luis). In the [ontology](#ontology) an ear tag is an [Identification Device](#identification-device) that carries the [Animal Identifier](#animal-identifier); it isn't the identifier itself.
- <a name="ehc"></a>**EHC**: Export Health Certificate. Needed before cattle can be exported.
- <a name="eid"></a>**EID**: Electronic Identification. A microchip in a tag or implant that identifies an animal; Also in the names of the devolved systems [ScotEID](#scoteid) and [EIDCymru](#eidcymru). In the [ontology](#ontology) an EID is one kind of [Identification Device](#identification-device).
- <a name="eidcymru"></a>**EIDCymru**: Wales' livestock [movement](#movement) system, currently for sheep, goat and deer movements.
- <a name="elh"></a>**ELH**: Entity Life History. The structured view of an Animal's life: [Registration](#registration) → In-Life → End of Life → [Record Archived](#record-archived). Describes business events, not system processes, and is distinct from audit history. (Expansion inferred from the standard SSADM term; the drafts only say "Animal ELH".)
- <a name="entitlement"></a>**Entitlement**: A user's right to access a particular [CPH](#cph) in a particular role. Mastered in [SAM](#sam); risk of drift if [LIS](#lis) [back office](#back-office) edits it.
- <a name="entra-id"></a>**Entra ID**: Microsoft identity service used for internal ([back office](#back-office)) sign-in; App Roles map to [LIS](#lis) roles.
- <a name="eo"></a>**EO / HEO**: Executive Officer / Higher Executive Officer. Civil service grades; [CTS](#cts) [MI](#mi) access is limited to them.
- <a name="etas"></a>**ETAS**: Legacy back office system used by [I&E](#ie) alongside [CTS](#cts) Main, a legacy tag allocation system subsumed by [LUIS](#luis).
- <a name="etm"></a>**ETM**: Ear Tag Manufacturer. Approved companies producing ear tags (currently cattle, sheep and goats).
- <a name="events-vs-state"></a>**Events vs state**: Events are the history of what happened to an Animal (birth, [registration](#registration), [movement](#movement), test); states are current conditions derived from them. States can run in parallel (an animal can be Alive, [Stolen](#lost) and Restricted at once), so there's no single state list. Corrections are audit history, not life events.
- <a name="export"></a>**Export**: An animal leaving the jurisdiction. Not biological [death](#death). Whether it's a [Movement](#movement) outcome, an End of Life event or both is still open, as is how a re-imported animal links to its old record.

### <a name="f"></a>F

- <a name="fci"></a>**FCI**: Food Chain Information. Information passed along the food chain; [keepers](#keeper) can enter it digitally (voluntarily) at [MVP](#mvp).
- <a name="fcp"></a>**FCP**: Farming and Countryside Programme. An [RPA](#rpa)/[Defra](#defra) programme developing the Single Front Door ([SFD](#sfd)) front-end experience for farmers, focused first on payments.
- <a name="field-visit"></a>**Field visit / inspection**: At least 3% of cattle [holdings](#holding) visited each year (random or risk-based), plus targeted visits.
- <a name="fmd"></a>**FMD**: Foot and Mouth Disease. Outbreak-duration modelling informed the [LITP](#litp) business case.
- <a name="fsa"></a>**FSA**: Food Standards Agency. Integrates with livestock data for farm-to-fork traceability; issues the 4-digit slaughterhouse number (called the [MHS](#mhs) number in [SAM](#sam)).

### <a name="g"></a>G

- <a name="gds"></a>**GDS**: Government Digital Service. Sets the service standards [LIS](#lis) must meet; also the [Alpha](#alpha)/Beta phase model.
- <a name="gio"></a>**GIO**: Group Infrastructure and Operations
- <a name="gmpp"></a>**GMPP**: Government Major Projects Portfolio. Top tier of government projects; [LITP](#litp) joined in 2024.
- <a name="government-gateway"></a>**Government Gateway**: Legacy sign-in used by [CTSO](#ctso), [agents](#agent) and LAs today. Only for migration or exceptions in [LIS](#lis).
- <a name="govuk-one-login"></a>**GOV.UK One Login**: The government sign-in for new external users, routed through [Defra CI](#ci). Replaces Government Gateway for new users.

### <a name="h"></a>H

- <a name="hauliers"></a>**Hauliers**: Transporters or haulage suppliers. Type 1 / Type 2 transporter authorisations depend on journey length (over 65km).
- <a name="heat"></a>**HEAT**: The [back office](#back-office) case management and call logging tool. Provides the audit trail of customer contact; separate from [CTS](#cts) and doesn't store attachments.
- <a name="herd"></a>**Herd / Flock**: Species-dependent words for a group of animals. **Semantic conflict awaiting business decision**: [MAPH](#maph)/MAHW propose a Herd as all animals of one [species](#species) on one [holding](#holding) (possibly several [Marks](#mark) and [Keepers](#keeper)); [APHA](#apha) proposes several Livestock Units per holding, each with its own Mark and Keeper. Affects animal counts, keeper responsibility, testing and restrictions. Check which meaning a source uses.
- <a name="herd-mark"></a>**Herd mark**: 6-digit code in the [ear tag](#ear-tag) identifying the [herd](#herd)/[holding](#holding) of origin. Mastered in [SAM](#sam). See also [Mark](#mark).
- <a name="hld"></a>**HLD**: High Level Design (technical document).
- <a name="holding"></a>**Holding**: Land and premises where animals are kept, identified by a [CPH](#cph). [SAM](#sam) data suggests "holding details" sometimes bundles several concepts (location, [livestock unit](#livestock-unit), [party](#party)). The [ontology](#ontology) says an Animal's link to a holding must always be named: **Birth Holding** (born at), **Registration Holding** (registered against), **Keeper's Holding** (normally kept at), **Current Holding** (currently held at) and **Death Holding** (died at). Registration Holding is not necessarily the current location, and whether Current Holding is mastered or derived from [movements](#movement) is undecided.
- <a name="hra"></a>**HRA / LRA**: High Risk Area / Low Risk Area. [TB](#btb) risk areas in England; testing intervals (6-monthly or annual) depend on the area.

### <a name="i"></a>I

- <a name="iat"></a>**IAT**: An [I&E](#ie) processing team that handles inspection failures and markers.
- <a name="ibtb"></a>**ibTB**: Interactive online map of [TB](#btb) breakdowns in England and Wales over the past 10 years.
- <a name="identification-device"></a>**Identification Device**: The physical means that carries or displays an [Animal Identifier](#animal-identifier): [ear tag](#ear-tag), electronic ear tag, microchip, bolus, tattoo, management tag, pastern band. Has its own states (allocated, applied, reserved, active, lost, damaged, removed, replaced, replicated, cancelled), separate from the animal's. Replacing a device doesn't normally change the identifier. Whether all devices can be called "tags" for users is open.
- <a name="ie"></a>**I&E**: Inspection and Enforcement. Teams that handle [field visit](#field-visit) results, markers, restrictions, referrals and prosecutions.
- <a name="il"></a>**IL**: Integration Layer, the feed layer [CADS](#cads) uses in early phases. Based on Mulesoft, but separate from the strategic [GIO](#gio) solution which is Dell Boomi.
- <a name="import-registration"></a>**Import registration / Animal registration**: The other two [registration](#registration) routes besides [Birth Registration](#birth-registration). Import registration records an animal entering the country (not moves between devolved administrations) and keeps its foreign identifier. Animal registration covers anything else (e.g. [NTID](#ntid) cases); its exact use isn't defined yet.
- <a name="inactive-holding"></a>**Inactive holding**: A [CPH](#cph) with no cattle activity for 12 months and no cattle present; may be closed after a CII4 letter.
- <a name="ipaffs"></a>**IPAFFS**: Import of Products, Animals, Food and Feed System (public). Relevant to ports and future integration.
- <a name="iqis"></a>**IQIS**: Document scanning and storage system for [BCMS](#bcms) (also spelled IQUIS).
- <a name="ish"></a>**ISH**: Identity Service Helper, also called the Strategic Auth Service. Checks a signed-in user is entitled to the [CPH](#cph) they act on.
- <a name="ivr"></a>**IVR**: Interactive Voice Response. The telephone reporting technology behind the Self-Service Line ([SSL](#cts-ssl)).

### <a name="k"></a>K

- <a name="kbt"></a>**KBT**: Knowledge Based Trading. Giving industry actionable information (health records, disease status) to support trading decisions.
- <a name="kbv"></a>**KBV**: Knowledge-based verification. Security questions [back office](#back-office) uses to confirm a caller's identity and authority over a [holding](#holding).
- <a name="keeper"></a>**Keeper**: The person responsible for animals day to day, legally required to report. In the [ontology](#ontology) drafts, Keeper responsibility attaches through a [Mark](#mark)/[Livestock Unit](#livestock-unit) ([Party](#party) → Keeper Role → Mark/Livestock Unit → Animal) and must not be inferred from the [CPH Holder](#cph-holder) or the animal's location. Whether a Keeper relates to a [Herd](#herd) or directly to an Animal is still open.
- <a name="keeper-admin"></a>**Keeper Admin**: A proposed root role for a [CPH holder](#cph-holder) or [keeper](#keeper) with admin rights for a [holding](#holding), appointed by the [CPH](#cph) Owner; may delegate to other keepers.
- <a name="krds"></a>**KRDS**: Keeper Reference Data Service. Consolidates keeper contact and address data in one repository. Project documents add that it aggregates [keeper](#keeper), [holding](#holding) and location data from [SAM](#sam), [CTS](#cts), [AMLS2](#amls) and [AMES](#ames), flags mismatches, and returns a user's SAM role per [CPH](#cph). 

### <a name="l"></a>L

- <a name="la"></a>**LA**: Local Authority. Includes Trading Standards; needs read access to traceability data for enforcement.
- <a name="late-registration"></a>**Late registration / late application**: A birth registered more than 27 days after [DOB](#dob). Non-compliant; results in a [NOR](#nor), not a [passport](#passport).
- <a name="ldm"></a>**LDM**: Logical Data Model. Stage 4 of the [ontology](#ontology) lifecycle: technology-independent entities, attributes, relationships, cardinality and business identifiers derived from the agreed ontology.
- <a name="lds"></a>**LDS**: [Livestock Data Service](#livestock-data-service) - the overarching name for [LITP](#litp)'s mission.
- <a name="let"></a>**LET / LFR markers**: [I&E](#ie) marker types on [CTS](#cts) records. Could mean Local Enforcement Team and Low Frequency Risk respectively (TBD).
- <a name="li-ltd"></a>**LI Ltd**: Livestock Information Limited. The original design-and-delivery joint venture and technology partner for [LITP](#litp), owned 85% by [Defra](#defra) and 15% by [AHDB](#ahdb). Developed the Livestock Information Platform and runs [CLA](#cla) and [LUIS](#luis); its earlier passport-printing designs are reused as lessons. 
- <a name="lip"></a>**LIP**: Livestock Information Platform. A previous incarnation of the multi-species platform developed by [LI Ltd](#li-ltd), recording [registrations](#registration), [movements](#movement), births and [deaths](#death). In July 2026 the decision was taken by [LITP](#litp) and [Defra](#defra) to bring development in house and rename the product.
- <a name="lis"></a>**LIS**: Livestock Information Service. A previous working name for a single modern service for all livestock [species](#species), and England's multi-species traceability platform replacing [CTS](#cts). Can be synonymous with [LIP](#lip).
- <a name="litp"></a>**LITP**: Livestock Information Transformation Programme. The [Defra](#defra) change programme transforming livestock traceability, sits within Defra's Europe, Biosecurity & Trade directorate.
- <a name="livestock-data-service"></a>**Livestock Data Service**: [LDS](#lds) - Is the new mission for [LITP](#litp).
- <a name="livestock-owner"></a>**Livestock Owner**: [SAM](#sam) business role mapped from SAM LIVESTOCKOWNER. Has authority over livestock data for a [CPH](#cph). Large overlap in SAM with [CPH Holder](#cph-holder) but can be a separate individual; not the same as owning the CPH (CPH Owner, the root SAM role). Separate again from owning the animals (see Owner (animal)).
- <a name="livestock-unit"></a>**Livestock Unit**: [APHA](#apha)'s concept of a recognised livestock management unit on a [Holding](#holding), each with its own [Mark](#mark), [Keeper](#keeper), [Species](#species), [Purpose](#purpose) and Usage. One holding can have several (e.g. a dairy unit and a beef unit). A [tCPH](#tcph) creates a new Livestock Unit; a [TLA](#tla) doesn't. Competes with the [MAPH](#maph)/MAHW meaning of Herd (see Herd / [Flock](#herd)); flagged as a [semantic conflict](#semantic-conflict) awaiting business decision.
- <a name="locode"></a>**LOCODE**: UN location code, used for ports (IATA codes for airports).
- <a name="lost"></a>**Lost / Stolen / Found**: Traceability events, not biological states. Lost = whereabouts unknown; Stolen = taken without authority (may carry a crime reference); Found = located after either, alive or dead. They set the animal's **Traceability Status**; an animal can be Alive and Stolen. A report followed by recovery is a **Loss Episode**. Being found doesn't restore [holding](#holding), [keeper](#keeper) or permissions.
- <a name="lrs"></a>**LRS**: Livestock Reporting Service. The new name for [BCMS](#bcms), the [RPA](#rpa) customer service team that manages the platform.
- <a name="luis"></a>**LUIS**: Livestock Unique Identification System (or Service). [LI Ltd](#li-ltd) service, replacing [CETAS](#cetas) and [ETAS](#etas), that issues unique tag numbers for sheep, goats and cattle. Tag orders flow overnight from LUIS into [CTS](#cts).

### <a name="m"></a>M

- <a name="maph"></a>**MAPH / MAHW (?)**: Business area or programme whose proposed definition of [Herd](#herd) (all animals of one [species](#species) on one [holding](#holding)) conflicts with [APHA](#apha)'s [Livestock Unit](#livestock-unit) model. Expansions not given in the drafts.
- <a name="mark"></a>**Mark (Herd Mark / Flock Mark)**: Identifier for a [herd](#herd) or [Livestock Unit](#livestock-unit), owned by a Livestock Keeper and associated with a [Holding](#holding). [Purpose](#purpose) and Usage are recorded against it at herd [registration](#registration). Mark ownership doesn't mean owning the animals; whether a Mark can span holdings is open.
- <a name="marker"></a>**Marker / restriction**: Flags [I&E](#ie) place on animals or [holdings](#holding) (e.g. inspection discrepancies, [WHR](#whr)) that limit [movement](#movement). In the [ontology](#ontology), Restriction is its own cross-domain concept: it can apply to Animals, Holdings, Collectives or Livestock Units, runs as a **Restriction Period** (applied → removed or expired), and its consequences are decided by Rules/Policy. Whether restrictions can apply to people or organisations is an open question.
- <a name="mhs"></a>**MHS**: Meat Hygiene Service (now part of [FSA](#fsa)). An "MHS number" identifies slaughterhouses.
- <a name="mi"></a>**MI**: Management information.
- <a name="mls"></a>**MLS**: Minimum Launch-able Service. The Public Beta phase after [Private Beta](#alpha) [MVP](#mvp) (view animals, births, [movements](#movement), [deaths](#death), plus a mature [back office](#back-office) capability or service wrap initially focussed on [CTSM](#ctsm) while the front end services back onto [CTS](#cts))
- <a name="movement"></a>**Movement**: Reporting an animal (or animals in a Collective) moving between [holdings](#holding): an **Off Movement** (departure) then an **On Movement** (arrival). In [MLS](#mls) scope. A separate domain from Animal; movement history may be used to derive Current Holding. Moving onto a holding doesn't assign the animal to a particular [Herd](#herd)/[Livestock Unit](#livestock-unit).
- <a name="msp"></a>**MSP**: Multi-Species Platform. The core technology [LITP](#litp) is developing to replace single legacy tracing systems across [species](#species). Closely overlaps with older names like [LIP](#lip)/[LIS](#lis).
- <a name="mvp"></a>**MVP**: Minimum Viable Product. The [Private Beta](#alpha) phase: first real transaction (register a calf birth).

### <a name="n"></a>N

- <a name="ndoms"></a>**NDOMs**: Notifiable Disease Outbreak Monitoring System. [APHA](#apha) disease management system that must be re-plumbed to work with the [CADS](#cads).
- <a name="nor"></a>**NOR / NoR**: Notice of [Registration](#registration). Issued instead of a [passport](#passport) (e.g. late or failed registration). The animal is recorded but can't move normally or enter the food chain. The form is CPP35. In the [ontology](#ontology) it's a type of [Animal Identity Document](#animal-identity-document), and must not be assumed to have the same regulatory effect as a passport.
- <a name="npv"></a>**NPV**: Net Present Value. Present value of benefits minus costs; all [LITP](#litp) options currently show a negative NPV.
- <a name="ntid"></a>**NTID**: Notice to Identify. Issued by Local Authorities or inspectors when an animal's identity can't be established; [I&E](#ie) manages NTID restriction cases against ear tags. Which temporary identifier and device such an animal carries is an open question.

### <a name="o"></a>O

- <a name="Official veterinarian"></a>**Official veterinarian**: (often called an Official Veterinarian or OV) is a qualified vet authorised by the government to carry out statutory, public-health, and regulatory veterinary work on its behalf. Duties include export & travel certification: Checking animals and signing official export health certificates or pet travel documents to meet destination rules; Disease control & farm testing: Carrying out statutory surveillance and testing, such as bovine tuberculosis (TB) skin testing, and helping spot or control notifiable diseases; Food safety & slaughterhouse checks: Inspecting live animals before slaughter and checking meat, hygiene, and animal welfare in slaughterhouses.
- <a name="olfg"></a>**OLFG**: One Login for Government Farming. Account agents need, with [Defra CI](#ci), after migration.
- <a name="ontology"></a>**Ontology**: The agreed business meaning of a domain's information (concepts, definitions, relationships, attributes), separate from how systems implement it. Existing systems are evidence, not the definition.
- <a name="ontology-and-delivery-lifecycle"></a>**Ontology and Delivery Lifecycle**: Nine-stage governance route: Draft Ontology → Domain Review → Agreement & Approval → [LDM](#ldm) → [CDM](#cdm) → Product Interpretation → Contract Design → Service Implementation → Conformance & Feedback, with gaps looping back to Domain Review.
- <a name="otf"></a>**OTF**: Officially TB Free. England's [bTB](#btb) target status, by 2038.
- <a name="owner"></a>**Owner (animal)**: In the [ontology](#ontology), ownership of an animal is its own [Party Role](#party), separate from keeping and from being [CPH Holder](#cph-holder). Not established by location, a [Mark](#mark) or a document.
- <a name="owner-vs-keeper"></a>**Owner vs keeper**: The animal owner, the [CPH](#cph) Owner and the [keeper](#keeper) can be different people. Check which one a document means.

### <a name="p"></a>P

- <a name="pab"></a>**PAB**: Portfolio Approvals Board. [Defra](#defra) governance body that reviews submissions.
- <a name="party"></a>**Party / Party Role**: A Party is a person or organisation, owned by the Party/[Keeper](#keeper) domain. A Party Role is the part it plays in relation to an Animal, [Mark](#mark) or [Holding](#holding): Keeper, Owner, [CPH Holder](#cph-holder), Veterinarian, Reporter. The [Animal Domain](#animal-domain) references roles rather than copying personal details.
- <a name="passport"></a>**Passport**: The cattle ID document (CPP52) needed to move animals or enter the food chain. A type of [Animal Identity Document](#animal-identity-document). Related processes: **amendment** (fix details), **reissue**, **replacement** (lost; CPP9A plus fee) and **revoke** (removed by enforcement). Printed by [Adare](#adare) from [CTS](#cts) batch files; CTS [marks](#mark) "Passport Produced" after its overnight run, before physical printing. LI's design used document states Pending → Sent to Print → Issued.
- <a name="pi"></a>**PI**: Persistently Infected, a [BVD](#bvd) status for an animal. Easily confused: in data-sharing documents PI means personal information.
- <a name="poc"></a>**POC**: Proof of concept.
- <a name="ppaf"></a>**PPAF**: Pre-Printed Application Form. Paper birth [registration](#registration) form for [keepers](#keeper) who opted for the paper service.
- <a name="presumed-dead"></a>**Presumed Dead**: Candidate end-of-life outcome for a lost or stolen animal that's never found. Not yet an agreed regulatory concept; who decides and after how long are open.
- <a name="purpose"></a>**Purpose / Usage**: Two related classifications. **Purpose** is why livestock are kept (e.g. Breeding); **Usage** is their production or operational use (e.g. Dairy). Recorded separately against the [Mark](#mark) ([herd](#herd) [registration](#registration)) and the Animal ([animal registration](#import-registration)), not inherited, and not tracked over time. Current codes are described as flawed. May be used to infer which [Livestock Unit](#livestock-unit) and [Keeper](#keeper) an animal belongs to.
- <a name="pvs"></a>**PVS**: Private Veterinary Practice/Services. Private vets who advise farmers and carry out tests.

### <a name="r"></a>R

- <a name="raci"></a>**RACI**: Responsible, Accountable, Consulted, Informed. Used to assign roles across the [ontology](#ontology) lifecycle.
- <a name="ras"></a>**RAS (?)**: Appears as "RAS teams" raising intelligence for targeted visits, and as "RAS data". Expansion not found.
- <a name="rbac"></a>**RBAC**: Role-Based Access Control. How England's multi-species traceability platform replacing [CTS](#cts) decides what each user can see and do.
- <a name="record-archived"></a>**Record Archived**: End of the information lifecycle for an Animal record, after retention requirements are met. Distinct from [death](#death) or [export](#export).
- <a name="registration"></a>**Registration**: Formal recognition of an Animal by the relevant authority. Separate from birth, identifier allocation and [tagging](#tagging), which can happen on different dates. Registration doesn't prove the animal is alive or where it is now. Records registration date, category (route), date received, authority, site and who registered it.
- <a name="replacement-vs-replica"></a>**Replacement vs replica (device)**: A replacement device is applied after loss or damage, normally carrying the same identifier; a replica is a duplicate of an existing device. How they differ, and when replacement means a new identifier, is an open question across [species](#species). Separately, for [passports](#passport) a **replacement** is an authorised new document, distinct from a reprint or failed-print retry.
- <a name="report-and-view-livestock-information"></a>**Report and View Livestock Information**: The new proposed name for the front-end service.
- <a name="rpa"></a>**RPA**: Rural Payments Agency. Pays farmers, applies penalties and fines, conducts inspections; allocates [CPH](#cph) numbers; [BCMS](#bcms) sits within it.

### <a name="s"></a>S

- <a name="s3"></a>**S3**: Amazon Simple Storage Service, the file store proposed on [CDP](#cdp) for the [passport](#passport) print service.
- <a name="sag"></a>**SAG**: The SAG database holds sheep and goat inspection results.
- <a name="sam"></a>**SAM**: [APHA](#apha)'s CRM and the [system of record](#system-of-record) for parties, [holdings](#holding) and their associations.
- <a name="sbi"></a>**SBI**: Single Business Identifier. [RPA](#rpa) customer identifier, used as a proxy to identify customers across ALBs.
- <a name="scoteid"></a>**ScotEID**: Scotland's livestock [movement](#movement) and traceability system; already captures [BVD](#bvd) vaccination and testing data.
- <a name="semantic-conflict"></a>**Semantic conflict**: Where genuinely competing interpretations of a term exist (e.g. [Herd](#herd) vs [Livestock Unit](#livestock-unit)). Recorded and escalated to the [Data Owner](#data-owner) or governance, not settled by majority vote; approval of affected definitions is held.
- <a name="sex"></a>**Sex**: Biological sex recorded using agreed codes. Separate from reproductive state (e.g. castration, infertility). Unknown, undetermined and not recorded may mean different things.
- <a name="sfd"></a>**SFD**: Single Front Door. [FCP](#fcp) initiative for one entry point to all farming services.
- <a name="sftp"></a>**SFTP**: Secure File Transfer Protocol. How [CTS](#cts) currently sends [passport](#passport) print batches to [Adare](#adare) (daily 7pm batch, 5pm [BCMS](#bcms) cutoff, per LI's 2025 note).
- <a name="sgd"></a>**SGD**: Sheep, Goat and Deer. [Species](#species) group being migrated onto the multi-species platform.
- <a name="shadow-running"></a>**Shadow running**: Phase 1A of the [passport](#passport) printing proposal: copying [CTS](#cts) print files to [S3](#s3) to observe them, while CTS keeps sending live orders to **Adare (now Mail Metrics)**. Shadow files must never be sent as live orders.
- <a name="sme"></a>**SME**: Subject Matter Expert. Reviews ontology concepts alongside Data Stewards.
- <a name="species"></a>**Species**: Industry common-name classification (cattle, bison, buffalo, sheep, goats, pigs, wild boar, deer), not scientific taxonomy. Governed as canonical reference data across services; the definitive in-scope list needs Policy approval.
- <a name="sps"></a>**SPS / EU SPS agreement**: Sanitary and Phytosanitary agreement between the UK and the EU, covering animal health, plant health and food safety rules so that agrifood goods can move with fewer border checks. [Defra](#defra)'s programme to implement it is in the [Alpha](#alpha) phase. Likely to affect livestock traceability, [export](#export) certification ([EHC](#ehc)) and ports. EUDP is the Programme name, their scope and impact on [LITP](#litp) to be confirmed.
- <a name="sro"></a>**SRO**: Senior Responsible Owner. The official accountable for a programme (named for [LITP](#litp) in the ADU glossary).
- <a name="standstill"></a>**Standstill**: Rule restricting [movements](#movement) off a [holding](#holding) for a period after animals arrive. Can be disapplied by [APHA](#apha) permit for quasi-commons.
- <a name="steel-thread"></a>**Steel thread**: The first thin end-to-end slice proving the architecture ([Alpha](#alpha)): In our case this took the form of a [CPH Holder](#cph-holder) signs in using [Defra CI](#ci) and views cattle on one [holding](#holding), backed by [CTS](#cts).
- <a name="submission-states"></a>**Submission states**: The outcome a user sees: accepted, rejected, pending, failed. "Accepted by [CTS](#cts) validation" doesn't mean "recorded in CTS"; a [passport](#passport) only follows once recorded.
- <a name="suspense"></a>**Suspense**: The [BCMS](#bcms) [back office](#back-office) control for cattle transactions that fail [CTS](#cts) overnight validation and can't be applied to the animal record. Failed items are held for investigation, correction and revalidation. There are three separate areas: **Applications in Suspense** (birth/[passport](#passport) applications, with Day 10 correspondence and Day 26 incomplete [registration](#registration) plus CPP35), **Amendments in Suspense** (passport/animal amendments) and **Movements in Suspense** ([movement](#movement)/[death](#death) notifications, with error codes ET [ear tag](#ear-tag), MT movement type, MD movement date, LC location/[CPH](#cph) and MR receipt date). Today it runs on MI-generated spreadsheets alongside CTS, [HEAT](#heat) and [IQIS](#iqis). A submitted correction counts as resolved only once it passes the next validation. The future approach is exception management in the back office workflow ("replace the capability, not the spreadsheet"). A zero-Suspense position at cutover isn't expected.
- <a name="system-of-record"></a>**System of record**: The authoritative source for a type of data: [CTS](#cts) for cattle (for now, [CADS](#cads) in future), [SAM](#sam) for parties and [entitlements](#entitlement).

### <a name="t"></a>T

- <a name="tagging"></a>**Tagging**: User-facing term for applying an [Identification Device](#identification-device) to an Animal (an **Identification Device Application**): records application date, reason (initial, replacement or replica), date received, where and by whom. Separate from [registration](#registration). [SGD](#sgd) systems call a related date "Identification Date".
- <a name="tcph"></a>**tCPH**: Temporary County Parish Holding. [CPH](#cph) for temporary use of land; needs an application form and an existing permanent CPH. Creates a separate [livestock unit](#livestock-unit); contrast with [TLA](#tla).
- <a name="tdug"></a>**TDUG**: Traceability Design User Group. Industry and devolved authority (Wales Scotland) representatives who validate and co-design with [LITP](#litp). Meet monthly
- <a name="third-party-software"></a>**Third-party software / farm software**: Commercial farm software that submits to [CTS](#cts) through CTS Web Services. Examples include Shearwell and Newline.
- <a name="tla"></a>**TLA**: Temporary Land Association. Links extra land to an existing [CPH](#cph) for a period without creating a new unit.
- <a name="tse"></a>**TSE**: Transmissible Spongiform Encephalopathies. Disease class (including [BSE](#bse)) linked to [movement](#movement), licence and zoning restrictions. A [death](#death) may trigger TSE testing; whether it's required is decided by the Animal (Disease and) Testing Domain using policy rules on [species](#species), age and circumstances, not by the [Animal Domain](#animal-domain).
- <a name="tsess"></a>**TSESS**: An [I&E](#ie) data supply and reporting team/extract, probably [TSE](#tse) surveillance related. Expansion not found.
- <a name="ttp"></a>**TTP**: Trusted Third Party. [Defra CI](#ci) capability recommended for Local Authority access.

### <a name="u"></a>U

- <a name="ucd"></a>**UCD**: User-Centred Design. Includes the Content Design, User Research and Interaction Design professions focussed on identification of user needs, application clear wording and designs and rapid creation of new testable prototypes.
- <a name="uk-view"></a>**UK View**: Function that aggregates livestock traceability data at UK level by sourcing [movement](#movement) history from England, Scotland and Wales (GB scope for the technology solution). Haulier data is a confirmed requirement for it.
- <a name="unidentified-animal"></a>**Unidentified animal**: Untagged or duplicate-tagged animal found on inspection; may need DNA tests, may get a [NOR](#nor).

### <a name="v"></a>V

- <a name="vmd"></a>**VMD**: Veterinary Medicines Directorate. Must authorise the cattle BCG vaccine and [DIVA](#diva) test before use.

### <a name="w"></a>W

- <a name="w3p"></a>**W3P**: A mulesoft based managed transfer component or adapter; proposed as an optional transfer layer for [passport](#passport) printing, and the route for historical sheep data from [LI Ltd](#li-ltd) into [CADS](#cads). Dell Boomi is the [Defra](#defra) strategic integration layer.
- <a name="whr"></a>**WHR**: Whole Herd Restriction. Enforcement restriction on all animals on a [holding](#holding).
- <a name="woah"></a>**WOAH**: World Organisation for Animal Health. International standards body; [DST-F](#dst-f) must be validated to its standards.
- <a name="writeback"></a>**Writeback**: Our platform writing animal updates back into [CTS](#cts) during coexistence. In printing, writeback can cause CTS to raise a duplicate print request, which the gateway must match and suppress.
