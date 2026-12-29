"""Read-only, pinned public-repository audit. No target source is executed."""
from __future__ import annotations

import ast
import csv
import hashlib
import json
import math
import os
import re
import subprocess
import tempfile
import tomllib
import xml.etree.ElementTree as ET
from collections import Counter
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

PINS = {
    "poojakira": "f0b6c76870e50a3329902c801c68879d65632f41",
    "Pooja_Kiran_Portfolio_Website": "0edf1c4d0ca4c148a7ab5569b767ca428b023dd0",
    "mcp-agent-security-gateway": "de61d044f4fca270f1858467ccc5268d5c6d9520",
    "aws-agent-identity-guard": "b8402bc3363d1493ae4bcc66ead2cd8151327cec",
    "hf-model-provenance-scanner": "66af02ed9e3ffad897cb643dc5b359b5d1136553",
    "attack-detection-engine": "b6abda999dbfdfc2777f817ea4b3046f0516cf7f",
    "attack-v19-core": "37d928416b94244f0bed3b66bd4ed5e015c4d499",
    "pooja_carrier-website": "5ad5de658707ff91c7208d9646afe6dc591d4669",
}
# Historical independent counts remain applicable only to unchanged pins.
EXPECTED = {
    "Pooja_Kiran_Portfolio_Website": 73, "aws-agent-identity-guard": 93,
    "attack-detection-engine": 144, "pooja_carrier-website": 34,
}
SECRET = {
    "AWS_ACCESS_KEY_PATTERN": re.compile(r"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b"),
    "GITHUB_TOKEN_PATTERN": re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{50,})\b"),
    "PRIVATE_KEY_MARKER": re.compile(r"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----"),
    "OPENAI_TOKEN_PATTERN": re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9_-]{30,}\b"),
    "SLACK_TOKEN_PATTERN": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{15,}\b"),
    "CREDENTIAL_IN_URL": re.compile(r"(?:https?|postgres(?:ql)?(?:\+\w+)?|mysql|redis)://[^/\s:@]+:[^/\s@]+@", re.I),
    "CREDENTIAL_ASSIGNMENT_REVIEW": re.compile(r"""(?i)\b(?:api[_-]?key|access[_-]?token|client[_-]?secret|jwt[_-]?secret|password|secret[_-]?key)\b\s*[:=]\s*["'][^"' \t\r\n]{12,}["']"""),
}
CLAIMS = {
    "RELEASE_CLAIM_REVIEW": re.compile(r"\b(?:production.ready|production.grade|enterprise.ready|commercially released|independent(?:ly)? (?:reviewed|verified)|100% secure|zero vulnerabilities)\b", re.I),
    "CURRENT_METRIC_REVIEW": re.compile(r"\b(?:current.main|latest|current|today)\b.{0,130}\b(?:\d+\s+(?:tests?|passed|passing)|\d+(?:\.\d+)?%\s+(?:statement |line )?coverage)\b|\b(?:\d+\s+(?:tests?|passed|passing)|\d+(?:\.\d+)?%\s+(?:statement |line )?coverage)\b.{0,130}\b(?:current.main|latest|current|today)\b", re.I),
    "PROFESSIONAL_CLAIM_REVIEW": re.compile(r"\b(?:12\+|92%|30%|120,000|120k|three squads|3 squads|leadership designation|Information Technology\s*\(Security\)|four approved resumes)\b", re.I),
    "CROSS_ORG_INTEGRATION_REVIEW": re.compile(r"\b(?:Microsoft Graph|Security Copilot|Sentinel|Honeywell|Cerberus|EPS Research)\b", re.I),
    "WEAK_GATE_REVIEW": re.compile(r"\|\|\s*true\b|continue-on-error\s*:\s*true|pytest\.skip\(|--no-audit\b", re.I),
}
MD_LINK = re.compile(r"!?\[[^\]\n]*\]\(\s*<?([^)\s>]+)>?(?:\s+[^)]*)?\)")
BINARY = {".pkl", ".pickle", ".gguf", ".safetensors", ".elf", ".png", ".jpg", ".jpeg", ".webp", ".pdf", ".b85"}
TEXT_ARTIFACTS = {".md", ".rst", ".txt", ".svg", ".html", ".tex", ".json", ".yaml", ".yml", ".toml", ".py", ".ts", ".tsx", ".js", ".mjs", ".css", ".sh", ".ps1", ".c", ".cpp", ".hpp", ".rs", ".tf", ".rego", ".xml", ".ini", ".conf", ".example", ".lock"}
OUT = Path("audit-output").resolve()
OUT.mkdir(exist_ok=True)
ledger = []
findings = []
summary = {}
def run(args, **kw):
    return subprocess.check_output(args, stderr=subprocess.DEVNULL, **kw)
