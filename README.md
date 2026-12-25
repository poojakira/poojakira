# Pooja Kiran

**Technical Program Manager | Software Delivery, Engineering Programs & Security**

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [TPM resume (PDF)](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_TPM_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [Contact](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#contact)

My background combines software development with technical project coordination and program delivery. I work on requirements, engineering dependencies, delivery risks, QA handoffs and release readiness, with software and security knowledge to support technical decisions.

## Program management capabilities

- Cross-functional engineering delivery, program planning and technical requirements
- Dependency tracking, risk identification and mitigation, release readiness
- Stakeholder communication, engineering and QA coordination, delivery accountability

## Career progression

| Role | Organization and dates |
| --- | --- |
| Technical Program Manager, Software & Security Delivery | Private Company (Confidential Employer) · Aug 2023 to Jul 2024 |
| Associate Technical Project Coordinator & Software Engineer | Private Company (Confidential Employer) · Jan 2021 to Jul 2023 |

I progressed from Python, SQL and REST API development alongside project coordination into a formal technical program management role.

### Selected delivery responsibilities

- Coordinated software and API releases, milestone planning, dependencies and stakeholder communication.
- Coordinated QA handoffs and user acceptance testing, maintained API validation checklists and followed up on delivery risks.
- Worked on API security reviews, threat modeling, release gates and defect follow-up.

### Other experience

- Student Worker III – IT Grader, Arizona State University (Jan 2025 to May 2026, part-time university employment).
- Technical Collaborator, Cerberus (Sep to Oct 2026, short-term technical collaboration).
- Independent AI security research and engineering (Aug 2024 to present; not represented as industry employment).

## Selected independent technical projects

| Project | Problem and design focus |
| --- | --- |
| [MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway) | Agent tool authorization, failure handling and evidence of execution. |
| [HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner) | Static inspection of model artifacts and supply-chain risks without loading models. |
| [AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard) | IAM policy review, risk findings and CI integration. |

These projects demonstrate independent engineering judgment, not commercial deployment or enterprise program ownership. [Engineering evidence and limitations](https://github.com/poojakira/Pooja_Kiran_Portfolio_Website/blob/main/docs/ENGINEERING_EVIDENCE.md) · [Evidence index](RESUME_METRICS_EVIDENCE.md).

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

## Research & education

- **IEEE INDICON 2023 | first-listed author:** [A Personalized E-Learning System Using Reinforcement Learning Through Satellite](https://ieeexplore.ieee.org/document/10440852). Evaluated Q-learning across three learner scenarios and ten episodes each.
- **KSCST 46th Series:** contributed adaptive learning software and research documentation to funded project 46S_BE_5506 within a three-student team.
- **IOSR-JCE 2023 | co-author:** Smart Charge Pro, research on electric vehicle charging infrastructure. [Research profile](https://orcid.org/0009-0004-2010-9350).

**Arizona State University** | M.S., Information Technology, May 2026  
**M. S. Ramaiah University of Applied Sciences** | B.Tech., Computer Science & Engineering, 2023  
**AWS Academy course completions** | Cloud Architecting (Apr 2025) · Cloud Security Foundations (Nov 2025)

## Resume and contact

[Technical Program Manager resume (PDF)](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_TPM_Resume.pdf) · [Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [Contact](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#contact)

Interested in full-time technical program and technical project management roles in the United States, with a focus on software delivery and security-related programs. Open to relocation and on-site or hybrid work.
