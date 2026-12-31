import contextlib
import io
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parent.parent
FIXTURES = ROOT / "tests" / "fixtures"
sys.path.insert(0, str(ROOT / "scripts"))

import check_briefs as cb  # noqa: E402

CATALOG = cb.Catalog((FIXTURES / "CATALOG.md").read_text(encoding="utf-8"))
TEMPLATE = cb.Template((FIXTURES / "TEMPLATE.md").read_text(encoding="utf-8"))
GOOD = (FIXTURES / "07-pass.md").read_text(encoding="utf-8")
STEP = "9. Save the sales order."


def check(text, name="07-sales-order-entry.md"):
    return cb.check_brief(name, text, CATALOG, TEMPLATE)


def with_step(sentence):
    """The passing brief with one sentence added to section 4."""
    assert STEP in GOOD
    return GOOD.replace(STEP, f"{STEP} {sentence}")


def with_row(relation, value):
    old = {"Parent": "| Parent | none |", "Children": "| Children | Order acknowledgment (#8), sales order change (#9). |"}[relation]
    assert old in GOOD
    return GOOD.replace(old, f"| {relation} | {value} |")


class Samples(unittest.TestCase):
    def test_passing_sample(self):
        self.assertEqual(check(GOOD), [])

    def test_failing_sample_reports_every_fault_at_its_line(self):
        text = (FIXTURES / "07-fail.md").read_text(encoding="utf-8")
        lines = text.splitlines()

        def at(part):
            return next(i for i, l in enumerate(lines, 1) if part in l)

        got = {(f.line, f.rule, f.term) for f in check(text)}
        self.assertEqual(got, {
            (at("| Parent |"), "standalone", "Quotation entry"),
            (at("9. Save"), "standalone", "order acknowledgment"),
            (at("## 7."), "sections", "7. Where judgment is needed"),
            (at("Legal exposure"), "dashes", "\u2014"),
            (at("mirror image"), "standalone", "AP"),
        })


class Standalone(unittest.TestCase):
    def assertFlags(self, sentence, number):
        found = [f for f in check(with_step(sentence)) if f.rule == "standalone"]
        self.assertEqual(len(found), 1, f"{sentence!r}: {found}")
        self.assertIn(f"(#{number})", found[0].message)

    def assertAllows(self, sentence):
        self.assertEqual(check(with_step(sentence)), [], sentence)

    def test_other_processes_are_flagged(self):
        for sentence, number in [
            ("Then cash application starts.", 11),
            ("Then Cash Application starts.", 11),
            ("See cash-application.", 11),
            ("This feeds production scheduling.", 35),
            ("Same as PO acknowledgment.", 20),
            ("Same as purchase order acknowledgement.", 20),
            ("Start with quote entry.", 2),
            ("Then quotation follow up.", 4),
            ("It works like AP.", 25),
            ("It copies the accounts payable stages.", 25),
            ("Like AP invoice entry.", 25),
            ("Hand it to the receiving process.", 23),
            ("Hand it to Receiving (#23).", 23),
            ("See catalog #35.", 35),
            ("See [the brief](11-cash-application.md).", 11),
        ]:
            with self.subTest(sentence):
                self.assertFlags(sentence, number)

    def test_a_child_is_flagged_outside_section_2(self):
        self.assertFlags("Send the order acknowledgment.", 8)

    def test_name_wrapped_over_two_lines_is_reported_where_it_starts(self):
        text = with_step("Then comes cash\napplication.")
        found = check(text)
        self.assertEqual([f.line for f in found], [text.splitlines().index(STEP + " Then comes cash") + 1])

    def test_records_roles_and_everyday_words_are_allowed(self):
        for sentence in [
            "Compare it with the purchase order, PO and AP invoice.",
            "Open the accounts payable invoice and the AP ledger.",
            "Attach the packing slip, receipt, AR invoice, credit memo and quote.",
            "After receiving the email, reply.",
            "Ask the receiving clerk, the AP clerk or the cash application team.",
            "File the certificate of conformance and the calibration record.",
            "The bank reconciliation report shows it.",
            "Open the bill of materials, manufacturing routing and job traveler.",
            "It is a material issue.",
            "Read the warranty claim and the return authorization.",
            "Look up item #4 and PO #12.",
            "Good order entry helps the purchasing process.",
        ]:
            with self.subTest(sentence):
                self.assertAllows(sentence)

    def test_own_name_is_allowed_anywhere(self):
        self.assertAllows("Sales order entry (#7) ends here.")

    def test_longer_own_name_is_not_read_as_a_shorter_process(self):
        text = "Purchase order acknowledgment and PO acknowledgment."
        self.assertEqual(list(cb.find_names(text, CATALOG, 20, False)), [])

    def test_section_2_rejects_a_process_not_in_the_pairs(self):
        for value in ["Quotation entry (#2)", "Receiving", "Receiving (#23)", "#23"]:
            with self.subTest(value):
                found = check(with_row("Parent", value.replace("#23", "process #23") if value == "#23" else value))
                self.assertEqual([f.rule for f in found], ["standalone"])
                self.assertIn("not a direct parent or child", found[0].message)

    def test_section_2_rejects_a_child_in_the_parent_row(self):
        found = check(with_row("Parent", "Order acknowledgment (#8)"))
        self.assertIn("wrong row", found[0].message)

    def test_section_2_allows_ambiguous_names_that_are_in_the_pairs(self):
        lines = ["## 2. Parent and child processes", "| Parent | Purchase order entry (#19) |", "| Children | none |"]
        self.assertEqual(list(cb.check_standalone("x", lines, CATALOG, 21)), [])
        lines[1:] = ["| Parent | Customer invoicing (#10) |"]
        self.assertEqual(list(cb.check_standalone("x", lines, CATALOG, 12)), [])


