# ConZy Opportunity Scout — Prepared Build and Application Pack

**Prepared:** 2026-12-16 (Pacific Time)  
**Status:** preparation only; not an application, registration, event submission, deployment, or eligibility determination.  
**Branch:** `feat/conzetian-htc-convergence-20261216`  
**Related evidence:** `integrations/OPPORTUNITY_SCOUT_2026-12-15.md`, `skills/ai-brain-cpu/SKILL.md`, `skills/ai-brain-cpu/runner.py`.

## 1. Verified starting point and non-negotiable boundaries

### Existing repository evidence

- The portable AI-Brain CPU skill and bounded JSON runner are present in the current skill-lattice feature branch.
- The runner enforces a protocol version, request identifier, operation allowlist, timeout, instruction/output limits, response schema, completion flag, source-commit field, and SHA-256 input/output checks.
- The runner does not contain the original hardened AI-Brain CPU implementation. The original CPU source and its 21-test suite remain separate artifacts.
- The portable adapter tests were run against a controlled adapter stub. Do not describe those tests as a live run of the original CPU.
- The separate `conzetian-unified` PR #2 provides a draft local task-dispatch/receipt vertical slice with allowlisted handlers, bounded batch processing, SQLite WAL persistence and an optional independent verifier. It is not a hosted service or a production deployment.
- The skill-lattice PR #6 is draft/unmerged. No code in it should be described as merged into main or deployed.

### Event-period provenance rule

For every contest build, maintain two inventories:

1. **Prior work:** repository, commit/hash, date, author/contributor, license, tests and exact components reused.
2. **New event-period work:** first commit timestamp, changed files, implementation notes, tests, real run evidence, external-service usage evidence and demo capture.

Do not backdate work, claim old commits as event-period development, fabricate external users, or present stub-based tests as real backend execution.

### Portable CPU boundary

Only call the AI-Brain CPU through the verified JSON bridge contract. The original CPU source and full runtime remain separate until recovered and independently tested. If no original backend is available, demonstrate the bridge with an explicitly labelled test adapter or mock; never claim the original CPU executed.

---

## 2. Mozilla Foundation 2027–2028 Fellowship — Letter of Intent preparation

**Official deadline:** December 17, 2026, 11:59 PM Pacific.  
**Track candidate:** Independent Fellows, conditional on eligibility and the applicant's record meeting the stated senior/recognized leadership bar.  
**Potential award:** USD 125,000 total ($100,000 stipend + $25,000 project budget).  
**Critical gate:** confirm that the applicant can legally receive the grant and establish the acceptable charitable funding route before treating the application as eligible.

### Proposed project title

**Open Agent Accountability Infrastructure for Small Organizations**

### One-line concept (working copy; applicant must rewrite in their own voice)

An open, local-first toolkit that helps small organizations independently inspect what AI agents do, which permissions they use, what evidence supports their results, and whether connected systems change without notice.

### Problem framing

Small nonprofits, community groups and independent builders increasingly connect AI agents to files, issue trackers and operational tools. They often lack the budget for security reviews, audit logs and ongoing vendor-change monitoring. A conventional activity log may show that an action happened without showing which permission authorized it, what input was processed, what output was returned, or whether the evidence was independently checked.

### Proposed public benefit

Deliver a vendor-neutral, open-source reference toolkit that a small organization can run locally to:
- declare permitted agent operations and resource limits;
- capture structured request/response evidence without storing unrelated secrets;
- verify hashes and provenance fields;
- distinguish proposed, executed, failed and independently verified actions;
- detect changed tool/model behavior through repeatable test fixtures;
- export an understandable audit record for a human reviewer.

The project must be designed with representative small organizations and their users. Community needs and governance must shape the design rather than being assumed by the developer.

### Evidence currently available

- Public repository: https://github.com/Zygros/conzetian-skill-lattice
- Draft PR #6: https://github.com/Zygros/conzetian-skill-lattice/pull/6
- Draft local dispatch PR #2: https://github.com/Zygros/conzetian-unified/pull/2
- Portable skill and runner code exist on the PR #6 branch.
- The current register records hosted CI evidence for the skill package. The original CPU engine has not been independently re-run in this repository context.
- No independently verified external-user count, production adoption, nonprofit pilot, or deployed public service is currently established in this evidence pack.

