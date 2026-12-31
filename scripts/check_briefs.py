#!/usr/bin/env python3
"""Check that every process brief stands alone and is complete.

Usage: python3 scripts/check_briefs.py [brief.md ...]     (default: briefs/*.md)

Rules, from LOOP.md:
  standalone   Another catalog process is named only in section 2, and only
               when CATALOG.md lists it as this brief's direct parent or child.
  sections     Every section in templates/BRIEF.md is present, in order, filled.
  dashes       No em or en dashes.
  identity     The file name and the "Catalog #" line give the same number.

Exit codes: 0 all pass, 1 a brief breaks a rule, 2 the check could not run.
Python standard library only.
"""

import argparse
import os
import re
import sys
from collections import namedtuple
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
Finding = namedtuple("Finding", "path line rule term message")

# Names that are also a record type, a role or an everyday word ("a warranty
# claim", "after receiving the email"). Outside section 2 they count only when
# marked as a process: "receiving process", "Receiving (#23)".
AMBIGUOUS = {
    "Collections",
    "Return authorization",
    "Sales tax exemption certificates",
    "Expediting",
    "Receiving",
    "Engineering change",
    "Material issue",
    "Maintenance work orders",
    "Inventory transfer",
    "Certificate of conformance and material certificates",
    "Calibration records",
    "Warranty claims",
}

# Other ways to write a catalog name. Keyed by the name in CATALOG.md with any
# "(...)" removed. PO, AP and "quote" forms are added automatically.
ALIASES = {
    "Sales order change": ["change order entry"],
    "Deduction and credit memo processing": ["deduction processing", "credit memo processing"],
    "Supplier RFQ and quote comparison": ["supplier quote comparison"],
    "Subcontract": ["subcontract process", "outside processing process"],
    "Accounts payable invoice entry": ["accounts payable", "supplier invoice entry"],
    "Bill of materials maintenance": ["BOM maintenance"],
    "Manufacturing routing maintenance": ["routing maintenance"],
    "Material planning": ["MRP review"],
    "Job release and job traveler": ["job release"],
    "Production reporting and job close": ["production reporting", "job close"],
    "Journal entries and month-end close": ["month-end close"],
    "Time and attendance, payroll": ["time and attendance", "payroll process"],
    "Employee onboarding and training records": ["employee onboarding"],
}

# These bare names are records, so only the aliases above count for them.
ALIAS_ONLY = {"Subcontract"}

# "cash application clerk" is a role and "bank reconciliation report" a record.
ROLE_OR_RECORD = (
    r"(?:clerk|specialist|analyst|manager|supervisor|planner|engineer|inspector|"
    r"team|department|report|request|form|certificate|record|log)s?\b"
)
# "AP invoice", "accounts payable ledger": the record or ledger, not the process.
AFTER_AP = r"(?:invoice|ledger|aging|balance|account|voucher)s?\b"
MARKER = r"(?:\s+(?:process|procedure|workflow|brief)\b|\s*\(?#\s*\d+)"

SPACE = r"(?:[ \t]*\n[ \t]*|[ \t]+|-)"  # also matches across a wrapped line
DASHES = re.compile("[\u2012-\u2015]|&[mn]dash;|&#(?:821[0-3]|x201[0-5]);", re.I)
NUMBER_REF = re.compile(r"(?:\(|\bcatalog\s+|\bprocess\s+|\bbrief\s+)#\s*(\d+)", re.I)
HEADING = re.compile(r"^##\s+(.+?)\s*$")
FILLER = re.compile(r"^(?:tbd|todo|tba|to be determined|to be completed|\.\.\.)\W*$", re.I)


class SetupError(Exception):
    """CATALOG.md or the template cannot be read as expected."""


def cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_rule(line):
    return bool(re.fullmatch(r"\s*\|[\s|:-]+\|\s*", line)) and "-" in line


def base_name(name):
    return re.sub(r"\s*\(.*?\)", "", name).strip()


def to_regex(phrase):
    """Match a phrase in any case, with hyphen, plural and spelling variants."""
    words = []
    for word in re.split(r"[\s-]+", phrase):
        w = re.escape(word)
        w = re.sub(r"(?i)acknowledgment", "acknowledge?ment", w)
        w = re.sub(r"(?i)^quotation$", "(?:quotation|quote)", w)
        w = re.sub(r"(?i)^and$", "(?:and|&)", w)
        words.append(w)
    words[-1] = re.sub(r"s$", "", words[-1]) + "s?"
    text = SPACE.join(words)
    text = re.sub(r"(?i)purchase" + re.escape(SPACE) + "order", lambda m: f"(?:{m[0]}|PO)", text)
    text = re.sub(r"(?i)accounts" + re.escape(SPACE) + "payable", lambda m: f"(?:{m[0]}|AP)", text)
    return text


