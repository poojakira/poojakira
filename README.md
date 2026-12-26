# Pooja Kiran

**Technical Program Manager | Product Management, AI Security & Partner Enablement**

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [Resume (PDF)](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_Product_Manager_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [Contact](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#contact)

I have 3+ years of industry experience delivering client-facing web, cloud and API applications, first as a software engineer and project coordinator and then as a Technical Program Manager. I gather requirements with customers, decide what ships first when requests compete, and get releases ready with engineering and QA. Since 2024 I have built AI agent security tools and tested one of them in an integration with a security startup.

## Selected work

| Case study | What I did | Evidence |
| --- | --- | --- |
| [Partner co-development: Cerberus](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-partner) | Mapped AI agent gateway telemetry to a security startup's event schema, fixed delivery issues, and verified attribution for 3 authenticated identities with no duplicates on replay | Partner-verified. Detector effectiveness and production use were not assessed |
| [Customer discovery: Honeywell Aerospace × ASU](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-discovery) | Interviewed 4 of 12 industry participants, turned their needs into requirements, compared 4 platforms, built a $120,000 proposed first-year plan | Candidate-reported. Academic proposal, not funded or built |
| [Security governance: EPS Research](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-governance) | Turn AI agent governance requirements into acceptance criteria and recommend implementation order | Public contributor role. Research unpublished |
| [Delivery: Private Company (Confidential Employer)](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-delivery) | Ran delivery for client web, cloud and API releases. Over 92% of milestones on time and 30% fewer reported post-release defects | Candidate-reported |

## Security products

Independent products, not commercially released. Each release assessment is PARTIAL.

| Product | Problem it addresses |
| --- | --- |
| [MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway) | Control which tools an AI agent may call before the call runs, and keep an audit record of each decision |
| [AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard) | Find risky permissions in an AI agent's IAM policies before deployment |
| [HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner) | Review a model artifact for unsafe serialization and provenance gaps without running it |
| [Aegis HealthSec](https://github.com/poojakira/attack-detection-engine) | Turn synthetic healthcare access logs into findings and cases an analyst can challenge |

Supporting infrastructure: [ATT&CK v19 Core](https://github.com/poojakira/attack-v19-core) (typed MITRE ATT&CK data for downstream tools). Product management practice: [Carrier OS](https://github.com/poojakira/pooja_carrier-website).

## Experience

| Role | Organization | Dates |
| --- | --- | --- |
| AI Security & Governance (Contributor) | EPS Research | Nov 2026 – Present |
| Technical Collaborator | Cerberus | Sep 2026 – Oct 2026 |
| Student Worker III – IT Grader | Arizona State University · part-time | Jan 2025 – May 2026 |
| Business & Compliance Lead | Honeywell Aerospace × ASU · externship | Aug 2025 – Dec 2025 |
| Technical Program Manager – Software & Security Delivery | Private Company (Confidential Employer) · full-time | Aug 2023 – Jul 2024 |
| Associate Technical Project Coordinator & Software Engineer | Private Company (Confidential Employer) · full-time | Jan 2021 – Jul 2023 |

The 3+ years are the two full-time roles. Counting part-time university work, the externship and independent engineering gives 5+ years of combined experience. That total includes 3+ years of full-time professional experience and one year as a Technical Program Manager. Overlapping activities are not counted twice. The >92% on-time milestone delivery and 30% reduction in post-release defect escapes are owner-reported.

## Education and research

**Master of Science in Information Technology**, Arizona State University, Aug 2024 – May 2026  
**B.Tech., Computer Science & Engineering**, M. S. Ramaiah University of Applied Sciences, 2023  
AWS Academy Graduate: Cloud Architecting (Apr 2025), Cloud Security Foundations (Nov 2025)

- IEEE INDICON 2023, first-listed author: [A Personalized E-Learning System Using Reinforcement Learning Through Satellite](https://ieeexplore.ieee.org/document/10440852)
- IOSR-JCE 2023, co-author: Smart Charge Pro, research on electric vehicle charging infrastructure
- KSCST 46th Series funded project 46S_BE_5506, contributor · [ORCID](https://orcid.org/0009-0004-2010-9350)

<details>
<summary><strong>Engineering verification evidence (November 18, 2026 reviewed candidates)</strong></summary>

### [Agent → Tool: MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway)

Agent developers submit bounded MCP requests, change capability permissions, and inspect real fixed-child execution receipts and disposable tool-side state in a local policy workbench. Default-deny policy and execution outcomes remain distinct.

- **834 passed / 0 skipped · 81.80% local statement coverage** at source [`d2e7b6ea7c1a`](https://github.com/poojakira/mcp-agent-security-gateway/blob/d2e7b6ea7c1a1f9cb0fb71f73d0a692d8fa0410c/README.md).
- Broader MCP conformance, arbitrary-server OS containment, externally anchored audit, and deployment-specific privacy/recovery gates remain open.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/mcp-agent-security-gateway/4f83f01a3ed8aca5639143fe2179afb0f864f46e/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/mcp-agent-security-gateway/blob/4f83f01a3ed8aca5639143fe2179afb0f864f46e/release-evidence/RELEASE_ASSESSMENT.md) · [Draft review](https://github.com/poojakira/mcp-agent-security-gateway/pull/194)

### [Identity → Authority: AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard)

Cloud developers review bounded IAM and trust policies through the actual static scanners, navigate statement evidence, compare policy edits, and export SARIF 2.1.0. The engine has **24 static checks plus 1 additional live-context check**; the local studio requires no AWS credentials.

- **272 passed / 3 skipped · 77.15% local statement coverage** at source [`abe1c0a1e595`](https://github.com/poojakira/aws-agent-identity-guard/blob/abe1c0a1e5953b18eae762a5c41f400ff677adb2/README.md).
- The **3 skips cover the absent legacy TestRulesModule API**, not missing AWS credentials. Static findings do not determine effective AWS permissions or prove exploitability.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/aws-agent-identity-guard/a396433a4070a0ddc68aa83f9b1093e87fc3224f/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/aws-agent-identity-guard/blob/a396433a4070a0ddc68aa83f9b1093e87fc3224f/release-evidence/RELEASE_ASSESSMENT.md) · [Draft review](https://github.com/poojakira/aws-agent-identity-guard/pull/75)

### [Artifact → Review: HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner)

ML supply-chain reviewers compare supported local artifacts through a sealed static worker, inspecting hashes, metadata, structure, and concern evidence without loading a model.

- **317 passed / 3 skipped · 76.08% local statement coverage · 6 separate passing subtests** at source [`ab26ad5cd6fe`](https://github.com/poojakira/hf-model-provenance-scanner/blob/ab26ad5cd6fe28ae1b0986e20da46be9ebb2f27a/README.md).
- **Independent closing review is BLOCKED.** Static inspection does not establish publisher identity, training lineage, behavioral safety, model equivalence, or absence of backdoors.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/hf-model-provenance-scanner/ed25d66b72e374f86e2975930b0ed83b9acf3c09/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/hf-model-provenance-scanner/blob/ed25d66b72e374f86e2975930b0ed83b9acf3c09/release-evidence/RELEASE_ASSESSMENT.md) · [Draft review](https://github.com/poojakira/hf-model-provenance-scanner/pull/103)

### [Telemetry → Investigation: Attack Detection Engine / Aegis HealthSec](https://github.com/poojakira/attack-detection-engine)

Analysts import bounded synthetic FHIR AuditEvent data into a local React/FastAPI investigation workbench, inspect canonical detector/correlation evidence persisted in PostgreSQL, change thresholds, rerun the same dataset, and export checksummed reports. This is batch investigation.

- **332 passed / 0 skipped · 82.47% local statement coverage** at source [`aa45efd2f9f7`](https://github.com/poojakira/attack-detection-engine/blob/aa45efd2f9f7e229a0ae7b7f8d77adac18d96e83/README.md).
- Historical hosted [CI run 44431212087](https://github.com/poojakira/attack-detection-engine/actions/runs/44431212087) was **queued / NOT VERIFIED** at the November 19, 2026 18:12 UTC recheck. A separate [December 1 hosted regression](https://github.com/poojakira/Pooja_Kiran_Portfolio_Website/actions/runs/46730578320) reproduced the same reviewed candidate with 332 passing tests and 82.47% coverage. This does not establish production readiness. Hard parser/detector process deadlines, complete FHIR conformance, PHI/privacy/recovery/load approval, and hostile public hosting remain open.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/attack-detection-engine/875299dd6a7ed061df792d1150371c688383fc05/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/attack-detection-engine/blob/875299dd6a7ed061df792d1150371c688383fc05/release-evidence/RELEASE_ASSESSMENT.md) · [Draft review](https://github.com/poojakira/attack-detection-engine/pull/58)

The full browser interfaces run locally using each candidate README. Each assessment links a free guided notebook; its committed cells were executed locally, while the hosted Colab kernel remains **NOT VERIFIED**. There is no verified public hosted full security application. The notebooks and synthetic fixtures do not establish multi-user isolation, continuous monitoring, or production readiness.

</details>

<details>
<summary><strong>Resume versions</strong></summary>

The [primary resume](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_Product_Manager_Resume.pdf) and a [Technical Program Manager version](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_TPM_Resume.pdf) are the two current PDFs. Three earlier versions (Pooja_Kiran_Security_TPM_Resume.pdf, Pooja_Kiran_Research_Program_Manager_Resume.pdf, Pooja_Kiran_TPM_Expanded_Resume.pdf) were retired on December 25, 2026 and remain in the portfolio's Git history. Across reviewed candidates, the dated baseline of 1,755 passing individual tests measures engineering verification only, not customer adoption. [Evidence index](RESUME_METRICS_EVIDENCE.md).

</details>