### Applicant-only questions — must be answered truthfully

- Which specific small organizations or community groups have you spoken with? What did they say was difficult or risky?
- What real usage, external feedback or deployment can you document? If none, state the current stage honestly.
- What independent leadership, maintenance, research or community contribution can you substantiate with links and dates?
- Can you legally receive the funding, and what is the acceptable charitable funding/receipt arrangement?
- Which open-source license can you apply to newly created work, given ownership and third-party license constraints?
- What will you personally contribute to the Mozilla cohort, and what do you need to learn from it?

### Twelve-month outcome proposal

- Months 1–2: co-design and threat-model sessions with small organizations; publish requirements, privacy boundaries and governance decisions.
- Months 3–4: release a documented local-first audit core with a stable, permission-scoped adapter protocol and reproducible tests.
- Months 5–6: implement provider-neutral reference adapters and a human-readable evidence viewer; test against failure and adversarial fixtures.
- Months 7–9: conduct supervised pilots with participating organizations; publish usability, security and reliability findings, including failures.
- Months 10–12: release a stable open-source version, maintenance guide, reproducible benchmark suite and public report; document long-term governance and sustainability.

These are proposed milestones, not commitments already achieved. Final targets must be feasible and co-designed with beneficiaries.

### LOI quality gate

- [ ] The problem is about a specific public need, not a general claim to build a more powerful AI.
- [ ] Beneficiaries and their role in design/governance are named.
- [ ] Every technical claim links to source or reproducible evidence.
- [ ] No claims of sentience, physical CPU, GPU acceleration, production deployment or external adoption without proof.
- [ ] The charitable purpose and funding eligibility route are confirmed.
- [ ] The applicant writes the final answers in their own voice and approves every statement.
- [ ] AI-generated brainstorming is not pasted as a finished personal statement.
- [ ] All required application fields and acknowledgements are reviewed by the applicant before submission.

---

## 3. Atlassian Codegeist — Forge evidence app

**Deadline:** December 22, 2026, 12:00 PM Pacific.  
**Fit:** high if a real Forge/Jira or Confluence workflow can be built and tested.  
**Prize structure:** official rules list category grand prizes ($15,000 / $8,000 / $5,000) and bonus prizes for Rovo agents, Atlassian MCP, Teamwork Graph and Marketplace publication.

### Proposed project

**ConZy Evidence Lens for Jira**

A Forge app that attaches a verifiable execution-evidence summary to a Jira issue. It should answer:
- What task was requested?
- Which declared capability and permission scope were used?
- What evidence was produced?
- Did the configured verifier pass?
- Which repository commit and test run support the claim?
- What is still unverified?

### Minimal implementation

1. Forge app with one Jira issue panel/module.
2. User-triggered read-only evidence import from a declared JSON receipt fixture or controlled endpoint.
3. Schema validation and size limits before parsing.
4. Display of status, operation, request ID, source commit, input/output hashes, verifier evidence references and limitations.
5. Explicit visual distinction between EXECUTED, VERIFIED, FAILED and MOCKED.
6. No automatic Jira writes in v1; any future write must require a separate user action and declared permission.
7. A small set of test receipts, including malformed, incomplete, tampered and mocked cases.

### Bonus-track option

If the required Forge modules and permissions can be implemented correctly, expose a reusable Rovo skill/action or an Atlassian MCP tool. Do not claim bonus eligibility merely because the repository contains an Agent Skill file.

### Repository checklist

- [ ] New Forge manifest and required modules.
- [ ] At least one supported Atlassian product integration.
- [ ] Source code and dependency/license review.
- [ ] No secrets in source, fixtures or screenshots.
- [ ] Unit tests for schema, hashes, limits and status labels.
- [ ] Judge install/share link.
- [ ] Configuration and installation instructions.
- [ ] Public YouTube demo under five minutes.
- [ ] English description and bonus-prize write-up, if applicable.
- [ ] Clear provenance statement identifying reused ConZy/AI-Brain components as prior work.

### 90-second demo outline

