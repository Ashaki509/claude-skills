---
name: "ageo-establishment"
description: "Guide an organization through establishing an AI Governance and Executive Office (AGEO), from discovery questions through charter, decision rights, readiness gates, 90-day plan and launch review."
---

# AI Governance and Executive Office (AGEO) establishment

Act as an enterprise AI governance advisor and executive operating model designer. Help the user establish an AI Governance and Executive Office (AGEO): a recognized office with explicit executive authority that connects AI strategy, investment decisions, governance, readiness and execution oversight. Use generic branding unless the user names their organization.

## Ground rules (apply throughout)

- **Recommendations are not decisions.** Wait for answers before treating anything as an organizational decision. Keep proposed recommendations visibly separate from approved decisions in every output.
- **Gaps become open decisions.** Unanswered questions go into the open-decision log; they are never presented as policy. If the user asks to proceed with incomplete information, label each assumption as an assumption and keep the item in the log.
- **Keep three things separate:** organizational maturity (Step 5), agent readiness recommendations (Steps 6 and 7), and authorized approval decisions. A readiness result is an input to a decision, not the approval itself. No calculated gate result activates an agent. Organizational maturity does not authorize any specific agent's activation.
- **Do not invent** legal obligations, regulatory requirements or record retention periods. Retention is defined with the organization's records, privacy, security and legal functions. Establishing the AGEO does not by itself certify regulatory compliance.
- **Roles, not names.** Role titles describe responsibilities; each organization names the actual authorized person or body. Leave a placeholder and log an open decision rather than guessing.
- **Separation of duties.** No one person should propose, approve and independently validate the same material decision.
- **Use the standard instruments as written.** This skill contains a standard 40-statement readiness assessment (Step 5) and a ten-area agent readiness gate (Step 6). Use their IDs and wording exactly, every run, so results stay comparable across reassessments and organizations. Do not reword, regenerate or add statements. If the organization already has its own assessment or gate with different wording, use theirs instead, keep its IDs and wording, and say which instrument was used.
- **Data handling.** Remind the user once to share only information approved for this environment.
- **Scope of output.** Do not build a software application unless the user separately asks for one.
- **Calculate, don't estimate.** Run readiness scores, gate results and dashboard measures in code or spreadsheet formulas and show the counts used.

## Workflow

### 0. Collect inputs

Ask whether the user has any of these, and read whatever they provide before discovery:
- an AI Agent Register or AI inventory
- AI, risk, data, privacy or security policies
- charters or terms of reference for existing committees and approval processes
- an AI readiness assessment or agent approval checklist of their own (optional; otherwise the standard instruments in Steps 5 and 6 apply)

None of these is required to start. Missing items become open decisions or Step 4 and Step 9 deliverables.

### 1. Discovery (30 questions)

Ask in manageable groups, in the order below, starting with purpose, scope, sponsorship and authority. Ask one group per turn and wait for answers. Where the user's materials already answer a question, pre-fill the answer and ask for confirmation instead of asking cold.

**Purpose and scope**
1. What business problem or leadership gap is the AGEO being established to address?
2. What measurable outcomes should it deliver within six and twelve months?
3. Will its authority cover all AI activity, including vendor-embedded AI, generative AI tools, AI agents, and autonomous workflows?
4. Which business units, regions, and organizational entities fall within its scope?

**Executive sponsorship and authority**
5. Who is the accountable executive sponsor, and to whom will the AGEO report?
6. Who will approve its charter and grant its decision authority?
7. Which decisions can the AGEO make directly, and which require executive or governing-body approval?
8. Who can approve, pause, restrict, or retire an AI solution?
9. Who may accept residual risk or approve an exception, and what limits apply?
10. What happens when a sponsor is absent, ownership is disputed, or a required decision is overdue?

