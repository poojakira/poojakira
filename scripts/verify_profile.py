from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = (
    "README.md",
    "PRODUCTION.md",
    "CLAIM_AUDIT.md",
    "RESUME_METRICS_EVIDENCE.md",
    "PROVENANCE_LEDGER.md",
    "SECURITY.md",
    "SECURITY_AUDIT_2026-09-30.md",
    "SECURITY_CHECKLIST.md",
    "RUNBOOK.md",
)

FORBIDDEN_ACTIVE = (
    "co-author",
    "scope: prototype security gateway",
    "integration-topology prototype",
    "aerosec",
    "project max",
    "information technology (security)",
    "m.s., information technology",
    "bharadwaj",
    "\u2014",
)

MARKDOWN_LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def validate_readme_links(readme: str) -> list[str]:
    failures: list[str] = []

    for target in MARKDOWN_LINK.findall(readme):
        target = target.strip()
        if not target or target.startswith("#"):
            continue

        parsed = urlparse(target)
        if parsed.scheme:
            if parsed.scheme != "https":
                failures.append(f"README contains non-HTTPS link: {target}")
            continue

        local_target = target.split("#", 1)[0]
        if local_target and not (ROOT / local_target).exists():
            failures.append(f"README contains missing local link target: {target}")

    return failures


def main() -> int:
    failures: list[str] = []

    for rel in REQUIRED:
        if not (ROOT / rel).is_file():
            failures.append(f"missing required profile evidence file: {rel}")

    readme_path = ROOT / "README.md"
    if readme_path.is_file():
        readme = readme_path.read_text(encoding="utf-8")
        readme_lower = readme.lower()
        for marker in FORBIDDEN_ACTIVE:
            if marker in readme_lower:
                failures.append(
                    f"README contains retired active-system marker: {marker}"
                )
        for marker in (
            "3+ years of full-time professional experience",
            "one year as a Technical Program Manager",
            ">92% on-time milestone delivery",
            "30% reduction in reported post-release defects",
            "I recommend release order",
            "1,755 passing individual tests",
            "Student Worker III – IT Grader",
            "Smart Charge Pro",
            "Author, Pooja Kiran",
            "10.9790/0661-2504010108",
            "https://www.iosrjournals.org/iosr-jce/papers/Vol25-issue4/Ser-1/A2504010108.pdf",
            "07_46S_SPP_Sanctioned_Projects.pdf#page=111",
            "₹6,000 for the team project",
            "AWS Academy Graduate - Cloud Architecting - Training Badge",
            "AWS Academy Graduate - Cloud Security Foundations - Training Badge",
            "December 1 hosted regression",
            "Pooja_Kiran_Product_Manager_Resume.pdf",
            "Security Product Management | AI Security, Identity & Access Management (IAM) | Architecture & Product Decisions",
            "Master of Science in Information Technology",
            "AI Security & Governance (Contributor)",
            "Private Company (Confidential Employer)",
            "Partner-verified",
            "Candidate-reported",
            "$120,000 proposed first-year plan",
        ):
            if marker not in readme:
                failures.append(f"Missing leadership profile context: {marker}")
        visible = re.sub(r"<details>.*?</details>", "", readme, flags=re.S)
        if "1,755" in visible:
            failures.append("Keep dated aggregate counts inside historical evidence")
        for match in re.finditer(r"\$120,000", readme):
            window = readme[max(0, match.start() - 60) : match.end() + 60].lower()
            if "propos" not in window:
                failures.append("README presents $120,000 without proposal context")
        pdf_links = [
            url for url in MARKDOWN_LINK.findall(readme) if url.endswith(".pdf")
        ]
        if pdf_links != [
            "https://poojakira.github.io/Pooja_Kiran_Portfolio_Website/Pooja_Kiran_Product_Manager_Resume.pdf"
        ]:
            failures.append("Link only the current primary portfolio resume")
        if "decide what ships first" in readme or "5+ years of combined" in readme:
            failures.append("Release authority or experience exceeds the dated scope")
        failures.extend(validate_readme_links(readme))

    if failures:
        for failure in failures:
            print(f"ERROR: {failure}")
        return 1

    print("profile production/evidence/security surfaces verified")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