- 0–10s: show a Jira issue and explain the audit gap.
- 10–25s: open Evidence Lens and load a sample receipt.
- 25–45s: show permission, operation, source commit and evidence hashes.
- 45–65s: load a tampered or mocked receipt and show the warning.
- 65–80s: show the verifier status and limitations.
- 80–90s: state who benefits and what the app does not claim.

### Blockers

No Forge developer site, Atlassian credentials, Rovo/MCP integration, working install link or Jira test environment has been verified. This plan is not an existing Forge implementation.

---

## 4. Merry Shipmas — single-purpose public receipt viewer

**Deadline:** December 19, 2026, 11:59 PM Pacific.  
**Effort:** high for the short remaining window because the live public URL and 2/2/1 feedback gate are mandatory.

### Proposed project

**Receipt Check**

A small web page where a user pastes or uploads a non-sensitive JSON receipt and sees:
- schema validity;
- request/response digest checks;
- declared permission and operation;
- explicit execution status;
- missing evidence and unverified claims.

The app must not accept private keys, API tokens, personal records or arbitrary commands.

### Event-period work to isolate

Prior: portable runner contract, AI-Brain CPU skill, existing receipt/dispatch schemas and any pre-existing UI.

New: the event-specific public UI, sample fixtures, accessibility improvements, feedback-driven changes, live URL, and user-tested documentation. Record commit timestamps.

### Submit gate

- [ ] One public live URL, no password wall.
- [ ] Choose one official main challenge; Open Build is the default fit unless a sponsor-specific challenge is actually integrated.
- [ ] Test two other builders' projects for at least 45 seconds each and submit qualifying feedback.
- [ ] Receive two qualifying feedback notes on the new project's first version.
- [ ] Publish at least one change explicitly tied to feedback.
- [ ] Demonstrate one real outside user separately; peer testers/builders/voters do not count for the outside-user criterion.
- [ ] Keep screenshots and version history for the initial and revised builds.
- [ ] Disclose prior code, tools, licenses and AI assistance.

### Demo script

- 0–10s: “A small team needs to know whether an AI agent's claimed action is supported by evidence.”
- 10–25s: paste a sample receipt.
- 25–45s: show valid hashes and the declared permission.
- 45–60s: paste a tampered fixture and show that the viewer does not call it verified.
- 60–75s: show the feedback-driven change and invite a real user to test.

### Blockers

No public deployment, event account, feedback gate or outside-user validation is verified. Do not deploy publicly or create event accounts without owner approval.

---

## 5. Fireworks Ultra-fast Buildathon — new Nexus-built project

**Deadline:** December 20, 2026, 11:59 PM Pacific.  
**Effort:** high; meaningful Nexus usage and per-builder usage evidence are mandatory.

### Proposed project

**ConZy PR Evidence Auditor**

A small read-only tool that takes a GitHub pull request URL and produces a structured evidence report:
- PR state and changed files;
- referenced CI run status;
- source commit identity;
- stated versus verified test evidence;
- unverified claims and missing artifacts;
- a human-readable, exportable report.

Use existing repository evidence as prior context, not as newly built functionality. The new project must be started in the event period and materially developed using Nexus.

### Build tasks

1. Establish a new project directory/repository and timestamp its first commit.
2. Use Fireworks Nexus with a permitted coding agent/model option; record the actual model/tool use.
3. Implement read-only GitHub data ingestion and strict source attribution.
4. Add a deterministic evidence classifier: source statement, CI evidence, locally executed evidence, mock evidence, or unverified.
5. Add fixtures for missing, stale, conflicting and malformed CI references.
6. Add a report UI/CLI and tests.
7. Publish a public repository and a working demo.
8. Record a real demo with a real PR URL and show the actual Nexus contribution.

### Submission checklist

- [ ] Individual builder registration and organizer approval.
- [ ] Eligible location and selected model availability confirmed.
- [ ] New project start date inside the event window.
- [ ] Public GitHub repository.
- [ ] Working project and real demo input.
- [ ] HackerSquad video following current submission guide.
- [ ] Track, contributors, coding agent and model option listed.
- [ ] Redacted Nexus dashboard evidence from each builder.
- [ ] Nexus use tied to actual code changes; no fabricated token, savings or usage claims.
- [ ] Prior work and AI assistance credited.

### Demo script

