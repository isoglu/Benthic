"""Urteile für echte DOIs, die zu einem anderen Werk gehören (offline, alle Dienste gemockt).

Aufruf: .venv/bin/python -m unittest tests.test_doi_reuse
"""

import contextlib
import os
import tempfile
import unittest
from unittest import mock

from benthic import oa, quota, refs, verify

LECUN_DOI = "10.1038/nature14539"
NUMPY_DOI = "10.1038/s41586-020-2649-2"
ATTENTION_DOI = "10.48550/arXiv.1706.03762"


def work(title, doi, authors, year, source="OpenAlex"):
    return {"doi": doi, "title": title, "authors": authors, "year": year, "venue": None, "type": "article",
            "retracted": False, "cited_by": None, "is_oa": None, "source": source}


DEEP_LEARNING = work("Deep learning", LECUN_DOI, ["LeCun", "Bengio", "Hinton"], "2015")
NUMPY = work("Array programming with NumPy", NUMPY_DOI, ["Harris", "Millman", "van der Walt"], "2020")
ATTENTION = work("Attention Is All You Need", ATTENTION_DOI,
                 ["Vaswani", "Shazeer", "Parmar", "Uszkoreit", "Jones", "Gomez", "Kaiser", "Polosukhin"], "2017")
# Das reale Buch, auf das 1.1.2 eine erfundene Angabe „korrigiert“ hat; ohne Autor:innen, damit nur der Titel entscheidet.
CORAL_BOOK = work("Coral Reef Resilience", "10.3390/books978-3-0365-0455-1", [], "2021")

CORAL_LINE = ("Miller, J., & Chen, L. (2021). Coral reef resilience under microplastic stress: A global meta-analysis. "
              f"Nature, 590, 112-118. https://doi.org/{NUMPY_DOI}")


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        for p in (mock.patch.dict(os.environ, {"BENTHIC_DATA_DIR": tmp.name}),
                  mock.patch("benthic.i18n.current", return_value="de"),
                  mock.patch.object(quota, "problems", return_value=[]),
                  # Kein Netz: ein Aufruf, der an den Mocks vorbeigeht, lässt den Test scheitern.
                  mock.patch.object(oa, "_api_get", side_effect=AssertionError("Netzwerk im Test"))):
            p.start()
            self.addCleanup(p.stop)

    def check(self, ref, works, hits=()):
        """verify_ref mit der echten Suche: ``works`` je DOI für lookup, ``hits`` liefert die Titelsuche."""
        hits = list(hits)
        # Alle Suchdienste stumm außer OpenAlex, das die Treffer liefert; neue Dienste kommen so von selbst dazu.
        empty = [mock.patch.object(verify, name, return_value=[]) for name in dir(verify)
                 if name.startswith("_search_") and name != "_search_openalex" and callable(getattr(verify, name))]
        with contextlib.ExitStack() as stack:
            for p in empty + [mock.patch.object(verify, "lookup", side_effect=lambda doi, email="": works.get(doi)),
                              mock.patch.object(verify, "doi_exists", return_value=True),
                              mock.patch.object(verify, "_search_openalex", side_effect=lambda *a, **k: list(hits))]:
                stack.enter_context(p)
            return verify.verify_ref(dict(ref))


class ReusedDoi(Base):
    TEXT = ("1. LeCun, Y., Bengio, Y., & Hinton, G. (2015). Deep learning. Nature, 521(7553), 436-444. "
            f"https://doi.org/{LECUN_DOI}\n"
            "2. Vaswani, A., Shazeer, N., Parmar, N., et al. (2017). Attention is all you need. Advances in Neural "
            f"Information Processing Systems, 30. https://doi.org/{LECUN_DOI}")

    def test_both_references_are_checked(self):
        lecun, vaswani = refs.parse(self.TEXT)
        works = {LECUN_DOI: DEEP_LEARNING}
        res = self.check(lecun, works, hits=[DEEP_LEARNING])
        self.assertEqual(res["verdict"], "verified")
        res = self.check(vaswani, works, hits=[ATTENTION, DEEP_LEARNING])
        self.assertEqual(res["verdict"], "corrected")
        self.assertEqual(res["doi"], ATTENTION_DOI)
        self.assertEqual(res["claimed_doi"], LECUN_DOI)
        self.assertIn("„Deep learning“", res["note"])


