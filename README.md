# Pooja Kiran

**Security Product Management | AI Security, Identity & Access Management (IAM) | Architecture & Product Decisions**

I design controls for AI agents and define what reviewers need to see before release. A gateway can authorize a tool call. Only evidence from the receiving system can tell us what changed.

[Compare authorization with execution in the local lab](https://github.com/poojakira/mcp-agent-security-gateway/tree/ff2072a4608cd524b51ff15da849ef38efd9a05d/labs/partner_enablement) · [Review a controlled IAM policy change](https://github.com/poojakira/aws-agent-identity-guard/blob/0e0a0dd3b9c897585bf073018b7c94f245b26083/docs/PRODUCT.md)

## Delivery and partner outcomes

- **Partner-verified.** I report that Cerberus confirmed attribution for three authenticated identities and zero additional records on exact replay. The test covered delivery and attribution only. The correspondence is private.
- **Candidate-reported.** I report >92% on-time milestone delivery and a 30% reduction in reported post-release defects as Technical Program Manager. Internal baseline records are confidential. The figures describe the team’s delivery period and cannot isolate my contribution.

## From customer need to release decision

| Decision | What I did | Evidence boundary |
| --- | --- | --- |
| [Discovery](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-discovery) · What should we evaluate? | Grouped interview needs into API authorization, encryption, audit logging and vendor risk. | Academic work, candidate-reported |
| Strategy · Where should we invest first? | Compared commercial options against requirements and proposed a phased plan. | Funding and adoption remain unproven |
| [Architecture](https://github.com/poojakira/mcp-agent-security-gateway/pull/212) · Who can stop the call? | Separated the proxy’s forwarding decision from the HTTP caller’s responsibility to enforce policy. | A permitted call still needs execution evidence |
| [Delivery](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-delivery) · What ships first? | I recommend release order based on capacity, dependencies and risk. Clients retain approval. | Industry experience, candidate-reported |
| [Validation](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-partner) · Can a partner retry safely? | Replayed an identical batch and checked the receiving system’s record count with the partner. | Exact replay only |

These are separate cases. The academic plan did not fund the independent projects.

## Selected decisions

| Case study | What I did | Evidence |
| --- | --- | --- |
| [Partner co-development: Cerberus](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-partner) | Resolved a fingerprint mismatch by aligning salt encoding, then replayed the same batch to check for duplicate events | Partner-verified. Detector effectiveness and production use were not assessed |
| [Delivery: Private Company (Confidential Employer)](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-delivery) | Phased competing requests around engineering capacity and integration dependencies, with API security reviews and QA checks before release | Candidate-reported |
| [AI agent security gateway](https://github.com/poojakira/mcp-agent-security-gateway/tree/ff2072a4608cd524b51ff15da849ef38efd9a05d/labs/partner_enablement) | Built a local lab that compares policy decisions with connector receipts and tests approval reuse | Independent simulation with synthetic actors. No Microsoft affiliation or deployment |
| [Customer discovery: Honeywell Aerospace × ASU](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-discovery) | Interviewed 4 of 12 industry participants, turned their needs into requirements, compared 4 platforms, built a $120,000 proposed first-year plan | Candidate-reported. Academic proposal, not funded or built |
| [Security governance: EPS Research](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#case-governance) | Turn AI agent governance requirements into acceptance criteria and recommend implementation order | Public contributor role. Research unpublished |

## Security products

These independent projects have no verified commercial deployment. The four PARTIAL assessments below apply only to their linked revisions. Check the open pull requests for current release work.

| Product | Problem it addresses |
| --- | --- |
| [MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway) | Block denied calls routed through the stdio proxy. HTTP inspection alone cannot stop an external caller or prove execution |
| [AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard) | Flag risky IAM statements for review before deployment. Static matches cannot establish effective access |
| [HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner) | Hold artifacts with dangerous serialization or incomplete evidence before loading. Static review cannot establish behavioral safety |
| [Aegis HealthSec](https://github.com/poojakira/attack-detection-engine) | Review synthetic access patterns. The threshold comparison workbench is a [candidate](https://github.com/poojakira/attack-detection-engine/pull/58). A rule match cannot establish intent |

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

My 3+ years of full-time professional experience include one year as a Technical Program Manager. University work, the academic externship and independent projects are separate. Security Product Management is my professional focus.

## Education and research

**Master of Science in Information Technology**, Arizona State University, Aug 2024 – May 2026  
**B.Tech., Computer Science & Engineering**, M. S. Ramaiah University of Applied Sciences, 2023  
Academic focus at ASU: security.

- **IEEE INDICON 2023** · [A Personalized E-Learning System Using Reinforcement Learning Through Satellite](https://ieeexplore.ieee.org/document/10440852), pp. 800–805. Pooja Kiran, B K Swathi Prasad and Jayahar Sivasubramanian.
- **IOSR-JCE** · Author, Pooja Kiran. [Smart Charge Pro: Empowering Future Mobility With Advanced Safety And Efficiency In Electric Vehicle Charging Infrastructure](https://www.iosrjournals.org/iosr-jce/papers/Vol25-issue4/Ser-1/A2504010108.pdf#page=1), vol. 25, issue 4, series I, July–August 2023, pp. 1–8. DOI `10.9790/0661-2504010108`.
- **KSCST 46th Series** · One of three student contributors to [project 46S_BE_5506](https://www.kscst.org.in/spp/46_series/07_46S_SPP_Sanctioned_Projects.pdf#page=111). KSCST sanctioned ₹6,000 for the team project.

### Training

- AWS Academy Graduate - Cloud Architecting - Training Badge (Apr 2025)
- AWS Academy Graduate - Cloud Security Foundations - Training Badge (Nov 2025)

<details>
<summary><strong>Engineering verification evidence (November 18, 2026 reviewed candidates)</strong></summary>

### [Agent → Tool: MCP Agent Security Gateway](https://github.com/poojakira/mcp-agent-security-gateway)

Agent developers submit bounded MCP requests, change capability permissions, and inspect real fixed-child execution receipts and disposable tool-side state in a local policy workbench. Default-deny policy and execution outcomes remain distinct.

- **834 passed / 0 skipped · 81.80% local statement coverage** at source [`d2e7b6ea7c1a`](https://github.com/poojakira/mcp-agent-security-gateway/blob/d2e7b6ea7c1a1f9cb0fb71f73d0a692d8fa0410c/README.md).
- Broader MCP conformance, arbitrary-server OS containment, externally anchored audit, and deployment-specific privacy/recovery gates remain open.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/mcp-agent-security-gateway/4f83f01a3ed8aca5639143fe2179afb0f864f46e/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/mcp-agent-security-gateway/blob/4f83f01a3ed8aca5639143fe2179afb0f864f46e/release-evidence/RELEASE_ASSESSMENT.md) · [Candidate PR](https://github.com/poojakira/mcp-agent-security-gateway/pull/194)

### [Identity → Authority: AWS Agent Identity Guard](https://github.com/poojakira/aws-agent-identity-guard)

Cloud developers review bounded IAM and trust policies through the actual static scanners, navigate statement evidence, compare policy edits, and export SARIF 2.1.0. The engine has **24 static checks plus 1 additional live-context check**; the local studio requires no AWS credentials.

- **272 passed / 3 skipped · 77.15% local statement coverage** at source [`abe1c0a1e595`](https://github.com/poojakira/aws-agent-identity-guard/blob/abe1c0a1e5953b18eae762a5c41f400ff677adb2/README.md).
- The **3 skips cover the absent legacy TestRulesModule API**, not missing AWS credentials. Static findings do not determine effective AWS permissions or prove exploitability.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/aws-agent-identity-guard/a396433a4070a0ddc68aa83f9b1093e87fc3224f/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/aws-agent-identity-guard/blob/a396433a4070a0ddc68aa83f9b1093e87fc3224f/release-evidence/RELEASE_ASSESSMENT.md) · [Candidate PR](https://github.com/poojakira/aws-agent-identity-guard/pull/75)

### [Artifact → Review: HF Model Provenance Scanner](https://github.com/poojakira/hf-model-provenance-scanner)

ML supply-chain reviewers compare supported local artifacts through a sealed static worker, inspecting hashes, metadata, structure, and concern evidence without loading a model.

- **317 passed / 3 skipped · 76.08% local statement coverage · 6 separate passing subtests** at source [`ab26ad5cd6fe`](https://github.com/poojakira/hf-model-provenance-scanner/blob/ab26ad5cd6fe28ae1b0986e20da46be9ebb2f27a/README.md).
- **Independent closing review is BLOCKED.** Static inspection does not establish publisher identity, training lineage, behavioral safety, model equivalence, or absence of backdoors.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/hf-model-provenance-scanner/ed25d66b72e374f86e2975930b0ed83b9acf3c09/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/hf-model-provenance-scanner/blob/ed25d66b72e374f86e2975930b0ed83b9acf3c09/release-evidence/RELEASE_ASSESSMENT.md) · [Candidate PR](https://github.com/poojakira/hf-model-provenance-scanner/pull/103)

### [Telemetry → Investigation: Attack Detection Engine / Aegis HealthSec](https://github.com/poojakira/attack-detection-engine)

Analysts import bounded synthetic FHIR AuditEvent data into a local React/FastAPI investigation workbench, inspect canonical detector/correlation evidence persisted in PostgreSQL, change thresholds, rerun the same dataset, and export checksummed reports. This is batch investigation.

- **332 passed / 0 skipped · 82.47% local statement coverage** at source [`aa45efd2f9f7`](https://github.com/poojakira/attack-detection-engine/blob/aa45efd2f9f7e229a0ae7b7f8d77adac18d96e83/README.md).
- Historical hosted CI run 44431212087 (historical URL unavailable, see [the evidence index](RESUME_METRICS_EVIDENCE.md))<!-- https://github.com/poojakira/attack-detection-engine/actions/runs/44431212087 --> was **queued / NOT VERIFIED** at the November 19, 2026 18:12 UTC recheck. A separate [December 1 hosted regression](https://github.com/poojakira/Pooja_Kiran_Portfolio_Website/actions/runs/46730578320) reproduced the same reviewed candidate with 332 passing tests and 82.47% coverage. This does not establish production readiness. Hard parser/detector process deadlines, complete FHIR conformance, PHI/privacy/recovery/load approval, and hostile public hosting remain open.
- [Source-scoped manifest](https://raw.githubusercontent.com/poojakira/attack-detection-engine/875299dd6a7ed061df792d1150371c688383fc05/release-evidence/manifest.json) · [PARTIAL release assessment](https://github.com/poojakira/attack-detection-engine/blob/875299dd6a7ed061df792d1150371c688383fc05/release-evidence/RELEASE_ASSESSMENT.md) · [Candidate PR](https://github.com/poojakira/attack-detection-engine/pull/58)

The full browser interfaces run locally using each candidate README. Each assessment links a free guided notebook; its committed cells were executed locally, while the hosted Colab kernel remains **NOT VERIFIED**. There is no verified public hosted full security application. The notebooks and synthetic fixtures do not establish multi-user isolation, continuous monitoring, or production readiness.

The dated baseline of 1,755 passing individual tests describes separate candidate suites. It does not measure current release readiness. See the [evidence index](RESUME_METRICS_EVIDENCE.md) for scope and limitations.

</details>

## Professional links

[Portfolio](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/) · [Resume (PDF)](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_Product_Manager_Resume.pdf) · [LinkedIn](https://www.linkedin.com/in/poojakiran/) · [Contact](https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/#contact) · [ORCID](https://orcid.org/0009-0004-2010-9350)