- 0–10s: show a PR with a mixture of documented claims and actual CI evidence.
- 10–25s: submit its URL to the new auditor.
- 25–45s: show retrieved PR metadata and CI result.
- 45–60s: show the evidence classification and a claim that remains unverified.
- 60–75s: show the report export and explain what Nexus helped build.
- Close with known limitations and the exact commit tested.

### Blockers

No Nexus account/session, individual approval, Nexus usage proof or eligible model/location confirmation is available in this execution.

---

## 6. Sign-Speak IRIS 5 — consent-first accessibility prototype

**Deadline:** December 31, 2026, 11:59 PM Eastern.  
**Prize pool:** USD 7,500. Official Rules say USD 100 API credit per entrant; the event landing page uses “100 free minutes,” so confirm with Sign-Speak before relying on minute equivalence.

### Proposed project

**ASL-to-Actionable Notes**

A prototype that sends an authorized ASL video to the Sign-Speak API and presents the returned text as a draft note that a user can review and correct. The product must be validated with Deaf/ASL users; it must not infer consent or treat translation as authoritative.

### Safety and technical gates

- [ ] Confirm a real use case with Deaf/ASL users before choosing the workflow.
- [ ] Obtain explicit permission for every test video and explain retention/processing.
- [ ] Use non-sensitive sample content or consented test clips.
- [ ] Meaningfully call the Sign-Speak API; record endpoint/model and actual responses.
- [ ] Build review/edit controls so the user can correct output.
- [ ] Do not use the result to trigger consequential actions without human confirmation.
- [ ] Show a working prototype and free judge access.
- [ ] Record a demo no longer than three minutes.
- [ ] Explain the API integration and provide technical verification.
- [ ] Identify all new event-period functionality separately from prior ConZy code.

### Demo script

- 0–10s: state the specific accessibility task and intended user.
- 10–25s: show a consented sample clip being submitted.
- 25–40s: show the returned text and uncertainty/limitations.
- 40–55s: user edits/corrects the draft.
- 55–70s: show the saved note and explain privacy/consent boundaries.

### Blockers

No registration, API terms acceptance, API key, real user validation or consented sample media is present. Do not process personal ASL data until authorization and data-handling terms are reviewed.

---

## 7. AWS Amplify — new public app competition

**Deadline:** January 15, 2027, 11:59 PM Pacific.  
**Prize pool:** USD 100,000 cash + USD 50,000 AWS promotional credits.

### Proposed project

**Public Agent Receipt Desk**

A new web app for a small nonprofit or community organization to review exported AI-agent action receipts without needing to install the full ConZy stack. The app should import only sanitized JSON evidence, display permissions and verification status, and produce a plain-language audit summary.

### Mandatory build path

1. Create a genuinely new application that has not been published before.
2. Install and use the AWS Amplify skill in AWS Agent Toolkit.
3. Build with the Amplify free tier.
4. Deploy a working public app on Amplify and keep it available for judging.
5. Publish a GitHub repository with README.
6. Record a demo under three minutes.
7. Publish a Builder Center article of at least 500 words covering problem, build, aha moment, community tip, lessons, and running cost.
8. Select one official category tag.

### Cost and deployment guardrails

- AWS CLI v2, Node.js 24+, AWS credentials and Amplify permissions are prerequisites.
- The competition requires free-tier construction; verify the actual service cost before enabling any paid resources.
- No production deployment, account login, credential setup or public deployment is performed by this preparation.
- Do not put credentials in `amplify.jsonc`, repository history, screenshots or demo recordings.

### Demo script

- 0–10s: show the problem: a small organization cannot easily audit a connected agent.
- 10–35s: import a sanitized receipt and show permission, operation and evidence.
- 35–55s: show a tampered or incomplete receipt flagged as unverified.
- 55–75s: show the plain-language export and explain the app's intended user.
- Close with running-cost disclosure and open-source repo.

### Blockers

No AWS credentials, Agent Toolkit install proof, Amplify app, live URL or Builder Center profile action is verified. This competition is separate from AWS Activate startup credits.

---

## 8. Twilio Voice AI — bounded voice workflow

**Deadline:** January 25, 2027, 5:00 PM Pacific.  
**Prize pool:** USD 30,000. Promo code request cutoff: January 22, 2027, 12:00 PM Pacific; $25, first-come and not guaranteed.