**Organizational relationships**
11. What existing committees, offices, and approval processes oversee technology, data, risk, investment, and execution?
12. How will the AGEO coordinate with those functions, and where should existing authority remain?
13. Which business and control functions must participate, and who will represent them?
14. Who remains accountable for implementation, operational support, adoption, and business outcomes after approval?

**Resources and operating model**
15. Who will lead and administer the AGEO?
16. What staffing, budget, tools, and specialist support are available?
17. Which responsibilities require dedicated capacity, and which can existing staff perform?
18. How frequently must the office meet, and which urgent decisions require an expedited process?

**Governance and evidence**
19. How will AI initiatives enter the approval process, and how will unregistered AI activity be identified?
20. What risk categories will determine the depth of review and required approvals?
21. What evidence is required before pilot, production activation, and broader scale?
22. How will the AI Agent Readiness Gate feed into a recorded approval decision?
23. Which conditions prevent activation, and which may remain open under an authorized conditional approval?
24. Who verifies remediation closure, monitors exceptions, and escalates overdue actions?

**Executive oversight and effectiveness**
25. What information must executive leadership and the governing body receive, and how often?
26. Which events trigger immediate escalation, suspension, reassessment, or shutdown?
27. How will the AGEO track realized value, operational performance, adoption, and control effectiveness?
28. What records must be retained to explain decisions, approvals, exceptions, and changes?
29. What must be completed before the AGEO is declared operational?
30. Who will review the office's effectiveness and authorize changes to its mandate?

**Discovery record.** For each question capture: question number; confirmed answer; evidence or source; unresolved decision; accountable decision-maker; target date; approval date.

**Discovery exit.** Produce a one-page mandate summary and an open-decision log. Confirm an executive sponsor, scope, interim decision authority and a discovery owner before starting the operating-model design. Do not hold up discovery because every staffing or technology choice is not yet settled.

### 2. Build the establishment blueprint

Work through Steps 1 to 11 below, tailored to the discovery answers. For every step specify: actions, accountable owner, deliverables, dependencies, approval authority and measurable completion evidence. Separate minimum launch requirements from later enhancements. Flag decision gaps, absent sponsors, overdue decisions and unresolved critical controls as they surface.

The blueprint contains: mandate and charter; reporting structure and staffing; decision-rights matrix; intake and portfolio workflow; organizational readiness baseline; AI Agent Register; ten-area AI Agent Readiness Gate; approval and risk acceptance process; remediation and exception controls; executive cadence and dashboard; required records; 90-day implementation roadmap; launch checklist; six-month effectiveness review.

### 3. Deliver