def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result
def finite(v):
    n = float(v)
    if not math.isfinite(n):
        raise ValueError("nonfinite")
    return n
def reject(_):
    raise ValueError("nonfinite")
def record(repo, path, line, rule, status="REVIEW_REQUIRED"):
    findings.append({"repository": repo, "path": path, "line": line, "rule": rule, "status": status})
def lexical(repo, path, content, paths, suffix):
    count = 0
    for line_no, line in enumerate(content.splitlines(), 1):
        count += 1
        for rule, pattern in SECRET.items():
            if pattern.search(line):
                record(repo, path, line_no, rule)
        if suffix in {".md", ".tex", ".svg", ".txt", ".html"}:
            for rule, pattern in CLAIMS.items():
                if rule != "WEAK_GATE_REVIEW" and pattern.search(line):
                    record(repo, path, line_no, rule)
        if suffix in {".yml", ".yaml", ".py", ".sh", ".json", ".toml"} and CLAIMS["WEAK_GATE_REVIEW"].search(line):
            record(repo, path, line_no, "WEAK_GATE_REVIEW")
        if suffix == ".md":
            for match in MD_LINK.finditer(line):
                link = match.group(1)
                if link.startswith(("#", "mailto:", "tel:", "data:")) or "://" in link or "$" in link:
                    continue
                target = unquote(urlsplit(link).path)
                if not target or target.startswith("/"):
                    continue
                normalized = os.path.normpath(str(PurePosixPath(path).parent / target))
                if normalized not in paths and not any(p.startswith(normalized.rstrip("/") + "/") for p in paths):
                    record(repo, path, line_no, "RELATIVE_LINK_TARGET_REVIEW")
    return count
def syntax(repo, path, content, suffix):
    try:
        if suffix == ".py":
            ast.parse(content, filename=path)
        elif suffix == ".json":
            json.loads(content, object_pairs_hook=unique, parse_float=finite, parse_constant=reject)
        elif suffix == ".toml":
            tomllib.loads(content)
        elif suffix in {".svg", ".xml"}:
            ET.fromstring(content)
        else:
            return "NOT_APPLICABLE"
        return "PARSED"
    except (ValueError, SyntaxError, TypeError, RecursionError, ET.ParseError):
        record(repo, path, 0, "STATIC_SYNTAX_PARSE_ERROR")
        return "PARSE_ERROR"