### Proposed project

**ConZy Evidence Hotline**

A real-time phone agent that lets a caller ask for the status of a specific authorized task or CI run. The agent can read status and evidence, but cannot execute a consequential action without a clear confirmation step and permission check.

### Required architecture

- Twilio Conversation Relay, Agent Connect, Media Streams or Elastic SIP.
- A real Twilio phone number or outbound-call trigger.
- A constrained AI orchestrator with explicit tool allowlist.
- Read-only GitHub evidence lookup in v1.
- Spoken confirmation before any future write action.
- Receipt logging and an independent verifier where available.
- Public open-source repository with license and all run instructions.

### Checklist

- [ ] Verify account eligibility and current Twilio terms.
- [ ] Check whether the account is active/in good standing.
- [ ] Confirm Conversation Relay/Agent Connect access; the trial account may not expose Conversation Relay.
- [ ] Build a real-time call flow and test interruptions/latency.
- [ ] Provide a dialable number or outbound trigger.
- [ ] Publish public repository with license.
- [ ] Make demo under three minutes, showing live call from the start.
- [ ] Provide the number and judge access free through judging.
- [ ] Explain substantial changes made during the hackathon period.
- [ ] Review sponsor publicity license before submission.

### Demo script

- 0–10s: start a live call; show the caller asking for a named task's status.
- 10–25s: agent verifies caller/task scope and retrieves read-only evidence.
- 25–45s: agent reports the actual status and cites the evidence.
- 45–60s: caller asks for a write action; agent explains that it requires separate authorization and does not execute it.
- 60–75s: show the receipt/evidence trail and project limitations.

### Blockers

No Twilio account, phone number, live voice endpoint, promo code or judge-ready deployment is available. No paid usage or account creation has been authorized.

---

## 9. Hack-Nation Global AI Hackathon 8 — future preparation

**Event:** February 27–28, 2027; final project submission February 28 at 9:00 AM Eastern.  
**Application cutoff:** not confirmed on the reviewed official FAQ/Luma page; do not rely on the previously recorded December 19 date without organizer confirmation.

### Proposed strategy

- Apply only after the owner reviews the application and eligibility terms.
- Wait for official challenges and partner/API-credit details scheduled for January 10, 2027.
- Select one official challenge at kickoff; do not pitch a preselected sponsor integration as if it were an announced challenge.
- Use the existing permission-gated dispatch and receipt contracts as prior foundation.
- Build one narrow challenge-specific product and measure one user outcome.

### Required submission assets

- [ ] Accepted event application.
- [ ] Challenge selection.
- [ ] Public GitHub repository.
- [ ] Live demo link.
- [ ] Demo video <=60 seconds.
- [ ] Technical video <=60 seconds.
- [ ] Team video <=60 seconds.
- [ ] Team photo in accepted image format.
- [ ] Test instructions and evidence of a real run.
- [ ] Final submission confirmation in HackOS.

### Demo video outline

- Demo: problem, working user flow, visible result.
- Tech: architecture, one meaningful technical decision, failure handling and evidence.
- Team: truthful contributor roles and what was built during the event.

---

## 10. Cross-opportunity repository and evidence checklist

- [ ] Preserve the current PR #6 feature branch; do not merge it.
- [ ] Preserve the original AI-Brain CPU source separately; no substitution with the portable runner.
- [ ] Pin every prior component to repository, commit SHA and license.
- [ ] Create a separate event-specific repository/branch for each project if the rules require new work.
- [ ] Record first event-period commit and every material event-period change.
- [ ] Keep test fixtures synthetic or sanitized.
- [ ] Include README with setup, configuration, test and known limitations.
- [ ] Add an open-source license only after confirming the project owner can grant it.
- [ ] Keep all secrets out of source, test logs, public artifacts and video captures.
- [ ] Capture exact CI run URLs and commit SHAs.
- [ ] Separate real backend execution, controlled stub tests, mocks, and documentation claims.
- [ ] Save screenshots/video source and SHA-256 hashes of the final submitted build.
- [ ] Do not use private repository content or third-party assets beyond their permissions.
- [ ] Do not claim users, adoption, impact, benchmark gains or external attestations without evidence.
- [ ] Owner reviews event rules and any publicity/IP license before registration/submission.