class Catalog:
    def __init__(self, text):
        self.names = {}
        self.parents = {}
        self.children = {}
        for line in text.splitlines():
            row = cells(line)
            if line.startswith("|") and len(row) >= 5 and row[0].isdigit():
                self.names[int(row[0])] = row[1]
        if not self.names:
            raise SetupError("no processes found in the CATALOG.md tables")
        self._read_pairs(text)
        # Longest first, so "purchase order acknowledgment" is never read as
        # "order acknowledgment".
        terms = [(p, n, amb) for n, name in self.names.items() for p, amb in self._terms(name)]
        self.terms = [
            (re.compile(rf"(?<![\w]){to_regex(p)}(?!\w)", re.I), n, amb, p)
            for p, n, amb in sorted(terms, key=lambda t: -len(t[0]))
        ]

    @staticmethod
    def _terms(name):
        base = base_name(name)
        if base not in ALIAS_ONLY:
            yield base, base in AMBIGUOUS
        for alias in ALIASES.get(base, []):
            yield alias, False

    def _read_pairs(self, text):
        section = re.search(r"^## Parent and child processes\n(.*?)(?=^## |\Z)", text, re.M | re.S)
        if not section:
            raise SetupError('CATALOG.md has no "## Parent and child processes" section')
        for line in section[1].splitlines():
            if not line.startswith("|") or is_rule(line) or cells(line)[0] == "Parent":
                continue
            row = cells(line)
            parent = re.findall(r"\((\d+)\)", row[0])
            kids = re.findall(r"\((\d+)\)", row[1]) if len(row) > 1 else []
            if len(parent) != 1 or not kids:
                raise SetupError(f"cannot read this CATALOG.md parent and child row: {line}")
            for kid in map(int, kids):
                self.children.setdefault(int(parent[0]), set()).add(kid)
                self.parents.setdefault(kid, set()).add(int(parent[0]))
        if not self.children:
            raise SetupError("no parent and child pairs found in CATALOG.md")

    def label(self, number):
        return f"{self.names[number]} (#{number})" if number in self.names else f"#{number}"


class Template:
    def __init__(self, text):
        self.sections = split_sections(text.splitlines())[1]
        if not self.sections:
            raise SetupError("no sections found in templates/BRIEF.md")
        self.placeholders = sorted(set(re.findall(r"<[a-z][^<>\n]*>", text)))


def split_sections(lines):
    """Return (preamble length, [(title, heading index, body lines)])."""
    heads = [(i, HEADING.match(l)[1]) for i, l in enumerate(lines) if HEADING.match(l)]
    ends = [i for i, _ in heads[1:]] + [len(lines)]
    found = [(t, i, lines[i + 1 : end]) for (i, t), end in zip(heads, ends)]
    return (heads[0][0] if heads else len(lines)), found


def content_lines(body):
    """(offset, text) of real content: no blanks, rules or table header rows."""
    out = []
    for i, line in enumerate(body):
        if not line.strip() or is_rule(line):
            continue
        if line.lstrip().startswith("|") and i + 1 < len(body) and is_rule(body[i + 1]):
            continue
        out.append((i, line.strip()))
    return out


def check_sections(path, lines, template):
    found = split_sections(lines)[1]
    by_title = {}
    for title, index, body in found:
        if title in by_title:
            yield Finding(path, index + 1, "sections", title, "this section appears twice")
        by_title.setdefault(title, (index, body))
    last = -1
    for title, _, blank in template.sections:
        if title not in by_title:
            yield Finding(path, 1, "sections", title, "this template section is missing")
            continue
        index, body = by_title[title]
        if index < last:
            yield Finding(path, index + 1, "sections", title, "this section is out of template order")
        last = max(last, index)
        content = content_lines(body)
        if not content:
            yield Finding(path, index + 1, "sections", title, "this section is empty")
        prompts = {text for _, text in content_lines(blank)}
        for offset, text in content:
            values = cells(text) if text.startswith("|") else [re.sub(r"^(?:[-*]|\d+\.)\s*", "", text)]
            if text in prompts:
                message = "this line is still the unfilled template text"
            elif any(FILLER.match(v) for v in values):
                message = "this line is a placeholder, not content"
            elif len(values) > 1 and not any(values[1:]):
                message = "this table row is not filled in"
            else:
                continue
            yield Finding(path, index + offset + 2, "sections", title, f'{message}: "{text}"')
    known = {t for t, _, _ in template.sections}
    for title, index, _ in found:
        if title not in known:
            yield Finding(path, index + 1, "sections", title, "this section is not in templates/BRIEF.md")
    for i, line in enumerate(lines):
        for token in template.placeholders:
            if token in line:
                yield Finding(path, i + 1, "sections", token, "this template placeholder was not replaced")


def check_dashes(path, lines):
    for i, line in enumerate(lines):
        for m in DASHES.finditer(line):
            near = line[max(0, m.start() - 20) : m.end() + 20].strip()
            yield Finding(path, i + 1, "dashes", m[0], f'em or en dash in "{near}"')


