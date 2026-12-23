# Pooja Kiran

**Technical Program Manager | Software Delivery, Cross-Functional Engineering & API Security**

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [TPM resume (PDF)](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_TPM_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [Contact](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#contact)

I coordinate software delivery across engineering, QA and design, bringing hands-on Python, SQL and API engineering experience to program planning, dependency management, release readiness and risk decisions.

I have **5+ years of combined experience** across software engineering, technical program management, AI security and applied research. That total includes **3+ years of full-time professional experience and one year as a Technical Program Manager**; the remainder is part-time university employment, independent engineering and academic research rather than full-time industry employment.

## Professional delivery

- **Technical Program Manager (Aug 2023 – Jul 2024):** coordinated software, cloud and API releases involving 12+ engineering, QA and design professionals. Reported >92% on-time milestone delivery and a 30% reduction in post-release defect escapes.
- **Associate Technical Project Coordinator & Software Engineer (Jan 2021 – Jul 2023):** translated client requirements into sprint tasks, coordinated UAT and release documentation, and contributed backend code.
- **M.S., Information Technology**, Arizona State University, May 2026 (GPA 3.87/4.00).

The delivery outcomes above are owner-reported from full-time work at a private company (confidential employer). Independent engineering projects and academic work are separate from full-time industry employment.

## Selected independent engineering

| Project | What it demonstrates |
| --- | --- |
| [MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway) | Authorization, release criteria and testable agent-tool execution decisions. |
| [HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner) | Risk identification and review of model artifacts without executing them. |

Additional engineering: [AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard) · [Attack Detection Engine](https://github.com/poojakira/attack-detection-engine).

These are independently developed, bounded engineering candidates, not commercial production deployments. All four November 18 reviewed release assessments remain PARTIAL. The dated baseline of 1,755 passing individual tests measures candidate verification, not commercial impact. [Dated engineering evidence and limitations](https://github.com/poojakira/Pooja_Kiran_Portfolio_Website/blob/main/docs/ENGINEERING_EVIDENCE.md) · [Evidence index](RESUME_METRICS_EVIDENCE.md).

Open to full-time technical program management and technical project management roles across the U.S.; available for on-site or hybrid work and relocation.

<details>
<summary><strong>Technical evidence, candidate scope and release limitations</strong></summary>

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
<summary><strong>Professional experience</strong></summary>

| Role | Organization and scope |
| --- | --- |
| Technical Program Manager — Software & Security Delivery | Private Company (Confidential Employer) · Aug 2023 – Jul 2024 · full-time |
| Associate Technical Project Coordinator & Software Engineer | Private Company (Confidential Employer) · Jan 2021 – Jul 2023 · full-time |
| Independent Engineering & AI Security Research | Aug 2024 – Present · independent projects and research |
| Technical Collaborator | Cerberus · Sep – Oct 2026 · short-term collaboration |
| Student Worker III – IT Grader | Arizona State University · Jan 2025 – May 2026 · part-time |

Coordinated 31 months of client web and API delivery during my associate role, contributing Python, SQL and REST API development alongside requirements, UAT and release documentation. At Cerberus, verified attribution across three authenticated gateway identities and observed zero duplicates in identical test-batch replays. At ASU, provided rubric-based technical feedback across security compliance, configuration management and web programming. Independent work and academic participation are not represented as additional full-time employment.

</details>

## Research & education

- **IEEE INDICON 2023 — first-listed author:** [A Personalized E-Learning System Using Reinforcement Learning Through Satellite](https://ieeexplore.ieee.org/document/10440852). Evaluated Q-learning across three learner scenarios and ten episodes each.
- **KSCST 46th Series:** contributed adaptive learning software and research documentation to funded project 46S_BE_5506 within a three-student team.
- **IOSR-JCE 2023 — co-author:** Smart Charge Pro, research on electric vehicle charging infrastructure. [Research profile](https://orcid.org/0009-0004-2010-9350).

**Arizona State University** — M.S., Information Technology, May 2026 · GPA 3.87/4.00  
**M. S. Ramaiah University of Applied Sciences** — B.Tech., Computer Science & Engineering, 2023  
**AWS Academy Graduate** — Cloud Architecting (Apr 2025) · Cloud Security Foundations (Nov 2025)

## Core capabilities

**Program leadership:** Technical strategy · Roadmaps · Agile/Scrum · Resource allocation · Dependency management · RAID/RACI · KPI reporting · Stakeholder alignment · Release governance · UAT

**Engineering:** Python · SQL · REST APIs · FastAPI · PostgreSQL · React · Docker · AWS · CI/CD

**AI and security:** MCP · Agent authorization · Cloud IAM · Application and API security · Threat modeling · Model artifact inspection · Adversarial evaluation

**Research assurance:** Experiment design · Regression testing · Evidence traceability · SARIF · Audit logging · Reproducible evaluation

## Resumes & contact

| Resume | PDF |
| --- | --- |
| Technical Program Manager | [Engineering delivery](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_TPM_Resume.pdf) |
| Security Technical Program Manager | [AI & cybersecurity](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_Security_TPM_Resume.pdf) |
| Research Program Manager | [AI safety & research operations](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_Research_Program_Manager_Resume.pdf) |
| Technical Program Manager — Detailed | [AI governance & product delivery](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_TPM_Expanded_Resume.pdf) |

Interested in U.S.-based technical program and technical project management, particularly software delivery and security-related programs. Open to relocation and on-site or hybrid opportunities.

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [ORCID](https://orcid.org/0009-0004-2010-9350) · [Email](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#contact)
