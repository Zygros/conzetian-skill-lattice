# Mozilla Foundation 2027–2028 Fellowship — LOI Preparation Worksheet

**Prepared:** 2026-12-16  
**Deadline:** 2026-12-17, 11:59 PM Pacific  
**Status:** Preparation only — not an application, not submitted  
**Candidate track to assess:** Track II Independent Fellow (eligibility/competitiveness not yet established)  
**Potential focus area:** Shared security and audit infrastructure for small organizations, with sovereign AI/public infrastructure as a secondary alignment.

## Important application integrity rule

Mozilla's RFP permits AI for brainstorming, clarity, and translation, but warns against complete AI-generated responses or AI replacing the applicant's own voice. This worksheet is therefore an evidence pack and question guide, not a completed LOI. The applicant must write and own the final answers.

Official RFP and FAQ:
- https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/
- https://www.mozillafoundation.org/en/what-we-do/grantmaking/fellowship/2027-call-for-applications/faqs/
- https://assets.mofoprod.net/network/documents/PUBLIC_2027_2028_Fellowship_RFP-3.pdf

## Eligibility gate — must be resolved before applying

1. The Fellowship supports individuals only.
2. A selected Fellow must be able to receive funding from a U.S.-based 501(c)(3) organization. Confirm the specific fiscal-sponsor or funding-receipt arrangement and that it can accept the grant funds.
3. U.S. citizenship or permanent residency is not required.
4. The project must have a charitable purpose and meaningful public benefit.
5. Track II Independent Fellows are described as senior, recognized innovators with a proven record of independent leadership. Competitiveness for this track is not established by the currently verified repository evidence alone.
6. The applicant must be available for the 12-month Fellowship beginning June 1, 2027 and participate in the cohort.
7. Fellows are expected to work in the open. New code and non-confidential content created during the Fellowship will be released under open licenses agreed with Mozilla. The FAQ says pre-existing materials do not automatically have to be open-sourced, but incorporating them into Fellowship outputs can subject those outputs to the resulting open license.

**Do not tick the legal eligibility acknowledgement until the applicant has verified the funding route and all applicable conditions.**

## Project concept to evaluate

**Working concept:** A vendor-neutral, local-first evidence and safety toolkit that helps small nonprofits, civic technology groups, and independent builders inspect, reproduce, and audit AI-agent actions without depending on one model vendor or a costly security consultancy.

**Problem hypothesis:** Small organizations increasingly connect AI agents to files, communications, repositories, and business systems, but often lack affordable ways to understand what an agent actually did, which tools and data it touched, whether an action can be reproduced, and whether an output is supported by evidence.

**Proposed approach:** Build an open-source Agent Skill and a local execution/evidence layer that records bounded tasks, validates backend responses, produces content hashes and receipts, separates model reasoning from deterministic computation, and provides repeatable safety and regression checks. Provide a vendor-neutral adapter interface so different Frontier AI agents can invoke the same bounded local compute backend.

**Scope boundary:** The current AI-Brain CPU is a Python software reference interpreter, not physical silicon or a trained model. The hardened CPU source is not yet present in the public skill branch. The new skill runner has been tested against a protocol stub; it is not yet connected to the original CPU engine. The proposal must describe this as work to complete, not as a finished deployed system.

## Evidence currently available

- Public repository: https://github.com/Zygros/conzetian-skill-lattice
- Draft integration PR: https://github.com/Zygros/conzetian-skill-lattice/pull/6
- Portable skill directory: https://github.com/Zygros/conzetian-skill-lattice/tree/feat/conzetian-htc-convergence-20261216/skills/ai-brain-cpu
- Execution report: https://github.com/Zygros/conzetian-skill-lattice/blob/feat/conzetian-htc-convergence-20261216/integrations/AI_BRAIN_CPU_SKILL_EXECUTION_2026-12-16.md
- CI evidence on the latest skill/test commit: 39 tests passed in both push and pull-request workflows; compileall and the configured secret-pattern scan passed.
- The original AI-Brain CPU source and its 21-test hardened suite remain separate and have not been reproduced in this branch.
- No public deployment, external pilot users, nonprofit partner, or production CPU service is currently verified in this evidence pack.

## LOI field-by-field preparation

### Section 1 — Applicant information and eligibility
The applicant must personally enter and verify:
- Legal full name and preferred name.
- Email address.
- Current location (city, country).
- Other countries where the applicant has work permission, if applicable.
- Current role and organization/affiliation.
- LinkedIn and GitHub URLs.
- Public builder profile / public work link (up to 200 words).
- Years of relevant professional experience.
- 12-month availability.
- Legal ability to receive grant funding, including the 501(c)(3) funding route.