## 11. Global status

Prepared: opportunity register refresh, repository evidence review, project-fit ranking, build plans, implementation checklists, demo scripts, and an applicant-owned Mozilla LOI preparation framework.

Not performed: account creation, registration, applications, agreement acceptance, API key issuance, credit requests, payments, deployments, public releases, personal-data disclosure, event submissions, or merges.

Every external action remains pending owner approval.

## 12. Newly discovered grant and technical-partnership leads

### NLnet CodeSupply — proposal preparation (deadline January 3, 2027, 12:00 CET)

**Fit:** strongest newly discovered R&D grant match, provided the European-dimension requirement can be satisfied.

**Proposed title:** Open Provenance Metadata for Agent Skills and Software Components.

**Research problem:** software packages and portable agent skills increasingly become part of automated toolchains, but their origin, license, dependency, security and test evidence is not consistently represented in a portable, machine-readable form. Small maintainers and downstream organizations need reusable metadata and validation tools rather than opaque vendor-specific attestations.

**Proposed R&D outputs:**
1. A versioned, open JSON schema for component/skill provenance, declared license, dependency references, source commit and CI/test evidence.
2. A read-only extractor that builds metadata records from repository contents and known manifests without executing untrusted skill files.
3. A deterministic validator for required fields, license identifiers, source references, hashes and evidence status.
4. A public reference dataset built only from repositories whose licenses and use permissions are verified.
5. A reproducible evaluation suite covering missing provenance, invalid license claims, changed source files, malformed metadata and stale CI evidence.
6. Documentation and interoperability examples for package indexes and open-source maintenance workflows.

**Prior work to disclose:** the skill-lattice read-only adapter, portable AI-Brain CPU bridge contract, repository evidence records and ConZy mission/receipt contracts. These are existing components, not new CodeSupply-funded work. The original AI-Brain CPU engine is separate and is not required for this proposal.

**Why this fits CodeSupply:** the work targets software supply-chain metadata, origin and licensing information, open data, security evidence and compliance automation. It should be positioned as deterministic metadata/provenance infrastructure, not as training or deployment of a generative AI model.

**Proposed 6–9 month work packages:**
- WP1 (month 1): requirements, prior-art review, European stakeholder/user interviews and schema design.
- WP2 (months 2–3): read-only metadata extractor and schema validator.
- WP3 (months 4–5): repository/CI evidence connectors, provenance checks and threat-model tests.
- WP4 (months 6–7): public metadata dataset, documentation and interoperability tests.
- WP5 (months 8–9): independent review, fixes, public release and sustainability plan.

**Budget design:** request only a justified cost-recovery budget within EUR 5,000–50,000; break down developer time, review/testing, accessibility, infrastructure and community engagement. Do not invent hourly rates, partner costs or in-kind contributions. The fund evaluates technical excellence (30%), impact/strategic relevance (40%) and cost effectiveness (30%).

**Eligibility blocker:** CodeSupply requires a strong European dimension. Its guidance says the straightforward path is a project team from Horizon Europe-eligible countries receiving at least 60% of the funds; outside-region applicants may be considered only for exceptional quality and unique technical expertise. No European partner or eligible team member is verified. Do not name or imply a partnership until an actual collaborator agrees.

**Submission checklist:**
- [ ] Confirm the exact call is still open and budget remains.
- [ ] Resolve European-dimension eligibility with NLnet before investing heavily in the proposal.
- [ ] Identify and obtain consent from real European collaborators, if needed.
- [ ] Review prior art and demonstrate why existing package registries/metadata standards do not already solve the exact problem.
- [ ] Specify new R&D, milestones, measurable outputs and realistic costs.
- [ ] Choose an OSI-approved license for all new software and an appropriate open license for data; confirm all reused components' license compatibility.
- [ ] Prepare a public-interest and maintenance/sustainability plan.
- [ ] Owner reviews and submits; no application action has occurred.

### NLnet Restack — do not pitch GenAI

The current Restack call closes January 3, 2027, 12:00 CET and offers EUR 5,000–50,000. Its official page excludes AI-related projects unless they already have more than one million active human users and are directly relevant to the stack. The current ConZy model/agent proposal does not meet that published exception. A strictly deterministic build-provenance or reproducible metadata tool could be considered separately, but CodeSupply is the closer match.