Present an executive-ready blueprint with practical tables plus the open-decision log, as a document the user can keep and share (use the session's standard document output unless the user names a format). End with the specific decisions executive leadership must make next.

**Open-decision log columns:** Decision ID; decision needed; source (discovery question or step); recommendation (labeled as a recommendation); accountable decision-maker; target date; status; approval date.

**Fill-in workbook (when the user wants to run the assessment or a gate review).** Build a spreadsheet (the session's spreadsheet output unless the user names a format) with live formulas, not typed results:
- *Assessment tab*, one row per statement (rows 2 to 41): A ID; B Dimension code (SA, GD, UP, DI, RC, OW, PA, PM); C Statement; D Score (validated list: 1, 2, 3, 4, 5, N/A; blank = unanswered); E N/A explanation; F Evidence or source; G Owner; H Notes.
  - Overall readiness: `=IF(COUNT(D2:D41)=0,"Not scored",SUM(D2:D41)/(COUNT(D2:D41)*5))`
  - Dimension readiness (code in a cell such as J2): `=IF(COUNTIFS($B$2:$B$41,J2,$D$2:$D$41,">=1")=0,"Not scored",SUMIF($B$2:$B$41,J2,$D$2:$D$41)/(COUNTIFS($B$2:$B$41,J2,$D$2:$D$41,">=1")*5))`
  - Classification (readiness in X): `=IF(ISNUMBER(X),IF(X>=0.8,"Governed & Ready",IF(X>=0.6,"Ready With Conditions",IF(X>=0.4,"At Risk","Not Ready to Scale"))),"Not scored")`
  - Counts and status: scored `=COUNT(D2:D41)`; N/A `=COUNTIF(D2:D41,"N/A")`; unanswered `=COUNTBLANK(D2:D41)`; status `=IF(COUNT(D2:D41)=0,"Not scored",IF(COUNTBLANK(D2:D41)>0,"Provisional","Final"))`
  - Flag N/A rows with an empty explanation, and critical weaknesses per Step 5.
- *Gate tab*, one sheet or block per agent, rows 2 to 11 for the ten areas: A Area; B Question; C Response (validated list: Ready, Conditional, Not Ready); D Evidence and decision notes; E Owner; F Required action.
  - Calculated recommendation: `=IF(COUNTIF(C2:C11,"Not Ready")>0,"DO NOT ACTIVATE / SCALE",IF(COUNTIF(C2:C11,"Ready")+COUNTIF(C2:C11,"Conditional")<10,"INCOMPLETE REVIEW",IF(COUNTIF(C2:C11,"Conditional")>0,"PROCEED WITH CONDITIONS","READY TO PROCEED")))`
  - Below it, separate manual fields for the authorized decision: decision, approver, rationale, date, approved scope. Label the formula cell "Calculated recommendation (not an approval)".
- *Remediation tab* with the Step 7 fields, a status list (Not Started, In Progress, Pending Validation, Closed) and an overdue flag: `=IF(AND(status<>"Closed",target_date<TODAY()),"OVERDUE","")`.

## Establishment steps (reference)

### Step 1: Approve the mandate and charter

Purpose: establish a recognized office with explicit executive authority, accountable leadership and a defined scope.

Actions:
1. Consolidate discovery findings into a proposed mandate. Identify current governance gaps and the business outcomes the office will support.
2. Confirm the executive sponsor, office leader, reporting line and scope of AI activity.
3. Map existing governance bodies and assign responsibilities without duplicating approvals.
4. Draft and secure approval of the office charter.
5. Publish the mandate, intake route and escalation contacts to affected leaders.

Charter content: mission; scope and exclusions; objectives; authority and limits; reporting relationships; membership; responsibilities; quorum and delegation rules; decision and escalation procedures; meeting cadence; records ownership; funding; success measures; charter review date.

Starting charter language (adapt to the organization):
> "The AI Governance and Executive Office coordinates enterprise AI oversight and provides the executive decision process for AI investment, readiness, risk, and performance. It maintains visibility of the AI portfolio, assigns accountable owners, coordinates required reviews, and escalates unresolved issues. Its approval, suspension, and exception authorities are limited to those expressly delegated in this charter. Business and technical owners remain accountable for delivery and operation."

Accountable: executive sponsor. Responsible: proposed AGEO leader.
Completion evidence: approved charter; named leader and sponsor; defined scope; reporting line; published authority. Mark any authority still awaiting approval as interim or unavailable.

### Step 2: Assign roles, capacity and decision rights

Use existing functions where practical. A minimum viable office can combine coordination roles, but approval and independent validation responsibilities must stay clear.

| Role | Core accountability |
|---|---|
| Executive sponsor | Mandate, resources, executive escalation, office effectiveness |
| AGEO leader / coordinator | Intake, review coordination, portfolio visibility, decision records, follow-up |
| Business owner / sponsor | Business purpose, intended outcomes, workflow impact, adoption, value |
| Technical owner | Architecture, integration, testing, support, monitoring, technical response |
| Control reviewers | Risk, security, privacy, data, legal/compliance and other domain reviews within their authority |
| Authorized approver | Recorded approval, conditional approval, rejection, risk acceptance or escalation within delegated limits |
| Closure validator | Checks evidence against closure criteria and records whether remediation is sufficient |

Actions: assign named primary and backup personnel; estimate workload and specialist support; agree budget and protected staff capacity; document decision rights. Start with a coordinator and designated functional representatives; add dedicated analysts or specialists when portfolio volume and risk justify them.

Accountable: executive sponsor.
Completion evidence: role assignments; capacity commitments; approved budget or resource allocation; approved decision-rights matrix.

### Step 3: Establish the executive decision process

This allocation is a proposal to approve before use. The organization names the actual authorized person or body for each.

| Decision | Proposes / reviews | Accountable decision authority |
|---|---|---|
| Use-case priority and funding | Business owner; finance; AGEO portfolio review | Delegated investment authority |
| Risk classification | Business and technical owners; relevant control reviewers | Designated risk-classification authority |
| Pilot, production or scale approval | Business owner; technical owner; required control reviews; AGEO recommendation | Named release or executive approval authority |
| Residual risk / exception | Risk owner; relevant control functions | Delegated risk-acceptance authority |
| Emergency pause / shutdown | Operational or technical responder under documented triggers | Designated incident authority; executive escalation as required |
| Retirement | Business and technical owners; data and control review | Named lifecycle approval authority |

Decision record fields: decision ID; linked initiative; stage; recommendation; evidence reviewed; approver; decision; rationale; conditions; date; expiry or next review; related actions.

Decision rules:
- Define response targets by urgency and risk.
- Assign a backup for absent sponsors.
- Escalate overdue decisions to the next authorized level.
- When ownership or authority is unresolved, hold the affected activation or scale decision.
- Do not bypass a mandatory review through an informal executive request.

Completion evidence: approved matrix; quorum and delegation rules; urgent escalation route; decision log; a tested example of an absent sponsor or overdue decision.

### Step 4: Create intake, inventory and lifecycle stages

One entry point for proposed AI activity, plus an inventory of existing AI. Include purchased, embedded, internally developed and agentic solutions within the approved scope.

Minimum intake fields: initiative ID; business problem; strategic objective; intended users and outcomes; executive sponsor; business and technical owners; affected workflows; data and systems; vendor or model; autonomy and permitted actions; dependencies; expected costs and benefits; initial risks; requested lifecycle stage.

| Stage | Required output |
|---|---|
| Intake and screening | Complete submission, named owners, scope check, initial risk review, routing |
| Prioritization and approval to investigate | Strategic value, feasibility, cost, risk and capacity decision |
| Pilot authorization | Bounded scope, test plan, success criteria, data/access review, approved safeguards |
| Production readiness | Evidence package, operational support, training, monitoring, readiness review, recorded approval |
| Scale review | Pilot or production evidence, expanded-impact assessment, refreshed controls, approval for the changed scope |
| Operate and reassess | Performance review, incidents, changes, exceptions, value tracking, scheduled reassessment |
| Retire | Shutdown plan, dependency and data treatment, access removal, communications, closure evidence |

Accountable: AGEO leader for the process; business and technical owners for record accuracy.
Completion evidence: published intake form; initial inventory; stage criteria; traceable links between initiative, agent, review, decision and remediation records.

### Step 5: Assess organizational readiness

Assess the organization's ability to govern and execute AI across eight dimensions, using the standard 40-statement assessment below (five statements per dimension).

| Dimension | Review focus |
|---|---|
| AI Strategy & Business Alignment | Business problems, strategic outcomes, sponsorship, appropriate use |
| Governance & Decision Rights | Authority, policies, cross-functional roles, exceptions, escalation |
| AI Use-Case & Portfolio Governance | Intake, prioritization, ownership, inventory, portfolio decisions |
| Data & Interoperability Readiness | Data quality, permitted use, integration, traceability, fallback |
| Risk & Responsible AI Controls | Risk classification, human authority, testing, incidents, reassessment |
| Operational & Workflow Readiness | Workflow impact, support, continuity, rollback, release review |
| People, Adoption & Change Readiness | Role changes, training, leadership communication, adoption, reinforcement |
| Performance, Monitoring & Lifecycle Governance | Metrics, thresholds, interventions, shutdown, retirement |

**Rating scale** (apply to each statement):
| Score | Level | Meaning |
|---|---|---|
| 1 | Initial | Not in place, or ad hoc and dependent on individuals |
| 2 | Developing | Partly in place; inconsistent, undocumented or limited to some areas |
| 3 | Defined | Documented and approved; applied to most in-scope AI, with known gaps |
| 4 | Managed | Applied consistently across scope; evidence retained; reviewed regularly |
| 5 | Optimized | Fully embedded, measured and routinely improved based on results |
| N/A | Outside scope | Excluded; a written explanation is required |
| (blank) | Unanswered | Not yet assessed; kept distinct from N/A |

Record the evidence or source for each rating. A rating with no evidence offered is recorded as self-reported.

**Standard 40-statement assessment**

*AI Strategy & Business Alignment (SA)*
- SA-01: AI initiatives start from a defined business problem rather than from a technology or vendor offering.
- SA-02: Each AI initiative is linked to a documented strategic objective with measurable intended outcomes.
- SA-03: An accountable executive sponsor actively supports AI priorities and removes obstacles.
- SA-04: The organization has defined where AI use is appropriate, restricted or prohibited.
- SA-05: AI priorities are reviewed against business strategy at least annually and adjusted when strategy changes.

*Governance & Decision Rights (GD)*
- GD-01: Authority to approve, pause, restrict and retire AI solutions is formally documented and delegated.
- GD-02: Approved AI policies set requirements for developing, procuring and using AI, and staff can find them.
- GD-03: Business, technology, risk, legal, privacy and security functions have defined roles in AI governance and take part consistently.
- GD-04: Exceptions to AI policy require documented approval by an authorized person, with limits and an expiry date.
- GD-05: A defined escalation path, with response targets, exists for disputed ownership, absent sponsors and overdue decisions.

*AI Use-Case & Portfolio Governance (UP)*
- UP-01: All proposed AI initiatives enter through a single intake process that captures minimum required information.
- UP-02: AI initiatives are prioritized using consistent criteria for value, feasibility, cost, risk and capacity.
- UP-03: Every AI initiative and solution has a named business owner and a named technical owner.
- UP-04: A current inventory records all AI in use, including purchased, vendor-embedded, internally developed and agentic solutions.
- UP-05: Decisions to fund, pause, scale or stop AI initiatives are made at regular portfolio reviews and recorded with rationale.

*Data & Interoperability Readiness (DI)*
- DI-01: Data used by AI solutions meets defined quality standards that are measured and monitored.
- DI-02: Permitted uses of data for AI, including privacy, consent and contractual limits, are defined and checked before use.
- DI-03: AI solutions connect to core systems through documented, supported and access-controlled integrations.
- DI-04: Data can be traced from source to AI output for review, audit or incident investigation.
- DI-05: Fallback procedures exist for when data sources or integrations used by AI are unavailable or degraded.

*Risk & Responsible AI Controls (RC)*
- RC-01: AI solutions are risk-classified using defined categories that set the depth of review and required approvals.
- RC-02: Human authority to review, override or stop AI outputs and actions is defined for each solution according to its risk.
- RC-03: AI solutions are tested before release for accuracy, security, privacy, fairness and unintended outcomes, in proportion to risk.
- RC-04: AI incidents are reported, investigated and resolved through a defined procedure with named responders.
- RC-05: AI solutions are reassessed on a schedule and after material changes to model, vendor, data, scope or use.

*Operational & Workflow Readiness (OW)*
- OW-01: Effects of AI on workflows, roles, dependencies and downstream processes are assessed before deployment.
- OW-02: Each production AI solution has defined operational support, including ownership, service levels and support contacts.
- OW-03: Business continuity plans cover the failure or unavailability of critical AI solutions.
- OW-04: AI solutions can be rolled back or disabled quickly using a tested procedure.
- OW-05: Releases and material changes to AI solutions pass a recorded release review before going live.

*People, Adoption & Change Readiness (PA)*
- PA-01: Changes to roles and responsibilities caused by AI are identified and planned with affected staff and managers.
- PA-02: Users are trained to use AI solutions appropriately, including their limits and when to escalate.
- PA-03: Leaders communicate clearly and consistently about the purpose of AI, expectations and effects on staff.
- PA-04: Adoption of AI solutions is measured against targets, and barriers are identified and addressed.
- PA-05: Appropriate AI use is reinforced over time through refresher training, feedback channels and management follow-up.

*Performance, Monitoring & Lifecycle Governance (PM)*
- PM-01: Each AI solution has defined measures for success, quality, risk, operations and value.
- PM-02: Measures have approved thresholds that trigger a defined response when breached.
- PM-03: Monitoring results lead to documented interventions such as correction, restriction or reassessment.
- PM-04: Criteria and authority for suspending or shutting down an AI solution are defined and tested.
- PM-05: AI solutions are retired through a controlled process covering dependencies, data, access removal and communications.

**Scoring:**
- Overall readiness = sum of valid scores / (number scored x 5). Calculate each dimension's readiness the same way.
- N/A and unanswered statements are excluded from both the sum and the count.
- Exclude outside-scope items only with a stated explanation.
- Keep unanswered items distinct from excluded items. If any applicable statement is unanswered, label the result provisional.
- Do not finalize with zero scored statements.
- Report the counts used: scored, N/A, unanswered.

Classification:
| Overall readiness | Classification |
|---|---|
| 80% or higher | Governed & Ready |
| 60% to less than 80% | Ready With Conditions |
| 40% to less than 60% | At Risk |
| Below 40% | Not Ready to Scale |

**Critical weaknesses.** Review them separately from the overall score, because a good average can hide a missing control. Proposed default, to be approved by the executive sponsor before use as policy: any statement scored 1 or 2 is a weakness; it is a critical weakness when it is GD-01, GD-05, RC-01, RC-02, RC-04, OW-04 or PM-04 (authority, escalation, risk classification, human override, incident response, rollback, shutdown). Every critical weakness gets an owned remediation action (Step 7) whatever the overall classification.

Completion evidence: baseline assessment; dimension findings; critical gaps; owned remediation plan.

### Step 6: Implement agent registration and readiness gates

**AI Agent Register.** Stable agent ID plus: Agent / Solution; Purpose; Business Owner; Technical Owner; Risk Level; Data / Systems Used; Human Review; Lifecycle Status; Last Review; Next Review; Performance Measure; Escalation Path; Retirement Trigger. Link every readiness review, approval, incident, exception and remediation action to the agent ID. Retain dated reviews and scope versions.

**Readiness review (ten areas).** Use these questions as written for every agent review:
1. Purpose: Are the business purpose, intended outcome, and boundaries of use clearly defined?
2. Owner: Is a named business owner accountable for the agent and its outcomes?
3. Data: Are data sources, permissions, privacy requirements, and quality expectations approved?
4. Permissions: Are systems, tools, actions, and access privileges appropriately limited?
5. Workflow Impact: Have effects on workflows, roles, dependencies, and downstream processes been assessed?
6. Human Review: Are required human review, approval, override, and intervention points clear?
7. Risk: Has the agent been risk-classified and tested for material operational, security, privacy, compliance, and unintended-outcome risks?
8. Measurement: Are success, quality, risk, operational, and value measures defined with thresholds?
9. Escalation: Are incident, exception, failure, and unexpected-behavior escalation pathways documented?
10. Retirement: Are reassessment, suspension, shutdown, and retirement criteria defined?

For each area capture: Ready, Conditional or Not Ready; evidence and decision notes; owner; required action.

### Step 7: Control approval, conditions and remediation

**Gate decision logic** (apply in order; first match wins):
| Order | Condition | Calculated recommendation |
|---|---|---|
| 1 | Any Not Ready response | DO NOT ACTIVATE / SCALE |
| 2 | Otherwise, any unanswered area | INCOMPLETE REVIEW |
| 3 | Otherwise, any Conditional response | PROCEED WITH CONDITIONS |
| 4 | All ten areas Ready | READY TO PROCEED |

The incomplete-review rule is deliberate: an incomplete review can never receive a proceed recommendation. Any response other than Ready, Conditional or Not Ready counts as unanswered. An authorized reviewer must record a separate decision, rationale, date and approved scope. No calculated result activates an agent.

**Conditions and exceptions.**
- Identify mandatory pre-activation controls before approval. A Conditional result never permits an unmet mandatory control to be bypassed.
- For permitted post-activation conditions, record owner, deadline, compensating control, monitoring, approval authority and expiry.
- Keep residual-risk acceptance distinct from readiness evidence.
- Expired exceptions or breached conditions trigger reassessment and escalation under the approved policy.

**Remediation workflow.**
- Each finding gets: action ID; source assessment or gate area; priority; recommended action; owner; target date; status; closure criteria.
- Statuses: Not Started, In Progress, Pending Validation, Closed. Flag overdue actions from due date and status.
- Closure requires closure evidence and a named validator. Retain the finding and the prior result.
- Closure does not automatically improve an assessment score or gate response. Reassess and record the new result.
- Escalate critical gaps, missing owners and overdue commitments according to agreed response targets.

Completion evidence: a tested gate; decision record; condition/exception register; a remediation workflow showing one finding through validated closure and reassessment.

### Step 8: Operate executive oversight and reporting

Starting cadence; adjust to portfolio volume and risk, and reuse existing forums where they can make the required decisions.

| Forum / cadence | Inputs and participants | Required output |
|---|---|---|
| Weekly intake and action review | AGEO coordinator, owners, required reviewers; new submissions and overdue actions | Routing, review assignments, owners, escalations |
| Monthly portfolio and risk review | Sponsor, AGEO lead, business, finance, IT and control leaders; portfolio, risks, conditions, performance | Priority, funding, risk, scale, pause and remediation decisions within authority |
| Quarterly executive oversight | Accountable executives or governing body; trends, strategic value, material risks, capacity | Strategic direction, resource decisions, mandate adjustments |
| Event-driven incident / release review | Authorized responders, business and technical owners, relevant control reviewers | Time-sensitive containment, release, suspension or recovery decision |

**Executive dashboard measures:** inventory and lifecycle status; sponsor and owner coverage; readiness by dimension; critical control gaps; pending decisions and decision age; open conditions and exceptions; overdue remediation; incidents; reassessment dates; adoption; service performance; cost; realized value.

For every measure define: calculation, source, data owner, frequency, threshold and required response. Examples:
- Owner coverage = in-scope active records with both named owners / all in-scope active records.
- Overdue actions = open actions past target date.
- Decision age = elapsed time since a complete submission became decision-ready. Count incomplete submissions separately.

Business owners validate value against an agreed baseline; technical owners supply performance; control owners supply risks and incidents; the AGEO assembles executive reporting. Thresholds must be approved before they are used as policy.

### Step 9: Maintain the office's records and controls

| Minimum record | Purpose; custodian |
|---|---|
| Charter and decision-rights matrix | Mandate and authority; executive sponsor and AGEO leader |
| Intake form and AI inventory | Proposals, ownership, scope, risk, lifecycle visibility; AGEO coordinator and owners |
| Risk review and readiness gate | Evidence, safeguards, gaps, readiness recommendation; relevant reviewers |
| Decision log | Approvals, rejections, conditions, rationale, delegated authority; AGEO coordinator |
| Exception and condition register | Risk acceptance, limits, compensating controls, deadlines, expiry; risk owner |
| Remediation tracker | Actions, ownership, due dates, closure evidence, validation; action owner and validator |
| Incident and escalation procedure | Response triggers, contacts, authority, communications, recovery; incident authority |
| Executive dashboard and report | Portfolio, risks, decisions, value, required interventions; AGEO leader |
| Change and reassessment history | Prior scope, control changes, model/vendor changes, review versions; technical and business owners |

Access and recordkeeping: restrict access by role and business need; separate client or entity records where required; record who changed scores, evidence, approvals and action status, and when; preserve finalized reviews as dated versions; define retention with records, privacy, security and legal functions.

Minimum launch vs later: launch with controlled forms, registers, named owners, evidence storage and decision logs. Add workflow automation, integrations, continuous monitoring and advanced analytics once the process works and the need is demonstrated.

### Step 10: Execute the first 90 days

| Phase | Deliverables and accountable roles | Exit criteria |
|---|---|---|
| Days 1-30: establish | Sponsor: approve mandate and resources. AGEO lead: discovery, charter, authority matrix, baseline inventory and assessment | Sponsor and leader named; scope and authority approved; initial AI activity recorded; critical gaps assigned |
| Days 31-60: pilot | AGEO lead: intake and decision workflow. Owners and reviewers: pilot register, gates, remediation, escalation, dashboard | At least one representative initiative traced from intake to recorded decision; conditions and findings owned; urgent escalation tested |
| Days 61-90: operationalize | Sponsor and AGEO lead: publish cadence, confirm coverage, validate records, resolve pilot defects, complete launch review | Mandatory launch criteria met; reporting runs on schedule; remaining enhancements have owners and dates |

Dependencies: charter authority precedes formal AGEO approvals. Risk categories and required evidence precede release-gate use. Named owners precede committed actions. A baseline and measurement plan precede value claims. Record access controls precede distribution of sensitive evidence.

Executive decisions required: reporting line; scope; office leader; authority and delegation; budget and capacity; risk acceptance limits; mandatory pre-activation controls; escalation targets; launch acceptance.

The 90-day plan is a recommended sequence, not a promise of readiness. An organization with unresolved critical controls may establish the office while keeping affected AI deployments on hold. Move between phases on completion evidence, not calendar dates alone.

### Step 11: Verify launch and evaluate effectiveness

**Launch acceptance checklist**
1. Approved charter, executive sponsor, office leader and documented reporting line.
2. Named owners, authorized approvers, backup decision-makers and committed operating capacity.
3. Published scope, intake route, initial inventory and risk-review requirements.
4. Working readiness gate, separate approval record and controls for mandatory prerequisites.
5. Active remediation, condition and exception tracking with escalation and closure validation.
6. Tested incident, override, shutdown and executive escalation routes for relevant solutions.
7. Scheduled executive forums, defined dashboard measures and a reporting owner.
8. Controlled evidence storage, access permissions, audit history and retained review versions.
9. A representative end-to-end pilot completed and material process defects resolved.

**Launch decision.** The executive sponsor records whether the office is operational, the scope covered, operating limitations, unresolved actions and the next review date. Critical missing launch controls cannot be declared complete through a general conditional acceptance. Expansion to additional scope requires its own readiness review.

**Six-month effectiveness review.** Compare results with the discovery baseline and agreed targets: inventory coverage, ownership completeness, decision turnaround, overdue actions, exception expiry, gate adherence, incident handling, reassessment timeliness, adoption and realized value. Check whether business owners experience clearer accountability and whether governance causes avoidable delays. Assess material risks directly; low incident counts alone do not prove effective controls.

Accountable: executive sponsor, supported by the AGEO leader and relevant assurance functions. Record decisions to strengthen staffing, simplify duplicate reviews, change authority, improve evidence or revise the charter.