# School IT Compliance Primer (U.S. + Minnesota)

Plain-English orientation for school IT staff and MSP technicians: **what each law, program or framework is, who it applies to, and what it means for the network and IT operations.**

> Not legal advice. Laws and guidance change; confirm obligations with the school's attorney, its data practices compliance official, or its E-Rate consultant. Snapshot: December 2026.

## 1. Two kinds of things: obligations vs. frameworks

| Type | Examples | What it means |
|---|---|---|
| **Legal / funding obligations** | FERPA, CIPA, COPPA, PPRA, Minnesota data-practices and incident-reporting laws | You *must* comply, usually because of funding or public-entity status. They rarely say *how*; they say *what outcome* (protect records, filter content, report incidents). |
| **Frameworks** | CIS Controls, NIST CSF 2.0, CISA CPGs, K12 SIX | Voluntary, but they are the "how." They are also what insurers, auditors and boards measure you against, and how you show a law's "reasonable" safeguards are in place. |

A good school GRC program picks **one framework as the backbone** (CIS Controls IG1 or K12 SIX for small teams) and maps legal obligations onto it. That is what [02-framework-crosswalk.md](02-framework-crosswalk.md) does.

## 2. Federal obligations

### FERPA – Family Educational Rights and Privacy Act
- **Applies to:** schools and districts that receive U.S. Department of Education funds (essentially all public schools, including charters).
- **Core idea:** education records are protected; disclosure generally needs parent (or eligible student) consent unless an exception applies (for example "school official" with a legitimate educational interest – which is how most edtech vendors are covered).
- **What it means for IT:**
  - Use "reasonable methods" to ensure only authorized people reach education records → access control, MFA, role-based access, segmentation of staff vs. student networks.
  - Vendor contracts must keep vendors under the school's direct control over the data → data-privacy agreements, vendor inventory.
  - Know where student data lives (SIS, LMS, Google/Microsoft tenants, file shares, backups).
- **Watch:** the Department of Education has listed FERPA amendments on its regulatory agenda; check the Student Privacy Policy Office (studentprivacy.ed.gov) for current rules.

### PPRA – Protection of Pupil Rights Amendment
- Governs surveys and data collection on sensitive topics and the use of student data for marketing. Matters when IT deploys survey tools or edtech that collects data beyond instruction.

### CIPA – Children's Internet Protection Act (E-Rate)
- **Applies to:** schools and libraries receiving **E-Rate** discounts for internet access or internal connections (and some other federal funds).
- **Requires:** a technology protection measure (content filter) blocking obscene images, child pornography, and material harmful to minors; an internet safety policy adopted after a public meeting/hearing; monitoring of minors' online activities; and education on appropriate online behavior (social media, cyberbullying).
- **What it means for IT:**
  - Filtering must cover **every network minors use** – every SSID, wired ports, and school devices off-campus if the policy says so.
  - **Keep evidence:** filter policy exports, test results from each SSID, the board-approved policy and meeting record. E-Rate audits (PQA/BEAR reviews) ask for these.

### COPPA – Children's Online Privacy Protection Act (FTC)
- **Applies to:** online services collecting personal information from children **under 13** – i.e., the edtech vendors, not the school directly. Schools can consent on behalf of parents for **educational** use under long-standing FTC guidance.
- **2025 amendments:** the FTC's amended COPPA Rule took effect June 23, 2025, with full compliance required by April 22, 2026 (stricter third-party disclosure consent, data-retention policies, security programs). The FTC chose **not** to finalize proposed edtech/school-specific changes, to avoid conflicting with future FERPA rules.
- **What it means for IT:** vet K-8 apps before approving them; keep an approved-app list; prefer vendors that sign a data-privacy agreement and can show their COPPA posture.

### FCC Schools and Libraries Cybersecurity Pilot Program
- A three-year, up-to-$200M pilot (administered by USAC) funding cybersecurity services and equipment for **selected** participants. Participants were chosen in January 2025; first funding commitments went out December 2025.
- **Relevance:** if your school is a participant, there are E-Rate-style bidding, invoicing, reporting and audit duties. If not, it signals where federal funding for K-12 cyber is heading – firewall/NGFW, MFA, EDR, DNS security are typical eligible categories.

## 3. Minnesota obligations

Minnesota **charter schools are public schools** and are covered by the Minnesota Government Data Practices Act (MGDPA, Chapter 13) the same as districts.