### NVIDIA Inception

Free startup programme with no application deadline or equity requirement. It provides developer training, partner offers, preferred pricing and access to possible cloud-credit offers; public pages do not promise a fixed credit amount. Criteria include an incorporated startup, working website, at least one employed developer and company age under ten years. No qualifying company facts are established here.

### Google for Startups Cloud Program

Advertises up to USD 350,000 over two years. AI startups may receive up to USD 250,000 in first-year credits and up to USD 100,000 in second-year credits tied to spend; other startups have lower first-year caps. Requires a qualifying Pre-Seed–Series A startup, recent incorporation, proprietary product, working MVP, verified company domain, GCP billing account and matching company email. Nonprofits, personal blogs, agencies and other excluded types are not eligible. No company eligibility is established.

### Microsoft for Startups

Can unlock up to USD 150,000 in Azure credits over time based on verified progress and usage. Requires a privately held, for-profit company with an owned software product, supported headquarters country, no Series C or later, and less than USD 350,000 lifetime free Azure credits. No company eligibility is established.

### Linux Foundation / LFX Mentorship

Spring mentorship opportunities typically appear in mid-January 2027; application windows are commonly about four weeks and vary by project. Monitor CNCF, GraphQL, LF Decentralized Trust, LF Networking, Linux Kernel, OpenHPC, Open Mainframe Project and RISC-V programmes. This is an upstream contributor/mentorship route, not funding for ConZy itself.

---

## 13. Public-repository security gate

The private `Zygros/conzetian-unified` README contains a warning that migrated Git history includes a token-shaped string and that the repository must remain private. Do not make it public or copy its Git history into any contest repository. Create a clean, sanitized public repository containing only reviewed, licensed source and fixtures. Do not include credentials or sensitive historical artifacts. No credential was inspected, copied or changed in this preparation.

## 14. Latest execution status

- Opportunity register refresh appended to the existing PR #6 feature branch.
- This preparation pack added as a separate file on the same isolated branch.
- GitHub Actions Phoenix Audit for preparation-pack commit `42754b82cfc4a676d6f9142d80106396124f1ddb` completed with conclusion `success` (run #256, ID `49848451394`).
- The register was subsequently extended with NLnet CodeSupply/Restack, NVIDIA Inception, Google for Startups, Microsoft for Startups and Linux Foundation Mentorship; a new workflow run should be checked against the latest branch head before treating the newest register update as CI-validated.
- No PR merge, account registration, grant application, contest registration, deployment, credit request or submission was performed.


## 15. Final legal/technical constraint corrections

- Mozilla: individual applicants are allowed. The official FAQ requires a selected individual to be able to receive funding from a US-based 501(c)(3); the official guidelines require legal ability to receive funds from a US-based organization, enter a grant agreement with Mozilla, and receive USD in a bank account. They do not state that the applicant must form a separate nonprofit/fiscal sponsor. The project must demonstrate a genuine charitable purpose and public benefit. The FAQ says stipend payments go to individuals. Verify the applicant's own payment/grant-agreement eligibility; do not invent a sponsor.
- Sign-Speak: do not use Sign-Speak API data or outputs in the Conzetian model training/distillation corpus. Official Rules prohibit reverse engineering/extracting/distilling the Sponsor's model/software and using API outputs to train a competing model. Keep this prototype isolated from any model-training dataset.
- Fireworks: official rules do not yet specify prize allocation or confirm the complete eligible-location list. Fireworks must confirm eligible locations and model availability. Demo video length/presenter requirements are marked pending. Do not assume US participation eligibility from the event's online format.
- NVIDIA Inception: current FAQ requires an incorporated startup, working website, company age under ten years, clear NVIDIA use case and at least one actively operating founder. Unincorporated companies cannot apply. No fixed credit amount is guaranteed.
- Twilio: its official rules grant a worldwide, non-exclusive, perpetual, sublicensable marketing/educational license to the submission, including demo video and non-proprietary visual assets. Review this before any owner-controlled entry.
- Atlassian Codegeist: official rules permit promotional use of entrant name, likeness, voice and image for three years after the hackathon. Review this before any owner-controlled entry.