class Sections(unittest.TestCase):
    def messages(self, text):
        return [f.message for f in check(text) if f.rule == "sections"]

    def test_missing(self):
        self.assertIn("missing", self.messages(GOOD.replace("## 9. Risks", "Risks"))[0])

    def test_unknown_section(self):
        self.assertIn("not in templates", self.messages(GOOD + "\n## 13. Extra\nText.\n")[0])

    def test_out_of_order(self):
        text = GOOD.replace("## 9. Risks", "## X").replace("## 12. Verdict", "## 9. Risks").replace("## X", "## 12. Verdict")
        self.assertTrue(any("out of template order" in m for m in self.messages(text)))

    def test_table_with_only_a_header_is_empty(self):
        head, rest = GOOD.split("## 10. New glossary terms\n")
        tail = rest[rest.index("## 11."):]
        text = f"{head}## 10. New glossary terms\n| Term | Meaning |\n|---|---|\n\n{tail}"
        self.assertEqual(self.messages(text), ["this section is empty"])

    def test_blank_row_filler_and_leftover_prompt(self):
        self.assertIn("unfilled", self.messages(GOOD.replace("| System of record | ERP |", "| System of record | |"))[0])
        self.assertIn("placeholder", self.messages(GOOD.replace("| System of record | ERP |", "| System of record | TBD |"))[0])
        self.assertIn("not replaced", self.messages(GOOD.replace("2026-12-31", "<date>"))[0])

    def test_none_is_a_valid_answer(self):
        head, rest = GOOD.split("## 10. New glossary terms\n")
        self.assertEqual(self.messages(f"{head}## 10. New glossary terms\nNone.\n\n{rest[rest.index('## 11.'):]}"), [])

    def test_the_blank_template_fails_every_section(self):
        blank = (FIXTURES / "TEMPLATE.md").read_text(encoding="utf-8")
        terms = {f.term for f in check(blank)}
        for title, _, _ in TEMPLATE.sections:
            self.assertIn(title, terms)


class DashesAndIdentity(unittest.TestCase):
    def test_dashes(self):
        for dash in ["\u2013", "\u2014", "&mdash;", "&#8211;"]:
            with self.subTest(dash):
                self.assertEqual([f.rule for f in check(with_step(f"A {dash} B."))], ["dashes"])

    def test_hyphens_are_allowed(self):
        self.assertEqual(check(with_step("A re-keyed, dry-run order - done.")), [])

    def test_file_name_must_match_catalog_number(self):
        self.assertEqual([f.rule for f in check(GOOD, "08-sales-order-entry.md")], ["identity"])

    def test_missing_or_unknown_catalog_number(self):
        self.assertEqual([f.rule for f in check(GOOD.replace("Catalog #7", "Catalog 7"))], ["identity"])
        self.assertEqual([f.rule for f in check(GOOD.replace("Catalog #7", "Catalog #99"))], ["identity"])


class CommandLine(unittest.TestCase):
    def run_main(self, *extra, actions="false"):
        out = io.StringIO()
        args = ["--catalog", str(FIXTURES / "CATALOG.md"), "--template", str(FIXTURES / "TEMPLATE.md"), *extra]
        with mock.patch.dict(os.environ, {"GITHUB_ACTIONS": actions}), \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            return cb.main(args), out.getvalue()

    def test_exit_codes(self):
        self.assertEqual(self.run_main(str(FIXTURES / "07-pass.md"))[0], 0)
        self.assertEqual(self.run_main(str(FIXTURES / "07-fail.md"))[0], 1)
        self.assertEqual(self.run_main("no-such-file.md")[0], 2)

    def test_output_names_file_line_and_term(self):
        out = self.run_main(str(FIXTURES / "07-fail.md"), actions="true")[1]
        self.assertRegex(out, r'tests/fixtures/07-fail\.md:\d+: \[standalone\] "order acknowledgment":')
        self.assertRegex(out, r"::error file=tests/fixtures/07-fail\.md,line=\d+,")

    def test_unreadable_catalog_does_not_pass(self):
        with tempfile.TemporaryDirectory() as folder:
            bad = Path(folder) / "CATALOG.md"
            bad.write_text("# nothing here\n", encoding="utf-8")
            self.assertEqual(self.run_main("--catalog", str(bad), str(FIXTURES / "07-pass.md"))[0], 2)


class LiveCatalog(unittest.TestCase):
    """Fails when CATALOG.md is changed in a way the script no longer covers."""

    def test_every_special_case_still_names_a_catalog_row(self):
        catalog = cb.Catalog((ROOT / "CATALOG.md").read_text(encoding="utf-8"))
        bases = {cb.base_name(n) for n in catalog.names.values()}
        self.assertEqual((cb.AMBIGUOUS | set(cb.ALIASES) | cb.ALIAS_ONLY) - bases, set())

    def test_every_process_is_detected_when_marked(self):
        catalog = cb.Catalog((ROOT / "CATALOG.md").read_text(encoding="utf-8"))
        for number, name in catalog.names.items():
            with self.subTest(name):
                hits = {n for _, _, n in cb.find_names(f"See {cb.base_name(name)} (#{number}).", catalog, 0, False)}
                self.assertEqual(hits, {number})


if __name__ == "__main__":
    unittest.main()
