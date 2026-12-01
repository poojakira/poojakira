<!-- Profile README for @poojakira -->
<p align="center">
  <img src="assets/profile-banner.svg" alt="Pooja Kiran — Technical Program Manager. Strategy, engineering judgment and accountable delivery." width="100%" />
</p>

# Pooja Kiran

**Technical Program Manager | AI Governance, Security & Engineering Delivery**

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [Resumes](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#explore) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [ORCID](https://orcid.org/0009-0004-2010-9350)

I turn technical strategy into accountable delivery by connecting product priorities, engineering decisions and cross-functional execution. I bring **5+ years of combined experience** in software engineering, technical program management, AI security and applied research, including **3+ years of full-time professional experience and one year as a Technical Program Manager**.

My focus is technology that can be built, evaluated and trusted: complex software programs, AI agent governance, cloud identity, model supply-chain security and reproducible security investigations.

## Leadership impact

| Outcome | How it was achieved |
| --- | --- |
| **>92% on-time milestone delivery** | Translated software, cloud and API roadmaps into sprint commitments, resource plans and dependency checkpoints at Vanguard Sourcing. |
| **30% reduction in post-release defect escapes** | Integrated API security reviews, threat modeling, CI/CD release gates and root-cause analysis into delivery. |
| **3 squads · 12+ technical professionals** | Coordinated engineering, QA and design teams, aligning US and India stakeholders on priorities and phased releases. |
| **1,755 passing individual tests** | Developed and evaluated four independent engineering candidates with source-pinned evidence and explicit release boundaries. |

The first three rows describe professional delivery at Vanguard Sourcing; the employment outcome percentages are owner-reported. The test total is from four November 18, 2026 reviewed candidates, excluding skipped tests and separately reported native subtests. All four release assessments remain **PARTIAL**.

## Professional experience

| Role | Organization and scope |
| --- | --- |
| Technical Program Manager — Software & Security Delivery | Vanguard Sourcing · Aug 2023 – Jul 2024 · full-time |
| Associate Technical Project Coordinator & Software Engineer | Vanguard Sourcing · Jan 2021 – Jul 2023 · full-time |
| Independent Engineering & AI Security Research | Aug 2024 – Present · independent projects and research |
| Technical Collaborator | Cerberus · Sep – Oct 2026 · short-term collaboration |
| Student Worker III – IT Grader | Arizona State University · Jan 2025 – May 2026 · part-time |

Coordinated 31 months of client web and API delivery during my associate role, contributing Python, SQL and REST API development alongside requirements, UAT and release documentation. At Cerberus, verified attribution across three authenticated gateway identities and observed zero duplicates in identical test-batch replays. At ASU, provided rubric-based technical feedback across security compliance, configuration management and web programming. Independent work and academic participation are not represented as additional full-time employment.

## Engineering portfolio

Four interconnected trust boundaries: what software can execute, who has authority, what artifacts can be inspected, and how security decisions can be investigated.

| Engineering solution | Intended value | Reviewed candidate results |
| --- | --- | --- |
| [MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway) | Review agent authorization and actual tool execution before relying on automation. | 834 passed · 81.80% |
| [AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard) | Review policy and trust risks before granting broader access. | 272 passed · 3 skipped · 77.15% |
| [HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner) | Inspect model artifacts without executing them. | 317 passed · 3 skipped · 76.08% |
| [Attack Detection Engine / Aegis HealthSec](https://github.com/poojakira/attack-detection-engine) | Challenge synthetic security findings using retained evidence and same-dataset reruns. | 332 passed · 82.47% |

[Verification and limitations index](RESUME_METRICS_EVIDENCE.md) · [Explore project case studies](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#work)

The November local results are not current default-branch or production claims. A separate December 1 hosted Aegis regression reproduced the same reviewed candidate. Detailed scope and remaining controls are available below.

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
<summary><strong>Additional engineering and research repositories</strong></summary>

- [LLM Red-Team Framework](https://github.com/poojakira/llm-redteam-framework) — structured adversarial testing for LLM applications.
- [Dataset Poisoning Detector](https://github.com/poojakira/dataset-poisoning-detector) — dataset-integrity and poisoning analysis.
- [Adversarial ML Lab](https://github.com/poojakira/adversarial-ml-lab) — experiments and tests for adversarial machine learning.
- [ML Security Benchmark Suite](https://github.com/poojakira/mlsec-benchmark-suite) — evaluation harnesses for ML security.
- [Unified ML Security Platform](https://github.com/poojakira/unified-ml-security-platform) — integrated ML security tooling.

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

Interested in U.S.-based technical program management, engineering program leadership, AI/security programs and research program delivery. Open to relocation and on-site or hybrid opportunities.

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [ORCID](https://orcid.org/0009-0004-2010-9350) · [Email](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#contact)

---

<sub>Engineering metrics are tied to specific reviewed source commits and bounded verification. No production deployment, customer adoption, universal detection effectiveness or independent certification is implied. See the linked assessments and licenses before reuse.</sub>