### Minn. Stat. § 13.32 – Educational data (Student Data Privacy, 2022 amendments)
- Classifies educational data as private and limits release.
- **Technology providers** (vendors providing school-issued devices or contracting for educational software/services) are bound by data-practices rules, **do not own** the educational data, and **may not use it for commercial purposes** (marketing/advertising).
- Contracts with technology providers must include **security safeguard requirements** for educational data.
- School-issued devices: limits on a provider or school **remotely accessing** a student's school-issued device except for specific purposes (e.g., responding to a theft report, a safety threat, or a student-initiated request), with notice requirements.
- Schools must notify parents about curriculum, testing and assessment technology providers with access to educational data.
- **What it means for IT:** maintain a vendor inventory with signed contract language; document any remote-access/monitoring capability on student devices and how it's restricted; be able to show the parent notice.

### Minn. Stat. § 13.055 – Breach of security of government data
- A government entity (including school districts and charter schools) must **notify affected individuals** of a breach of private or confidential data, investigate, and prepare a **report on the facts and results of the investigation**. Large breaches trigger consumer-reporting-agency notification.
- **What it means for IT:** logs and forensic data must exist and be retained long enough to determine what was accessed.

### Minn. Stat. § 16E.36 – Cybersecurity incident reporting (effective Dec. 1, 2024)
- Public agencies – **explicitly including school districts and charter schools** – must report cybersecurity incidents to the state (**MNIT / BCA**) **within 72 hours** of reasonably identifying them.
- **Vendors/contractors** serving a public agency must report incidents affecting that agency **to the agency**.
- Reports are classified as security information.
- **What it means for IT / MSPs:**
  - Put the MNIT reporting form link and the 72-hour clock in the incident response plan.
  - If you are an MSP, your contract and runbook should say how fast you tell the school.
  - Without centralized logs (syslog/SIEM), you may not know you have an incident in time.

### Other Minnesota items worth knowing
- **Minn. Stat. § 325E.61** – private-sector breach notification; relevant to vendors holding school data.
- **MDE / MNIT resources** – MNIT offers cybersecurity services and guidance to K-12; check current offerings.

## 4. Frameworks (the "how")

| Framework | Owner | Best for | Notes |
|---|---|---|---|
| **K12 SIX Essential Cybersecurity Protections** | K12 SIX (nonprofit ISAC for K-12) | The **first** list a school should work from | Updated yearly (2026 edition current); comes with implementation rubrics and a district self-assessment; aligned to CIS Controls and CISA CPGs |
| **CIS Critical Security Controls v8.1** | Center for Internet Security | Prescriptive technical baseline | **IG1** = essential hygiene for small IT teams (most schools start here); IG2 adds segmentation, logging depth, etc. |
| **CISA Cross-Sector Cybersecurity Performance Goals (CPG 2.0)** | CISA | Minimum outcomes; what CISA expects of critical infrastructure (education is a subsector) | CPG 2.0 (Dec 2025) adds a governance component and aligns to NIST CSF 2.0 |
| **NIST Cybersecurity Framework 2.0** | NIST | Board/leadership language and program structure | Six functions: **Govern, Identify, Protect, Detect, Respond, Recover** |
| **CISA "Protecting Our Future" (K-12 report)** | CISA | Executive guidance | Recommends investing in the most impactful steps, recognizing resource limits, and joining collaborative groups (K12 SIX, MS-ISAC) |

### Cyber insurance – the de facto standard
Insurance questionnaires often decide what a school *actually* has to do this year. Common hard requirements: **MFA** (email, remote access, admin accounts), **EDR** on endpoints, **offline/immutable backups** tested, **patching cadence**, **security awareness training**, **segmentation**, and an **incident response plan**. Keep the last questionnaire next to your self-assessment and treat any "No" as a top-priority gap.

## 5. Governance basics a small school can actually do

- **Named owner:** someone (tech director, business manager, or MSP lead) owns cybersecurity risk and reports to the board at least yearly.
- **Policies (short is fine):** acceptable use, internet safety (CIPA), data privacy/vendor management, incident response, backup/recovery, account management.
- **Risk register:** one table of risks, owner, status, target date. The gap assessment's remediation plan is a good start.
- **Vendor inventory:** every app/service holding student or staff data, its contract/DPA status, and its data location.
- **Annual cycle:** self-assess (K12 SIX / [03-self-assessment.md](03-self-assessment.md)) → update plan → report to board → tabletop exercise.

## 6. Key sources

- U.S. Dept. of Education Student Privacy Policy Office – studentprivacy.ed.gov
- FCC – CIPA consumer guide; USAC E-Rate program pages
- FTC – COPPA Rule (16 CFR 312), Federal Register, April 22, 2025
- FCC / USAC – Schools and Libraries Cybersecurity Pilot Program
- Minnesota Statutes §§ 13.32, 13.055, 16E.36, 325E.61 – revisor.mn.gov
- MNIT – Cybersecurity Incident Reporting – mn.gov/mnit
- K12 SIX Essentials Series – k12six.org
- CIS Controls v8.1 – cisecurity.org
- CISA Cross-Sector CPGs – cisa.gov
- NIST CSF 2.0 – nist.gov/cyberframework