def find_names(text, catalog, own, in_section_2):
    """Yield (offset, matched text, process number) for every process named."""
    taken = []
    for regex, number, ambiguous, phrase in catalog.terms:
        for m in regex.finditer(text):
            start, end = m.span()
            if any(start < e and s < end for s, e in taken):
                continue
            after = text[end:]
            marked = re.match(MARKER, after, re.I)
            if phrase == "accounts payable" and re.match(rf"\s+{AFTER_AP}", after, re.I):
                continue
            if not marked and re.match(rf"\s+{ROLE_OR_RECORD}", after, re.I):
                continue
            if ambiguous and not marked:
                # In section 2 a whole table cell or list item names a process.
                before = text[:start]
                whole_item = re.search(r"(?:[|,;:]|\band|\bor|^)\s*$", before) and re.match(
                    r"\s*(?:[|,;.(]|and\b|or\b|$)", after
                )
                if not (in_section_2 and whole_item):
                    continue
            taken.append((start, end))
            if number != own:
                yield start, " ".join(m[0].split()), number
    for m in NUMBER_REF.finditer(text):
        number = int(m[1])
        if number != own and number in catalog.names:
            yield m.start(1) - 1, f"#{number}", number


def check_standalone(path, lines, catalog, own):
    preamble, found = split_sections(lines)
    blocks = [(0, lines[:preamble], False)]
    # Headings are included so a process named in one is caught too.
    blocks += [(i, [lines[i], *body], t.startswith("2.")) for t, i, body in found]
    parents, children = catalog.parents.get(own, set()), catalog.children.get(own, set())
    seen = set()
    for first, body, section_2 in blocks:
        text = "\n".join(body)
        for offset, term, number in sorted(find_names(text, catalog, own, section_2)):
            local = text.count("\n", 0, offset)
            row = cells(body[local])[0].lower() if body[local].startswith("|") else ""
            allowed = parents | children
            if row.startswith("parent"):
                allowed = parents
            elif row.startswith("child"):
                allowed = children
            line = first + local + 1
            if (section_2 and number in allowed) or (line, number) in seen:
                continue
            seen.add((line, number))
            who = catalog.label(number)
            if not section_2:
                message = f"names {who} outside section 2"
            elif number in parents | children:
                actual = "parent" if number in parents else "child"
                message = f"names {who} in the wrong row; CATALOG.md lists it as a {actual}"
            else:
                message = f"{who} is not a direct parent or child of {catalog.label(own)} in CATALOG.md"
            yield Finding(path, line, "standalone", term, message)


def check_brief(path, text, catalog, template):
    lines = text.splitlines()
    findings = [*check_dashes(path, lines), *check_sections(path, lines, template)]
    in_name = re.match(r"(\d+)-", Path(path).name)
    in_text = [(i, int(m[1])) for i, l in enumerate(lines) if (m := re.match(r"Catalog #(\d+)\b", l))]
    if not in_text:
        findings.append(Finding(path, 1, "identity", "Catalog #", 'no "Catalog #<n>" line; cannot tell which process this is'))
    elif in_text[0][1] not in catalog.names:
        line, number = in_text[0]
        findings.append(Finding(path, line + 1, "identity", f"#{number}", "this number is not in CATALOG.md"))
    else:
        line, number = in_text[0]
        if not in_name or int(in_name[1]) != number:
            findings.append(Finding(path, line + 1, "identity", f"#{number}", "the file name does not start with this catalog number"))
        findings += check_standalone(path, lines, catalog, number)
    return sorted(findings, key=lambda f: (f.line, f.rule, f.term))


def annotation(f):
    def esc(s):
        return str(s).replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")

    file = esc(f.path).replace(":", "%3A").replace(",", "%2C")
    return f"::error file={file},line={f.line},title=Brief check ({f.rule})::" + esc(f'"{f.term}": {f.message}')


def main(argv=None):
    parser = argparse.ArgumentParser(description="Check process briefs against the rules in LOOP.md.")
    parser.add_argument("briefs", nargs="*", help="brief files (default: every file in briefs/)")
    parser.add_argument("--catalog", default=ROOT / "CATALOG.md")
    parser.add_argument("--template", default=ROOT / "templates" / "BRIEF.md")
    args = parser.parse_args(argv)
    try:
        catalog = Catalog(Path(args.catalog).read_text(encoding="utf-8"))
        template = Template(Path(args.template).read_text(encoding="utf-8"))
        paths = [Path(p) for p in args.briefs] or sorted((ROOT / "briefs").glob("*.md"))
        if not paths:
            raise SetupError("no briefs found")
        texts = [(p, p.read_text(encoding="utf-8")) for p in paths]
    except (OSError, UnicodeDecodeError, SetupError) as error:
        print(f"check could not run: {error}", file=sys.stderr)
        return 2
    failed = 0
    for path, text in texts:
        full = path.resolve()
        name = str(full.relative_to(ROOT)) if full.is_relative_to(ROOT) else str(path)
        findings = check_brief(name, text, catalog, template)
        failed += bool(findings)
        print(f"{'FAIL' if findings else 'PASS'} {name}")
        for f in findings:
            print(f'  {f.path}:{f.line}: [{f.rule}] "{f.term}": {f.message}')
            if os.environ.get("GITHUB_ACTIONS") == "true":
                print(annotation(f))
    print(f"{len(texts)} checked, {failed} failed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