with tempfile.TemporaryDirectory(prefix="pinned-public-audit-") as temporary:
    for repo, pin in PINS.items():
        base = Path(temporary) / repo
        base.mkdir()
        run(["git", "init", "-q", str(base)])
        run(["git", "-C", str(base), "fetch", "--quiet", "--no-tags", "--depth=1",
             "https://github.com/poojakira/" + repo + ".git", pin])
        actual = run(["git", "-C", str(base), "rev-parse", "FETCH_HEAD"]).decode().strip()
        if actual != pin:
            raise RuntimeError("Pin mismatch: " + repo)
        tree = run(["git", "-C", str(base), "ls-tree", "-r", "-z", pin]).split(b"\0")
        entries = []
        for item in tree:
            if not item:
                continue
            header, raw_path = item.split(b"\t", 1)
            mode, kind, blob = header.decode().split()
            entries.append((mode, kind, blob, raw_path.decode("utf-8", errors="surrogateescape")))
        paths = {entry[3] for entry in entries}
        if len(paths) != len(entries):
            raise RuntimeError("Duplicate tree path: " + repo)
        expected_blobs = sum(kind == "blob" for _, kind, _, _ in entries)
        ledger_start = len(ledger)
        counts = Counter()
        for mode, kind, blob, path in entries:
            suffix = PurePosixPath(path).suffix.lower()
            if kind != "blob":
                record(repo, path, 0, "NON_BLOB_ENTRY_REVIEW")
                ledger.append({"repository": repo, "commit": pin, "path": path, "blob": blob,
                               "sha256": "", "bytes": "", "lines": "", "coverage": "NON_BLOB", "syntax": "NOT_APPLICABLE"})
                counts["non_blob"] += 1
                continue
            raw = run(["git", "-C", str(base), "cat-file", "blob", blob])
            counts["files"] += 1
            state, parse, lines = "BINARY_HASH_ONLY", "NOT_APPLICABLE", 0
            if mode == "120000":
                record(repo, path, 0, "SYMLINK_REVIEW")
            if suffix == ".pdf":
                f = Path(temporary) / "audit-document.pdf"
                f.write_bytes(raw)
                try:
                    body = run(["pdftotext", "-layout", str(f), "-"], timeout=30).decode("utf-8")
                    lines = lexical(repo, path, body, paths, ".txt")
                    state = "PDF_TEXT_SCANNED" if body.strip() else "PDF_VISUAL_REVIEW_REQUIRED"
                    counts["pdf_text"] += 1
                    record(repo, path, 0, "PDF_VISUAL_REVIEW_REQUIRED")
                except (subprocess.SubprocessError, UnicodeError):
                    state = "PDF_EXTRACTION_FAILED"
                    record(repo, path, 0, "PDF_EXTRACTION_FAILED")
                finally:
                    f.unlink(missing_ok=True)
            elif suffix not in BINARY:
                try:
                    content = raw.decode("utf-8-sig")
                    if "\x00" in content:
                        raise ValueError("binary")
                    lines = lexical(repo, path, content, paths, suffix)
                    parse = syntax(repo, path, content, suffix)
                    state = "TEXT_SCANNED"
                    counts["text"] += 1
                except (ValueError, UnicodeError):
                    if suffix in TEXT_ARTIFACTS:
                        record(repo, path, 0, "TEXT_DECODE_FAILED")
                    state = "BINARY_HASH_ONLY"
            if state == "BINARY_HASH_ONLY":
                counts["binary_hash_only"] += 1
                record(repo, path, 0, "BINARY_CONTENT_REVIEW_REQUIRED")
            counts["lines"] += lines
            ledger.append({"repository": repo, "commit": pin, "path": path, "blob": blob,
                           "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw),
                           "lines": lines, "coverage": state, "syntax": parse})
        if counts["files"] != expected_blobs or len(ledger) - ledger_start != len(entries):
            raise RuntimeError("Inventory mismatch: " + repo)
        if repo in EXPECTED and counts["files"] != EXPECTED[repo]:
            raise RuntimeError("Historical inventory mismatch: " + repo)
        summary[repo] = {**dict(counts), "pin": pin, "tree_entries": len(entries),
                         "independent_count_available": repo in EXPECTED}
        print("AUDIT_REPO", repo, json.dumps(dict(counts), sort_keys=True))
for name, rows, fields in (
    ("file-ledger.csv", ledger, ["repository", "commit", "path", "blob", "sha256", "bytes", "lines", "coverage", "syntax"]),
    ("review-findings.csv", findings, ["repository", "path", "line", "rule", "status"]),
):
    with (OUT / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
totals = Counter(row["rule"] for row in findings)
result = {"repositories": summary, "files": len(ledger), "findings_by_rule": dict(totals),
          "limitations": ["Lexical findings are review candidates, not confirmed defects.",
                          "No target code or model artifact executed.",
                          "Binary hashes do not establish visual correctness or safety.",
                          "No semantic correctness, full link availability or independent review asserted.",
                          "Changed pins use enumerated tree counts, not independently established counts."]}
(OUT / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
print("AUDIT_SUMMARY", json.dumps(result, sort_keys=True))
for row in findings:
    if row["rule"] not in {"CROSS_ORG_INTEGRATION_REVIEW", "BINARY_CONTENT_REVIEW_REQUIRED"}:
        print("AUDIT_REVIEW", json.dumps(row, ensure_ascii=True))