class InventedPaperWithRealDoi(Base):
    def test_not_corrected_to_a_book_that_shares_the_first_words(self):
        """Regression 1.1.2: „Coral Reef Resilience“ steckt im erfundenen Titel, ist aber ein anderes Werk."""
        ref = refs.parse(CORAL_LINE)[0]
        res = self.check(ref, {NUMPY_DOI: NUMPY}, hits=[CORAL_BOOK])
        self.assertEqual(res["verdict"], "mismatch")
        self.assertEqual(res["doi"], NUMPY_DOI)
        self.assertEqual(res["found"]["title"], "Array programming with NumPy")

    def test_same_title_by_other_authors_or_year_is_no_correction(self):
        """Gleicher Titel reicht für „DOI korrigiert“ nicht, wenn Jahr oder Autor:innen widersprechen."""
        ref = refs.parse(CORAL_LINE)[0]
        title = "Coral reef resilience under microplastic stress: a global meta-analysis"
        for hit in (work(title, "10.1234/other-authors", ["Nakamura", "Okafor"], "2021"),
                    work(title, "10.1234/other-year", ["Miller", "Chen"], "2008")):
            with self.subTest(doi=hit["doi"]), mock.patch.object(verify, "crossref_work", return_value=None):
                res = self.check(ref, {NUMPY_DOI: NUMPY}, hits=[hit])
                self.assertEqual(res["verdict"], "mismatch")
                self.assertEqual(res["doi"], NUMPY_DOI)

    def test_matching_authors_and_year_still_correct_the_doi(self):
        ref = refs.parse(CORAL_LINE)[0]
        hit = work("Coral reef resilience under microplastic stress: a global meta-analysis", "10.1234/coral",
                   ["Miller", "Chen"], "2021")
        res = self.check(ref, {NUMPY_DOI: NUMPY}, hits=[hit])
        self.assertEqual(res["verdict"], "corrected")
        self.assertEqual(res["doi"], "10.1234/coral")

    def test_invented_title_is_a_mismatch(self):
        ref = refs.parse("Smith, J. (2020). A completely invented paper about LLM citations. Nature. "
                         f"https://doi.org/{NUMPY_DOI}")[0]
        res = self.check(ref, {NUMPY_DOI: NUMPY}, hits=[CORAL_BOOK])
        self.assertEqual(res["verdict"], "mismatch")
        self.assertEqual(res["note"], "Die DOI existiert, gehört aber zu „Array programming with NumPy“.")


class PrintYear(Base):
    """OpenAlex führt das Jahr der Online-Fassung, die Angabe das des Hefts; Crossref kennt beide."""
    LINE = "Miller, J., & Chen, L. ({}). Coral reef resilience under microplastic stress. Ecology, 21(1), 1-9."
    DOI = "10.1234/coral"
    CROSSREF = {"DOI": DOI, "issued": {"date-parts": [[2024, 4, 1]]}, "published-online": {"date-parts": [[2024, 4, 1]]},
                "journal-issue": {"issue": "1", "published-print": {"date-parts": [[2026, 1]]}}}

    def result(self, year, doi=True):
        online = work("Coral reef resilience under microplastic stress", self.DOI, ["Miller", "Chen"], "2024")
        ref = refs.parse(self.LINE.format(year) + (f" https://doi.org/{self.DOI}" if doi else ""))[0]
        with mock.patch.object(verify, "crossref_work", return_value=self.CROSSREF):
            return self.check(ref, {self.DOI: online}, hits=[online])

    def test_print_and_online_year_are_both_right(self):
        for year in ("2024", "2026"):
            for doi in (True, False):
                with self.subTest(year=year, doi=doi):
                    res = self.result(year, doi)
                    self.assertEqual((res["verdict"], res["flags"]), ("verified", []))
                    self.assertEqual(res["field_diffs"]["year"], {"claimed": year, "found": year, "status": "ok"})

    def test_a_wrong_year_is_still_reported(self):
        self.assertEqual(self.result("2025")["field_diffs"]["year"], {"claimed": "2025", "found": "2024", "status": "warn"})
        self.assertEqual(self.result("2019")["flags"], ["year"])


class TitleSimilarity(unittest.TestCase):
    def test_dropped_subtitle_counts_as_the_same_title(self):
        for a, b in (("Array programming with NumPy", "Array programming with NumPy: a new way to compute"),
                     ("Deep residual learning for image recognition: extended", "Deep residual learning for image recognition")):
            with self.subTest(a=a):
                self.assertGreaterEqual(verify.title_similarity(a, b, line=False), verify.TITLE_FOUND)

    def test_short_title_at_the_start_of_a_longer_one_is_another_work(self):
        claimed = "Coral reef resilience under microplastic stress: A global meta-analysis"
        self.assertLess(verify.title_similarity(claimed, "Coral Reef Resilience", line=False), verify.TITLE_MAYBE)
        self.assertLess(verify.title_similarity("Coral reef resilience", claimed, line=False), verify.TITLE_FOUND)

    def test_title_inside_a_citation_line(self):
        line = "Harris C R Millman K J 2020 Array programming with NumPy Nature 585 357 362"
        self.assertGreaterEqual(verify.title_similarity(line, "Array programming with NumPy", line=True), 0.95)
        _score, _flags, sim = verify.compare({"query": line}, NUMPY)
        self.assertGreaterEqual(sim, 0.95)


if __name__ == "__main__":
    unittest.main()
