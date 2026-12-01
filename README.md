<!-- Profile README for @poojakira -->
<p align="center">
  <img src="https://raw.githubusercontent.com/poojakira/poojakira/main/assets/profile-banner.svg" alt="Pooja Kiran — Technical Program Management, Software Engineering and AI Security Research" width="100%" />
</p>
<h1 align="center">Pooja Kiran</h1>
<p align="center"><strong>Technical Program Management | AI, Security & Research</strong></p>
<p align="center">
  <a href="https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/">Portfolio</a> ·
  <a href="https://www.linkedin.com/in/poojakiran/">LinkedIn</a> ·
  <a href="https://orcid.org/0009-0004-2010-9350">Research / ORCID</a>
</p>

> A technical decision is only as strong as the evidence behind it, the risks it accounts for, and the team's ability to execute it.

I work at the intersection of technical strategy, engineering execution, and AI security research. My background spans 5+ years of combined software engineering, technical program management, AI security and applied research, including 3+ years of full-time professional experience and one year as a Technical Program Manager. Graduate study, part-time work and independent research are distinguished from full-time employment.

I translate ambiguous problems into executable programs: defining scope, aligning stakeholders, resolving engineering dependencies, establishing measurable acceptance criteria, and connecting technical decisions to delivery outcomes. My research examines how increasingly autonomous software systems can operate within demonstrable boundaries of authority, accountability, and trust.

## Professional impact

| Dimension | Experience |
| --- | --- |
| Technical program delivery | Led software, cloud, and API programs across 3 cross-functional squads and 12+ engineers, QA professionals, and designers. |
| Execution and governance | Managed roadmaps, sprint planning, dependencies, risk registers, and stakeholder alignment; aligned US and India stakeholders on program milestones and delivery priorities. |
| Engineering quality | Integrated API security reviews, threat modeling, CI/CD release gates, and root-cause analysis into delivery workflows; integrated quality and security checks into software delivery. |
| Research and technical evaluation | Developed reproducible software and AI security experiments with explicit assumptions, regression tests, traceable evidence, and documented limitations. |

## Engineering and research portfolio

My public projects examine four interconnected problems: **what software can execute, who has authority, what artifacts can be trusted, and how decisions can be investigated.**

| Research problem | Project | Reviewed local verification |
| --- | --- | --- |
| Agent execution and policy enforcement | [MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway) | 834 passed · 81.80% coverage |
| Workload identity and authorization | [AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard) | 272 passed · 3 skipped · 77.15% coverage |
| AI model supply-chain inspection | [HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner) | 317 passed · 3 skipped · 76.08% coverage |
| Security telemetry and investigation | [Attack Detection Engine / Aegis HealthSec](https://github.com/poojakira/attack-detection-engine) | 332 passed · 82.47% coverage |

**1,755 passing tests** across these four specific reviewed candidates (excluding separately reported subtests). These are November 18, 2026 local verification snapshots, not current production or deployment claims. All four release assessments were **PARTIAL** at that review. See the [evidence index](RESUME_METRICS_EVIDENCE.md).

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
- Hosted [CI run 44431212087](https://github.com/poojakira/attack-detection-engine/actions/runs/44431212087) was **queued / NOT VERIFIED** at the November 19, 2026 18:12 UTC recheck. Hard parser/detector process deadlines, complete FHIR conformance, PHI/privacy/recovery/load approval, and hostile public hosting remain open.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/attack-detection-engine/875299dd6a7ed061df792d1150371c688383fc05/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/attack-detection-engine/blob/875299dd6a7ed061df792d1150371c688383fc05/release-evidence/RELEASE_ASSESSMENT.md) · [Draft review](https://github.com/poojakira/attack-detection-engine/pull/58)

The full browser interfaces run locally using each candidate README. Each assessment links a free guided notebook; its committed cells were executed locally, while the hosted Colab kernel remains **NOT VERIFIED**. There is no verified public hosted full security application. The notebooks and synthetic fixtures do not establish multi-user isolation, continuous monitoring, or production readiness.

</details>

### Additional research

- [LLM Red-Team Framework](https://github.com/poojakira/llm-redteam-framework) — structured adversarial testing for LLM applications.
- [Dataset Poisoning Detector](https://github.com/poojakira/dataset-poisoning-detector) — dataset-integrity and poisoning analysis.
- [Adversarial ML Lab](https://github.com/poojakira/adversarial-ml-lab) — experiments and tests for adversarial machine learning.
- [ML Security Benchmark Suite](https://github.com/poojakira/mlsec-benchmark-suite) — evaluation harnesses for ML security.
- [Unified ML Security Platform](https://github.com/poojakira/unified-ml-security-platform) — integrated ML security tooling.

## Professional and academic background

| Organization | Role / qualification |
| --- | --- |
| Independent engineering & AI security research | Aug 2024 – Present · independent projects and research |
| Vanguard Sourcing | Technical Program Manager — Software & Security Delivery (2023–2024) |
| Vanguard Sourcing | Associate Technical Project Coordinator & Software Engineer (2021–2023) |
| Arizona State University | M.S. Information Technology, 2026 · GPA 3.87/4.00 |
| Arizona State University | Graduate IT Grader (2025–2026) |
| Honeywell Aerospace × ASU Technology Innovation Lab | Business & Compliance Lead, AEROSEC academic externship (2025) |
| M. S. Ramaiah University of Applied Sciences | B.Tech. Computer Science and Engineering, 2023 |

Research contributions include peer-reviewed IEEE INDICON work on reinforcement learning for personalized satellite-enabled education and a KSCST-supported CubeSat research project. [Explore my research record](https://orcid.org/0009-0004-2010-9350).

## Areas of expertise

**Program leadership:** Technical roadmaps · Cross-functional delivery · Agile execution · Dependency management · Risk and release governance · Stakeholder communication

**Engineering:** Python · SQL · Rust · C++ · REST APIs · FastAPI · Docker · AWS · CI/CD

**AI and security research:** Agent authorization · Model Context Protocol · Application and API security · Cloud IAM · Threat modeling · AI model supply-chain security · Adversarial evaluation

**Assurance:** Automated regression testing · Evidence-driven release decisions · SARIF · CodeQL · Security telemetry · Reproducible experiments

## Operating principles

- Define success and failure before implementation.
- Make ownership, authority, assumptions, and dependencies explicit.
- Treat security and reliability as design constraints rather than late-stage checks.
- Separate demonstrated capabilities from unverified claims.
- Communicate technical complexity through decisions, risks, and measurable outcomes.

## Connect

I am interested in technical program management, engineering program leadership, and applied AI/security research opportunities where engineering judgment and disciplined execution matter.

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [ORCID](https://orcid.org/0009-0004-2010-9350) · Email: poojakiranbhardwaj@gmail.com

---

<sub>Public project metrics are tied to specific candidate commits and bounded local verification. They do not imply production deployment, customer adoption, universal detection effectiveness, or independent certification. Consult each project's evidence, limitations, and license before reuse.</sub>