### Section 2 — Track and focus
- Track choice requires the applicant's own decision.
- Track II is the more independent project route, but the RFP frames it for senior, recognized innovators. Evidence of field leadership and impact should be considered honestly.
- Suggested focus to evaluate: "Shared security and audit infrastructure for small organizations."
- Alternative focus: "Sovereign AI, public infrastructure and maintenance."
- Do not select a track or focus until the applicant confirms fit.

### Section 3 — Project proposal

**Proposed title (working, not final):** Open Agent Evidence Infrastructure

**Project summary (200 words max):** Applicant should explain the problem, who is affected, the proposed toolkit, how it remains vendor-neutral and locally operable, and what concrete working system will exist after 12 months.

**One-liner (30 words max):** Write a sentence describing how small organizations can verify what their AI agents actually did, using portable open tooling rather than expensive closed audit services.

**Target users (50 words max):** Candidate group to validate with real people: small nonprofits, civic-tech organizations, community groups, and independent developers that cannot afford dedicated AI security/audit teams.

**Traction to date (50 words max):** Report only evidence that can be linked and opened. Current verified evidence is a public skill/runner package with 42 passing repository tests. Do not claim live users, paying customers, deployed CPU, or external pilots without evidence.

**Primary outputs:** Technology platform/tool; educational resources; open methodologies and test fixtures.

**Project stage:** Describe the portable skill/runner as an early working integration prototype, while clearly disclosing that the original CPU source is not yet wired into it. Do not describe the full CPU as deployed.

**Project impact (150 words max):** Explain how smaller organizations could independently inspect agent actions, reproduce bounded operations, detect unsupported claims, and retain portable evidence even if a model or cloud provider changes.

**Disruption (50 words max):** The project could reduce reliance on opaque, vendor-specific audit dashboards and costly external security reviews for basic agent-operation evidence. Keep the claim proportional to what the tool can demonstrate.

**Project milestones (150 words max):**
- Q1: recover and review the CPU source; establish user requirements with small organizations; connect the actual backend to the portable skill; publish reproducible baseline.
- Q2: build local-first audit UI and adapters; add threat model, secret redaction, policy controls, and independent test fixtures.
- Q3: run bounded pilots with consent-based organizations; measure task reproducibility, audit coverage, failure detection, and setup effort.
- Q4: publish stable release, documentation, training materials, governance/maintenance plan, and results.
These are proposed milestones, not completed work.

**Charitable purpose / public benefit:** The applicant must identify who benefits beyond the project team and how outputs remain independently usable without purchasing a commercial product.

**Open work plan:** Open-source code and test fixtures; publish documentation and learning materials; public technical workshops or demonstrations. The applicant must decide which pre-existing IP to keep separate and what new outputs can be released under an agreed open license.

### Section 4 — Professional background
Applicant-authored evidence is needed for:
- 2–3 examples of shipped work and the applicant's specific role.
- Technical skills used to build and maintain the projects.
- A truthful account of leadership, collaboration, and independent execution.
- What role the applicant expects to play in the field after the Fellowship.
- What happens after the 12-month grant and who would need to support adoption.

### Section 5 — Mission alignment and motivation
Select the applicant's own top three desired Fellowship benefits. Explain any external support or other funding applications accurately.

### Section 6 — Additional information
Disclose AI assistance honestly. Mozilla says AI should support brainstorming, clarity, and translation, not replace the applicant's original ideas or voice.

## Required proof to gather before finalizing

- Confirm the U.S.-based 501(c)(3) funding route.
- Confirm the applicant's legal eligibility and 12-month availability.
- Select one primary user group and, ideally, obtain permission to cite a real conversation or letter of interest.
- Recover the original AI-Brain CPU source and reproduce its 21-test suite.
- Add a real backend adapter and demonstrate one end-to-end operation with receipts.
- Link public source code and an accessible demo if available.
- Define measurable targets that can be achieved within 12 months.

## Decision

**Current state:** PREPARED — NOT SUBMITTED.  
**Critical unresolved gate:** the 501(c)(3) funding-receipt arrangement and the applicant's own authentic LOI responses.  
**Submission authority:** reserved to the applicant. No form was opened, account created, eligibility declaration made, or application submitted by this preparation pass.
