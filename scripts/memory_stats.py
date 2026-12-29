#!/usr/bin/env python3
"""Auditor y lector selectivo de stark-memory/lessons.md (0 tokens de LLM).

Uso:
  python3 memory_stats.py <ruta-lessons.md> [--audit] [--tag <etiqueta>] [--json]

Códigos de salida:
  0 = OK
  1 = Error de uso o archivo inexistente
  2 = Requiere compresión (>120 líneas o >30 entradas)
  3 = Alerta crítica de auditoría (secreto detectado, ID duplicado o esquema roto)
"""
import argparse
import json
import re
import sys
from pathlib import Path

MAX_LINES = 120
MAX_ENTRIES = 30
VALID_TAGS = {"codigo", "investigacion", "docs", "datos", "decision", "seguridad"}

SECRET_PATTERNS = [
    ("openai_or_sk_key", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("github_token", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b")),
    ("gitlab_token", re.compile(r"\bglpat-[A-Za-z0-9_-]{16,}\b")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("bearer_token", re.compile(r"(?i)\bBearer\s+[A-Za-z0-9._-]{16,}\b")),
    ("private_key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("inline_password", re.compile(r"(?i)\b(?:password|passwd|api_key|apikey|secret_key|token)\s*[:=]\s*['\"]?[^\s'\"]{8,}")),
]

ENTRY_HEADER_RE = re.compile(
    r"^##\s+(L-\d+)\s*·\s*(\d{4}-\d{2}-\d{2}|<AAAA-MM-DD>)\s*·\s*\[([^\]]+)\]\s*$"
)


def parse_entries(text: str):
    lines = text.splitlines()
    entries = []
    current = None
    for idx, line in enumerate(lines, start=1):
        if line.startswith("## L-"):
            if current:
                entries.append(current)
            m = ENTRY_HEADER_RE.match(line.strip())
            if m:
                tags = [t.strip().lower() for t in re.split(r"[,|\s]+", m.group(3)) if t.strip()]
                current = {
                    "id": m.group(1),
                    "date": m.group(2),
                    "tags": tags,
                    "line": idx,
                    "header_valid": True,
                    "raw": [line],
                }
            else:
                id_m = re.match(r"^##\s+(L-\d+)", line)
                current = {
                    "id": id_m.group(1) if id_m else f"L-?@{idx}",
                    "date": "",
                    "tags": [],
                    "line": idx,
                    "header_valid": False,
                    "raw": [line],
                }
        elif current is not None:
            current["raw"].append(line)
    if current:
        entries.append(current)
    return entries


def audit_entries(text: str, entries: list):
    issues = []
    # 1. Secret scan across entire file
    for idx, line in enumerate(text.splitlines(), start=1):
        for name, pat in SECRET_PATTERNS:
            if pat.search(line):
                issues.append(f"SECRETO({name}) en línea {idx}")

    # 2. Duplicate IDs & schema validation
    seen_ids = {}
    for e in entries:
        eid = e["id"]
        if eid in seen_ids:
            issues.append(f"ID_DUPLICADO({eid}) en línea {e['line']} (primero en línea {seen_ids[eid]})")
        else:
            seen_ids[eid] = e["line"]

        if not e["header_valid"]:
            issues.append(f"CABECERA_INVALIDA({eid}) en línea {e['line']}")

        unknown_tags = [t for t in e["tags"] if t not in VALID_TAGS]
        if unknown_tags:
            issues.append(f"ETIQUETA_DESCONOCIDA({eid}): {','.join(unknown_tags)}")

        body = "\n".join(e["raw"][1:])
        for field in ("- Regla:", "- Evidencia:", "- Ahorro:"):
            if field not in body:
                issues.append(f"CAMPO_FALTANTE({eid}): falta '{field}'")

    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description="Audita y filtra stark-memory/lessons.md")
    parser.add_argument("path", help="Ruta a lessons.md")
    parser.add_argument("--audit", action="store_true", help="Ejecuta auditoría de secretos, duplicados y esquema")
    parser.add_argument("--tag", help="Filtra y muestra solo entradas con esta etiqueta")
    parser.add_argument("--json", action="store_true", help="Salida estructurada en JSON")
    args = parser.parse_args()

    path = Path(args.path)
    if not path.is_file():
        print(f"ERROR: no existe {path}", file=sys.stderr)
        return 1

    text = path.read_text(encoding="utf-8")
    line_count = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    entries = parse_entries(text)
    entry_count = len(entries)
    needs_compress = line_count > MAX_LINES or entry_count > MAX_ENTRIES
    issues = audit_entries(text, entries) if args.audit else []

    matched = []
    if args.tag:
        target = args.tag.strip().lower()
        matched = ["\n".join(e["raw"]).strip() for e in entries if target in e["tags"]]

    rc = 3 if issues else (2 if needs_compress else 0)
    status = "ALERTA_AUDITORIA" if issues else ("COMPRIMIR" if needs_compress else "OK")

    if args.json:
        payload = {
            "status": status,
            "lines": line_count,
            "max_lines": MAX_LINES,
            "entries": entry_count,
            "max_entries": MAX_ENTRIES,
            "issues": issues,
            "matched_count": len(matched) if args.tag else None,
            "matched": matched if args.tag else None,
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(f"lineas={line_count}/{MAX_LINES} entradas={entry_count}/{MAX_ENTRIES} estado={status}")
        if issues:
            for iss in issues:
                print(f"  ! {iss}")
        if args.tag:
            print(f"--- filtro tag={args.tag} ({len(matched)} coincidencias) ---")
            for block in matched:
                print(block)
                print()

    return rc


if __name__ == "__main__":
    sys.exit(main())