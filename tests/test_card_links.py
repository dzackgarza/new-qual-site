"""An unlabelled wikilink to a card shows the card's title; an authored label stays."""

from __future__ import annotations

from pathlib import Path

import pytest
from conftest import fixture_repo, run_qualc
from test_wiki_publication import LinkCollector

TARGET = """---
schema: qual/card@1
id: T-TARGET
kind: theorem
title: Heine--Borel theorem
classification:
  areas: [real-analysis]
  topics: [compactness]
relations: []
review: draft
---

::: theorem
A subset of $\\RR^n$ is compact if and only if it is closed and bounded.
:::
"""

SOURCE = """---
schema: qual/card@1
id: T-SOURCE
kind: theorem
title: Closed intervals are compact
classification:
  areas: [real-analysis]
  topics: [compactness]
relations: []
review: draft
---

::: theorem
By [[T-TARGET]], and again by [[T-TARGET|the covering argument]], $[0,1]$ is compact.
:::
"""


@pytest.fixture(scope="module")
def page(tmp_path_factory: pytest.TempPathFactory) -> str:
    work = fixture_repo(tmp_path_factory.mktemp("links"), {"T-TARGET.md": TARGET, "T-SOURCE.md": SOURCE})
    result = run_qualc("build", work)
    assert result.returncode == 0, result.stderr
    return (work / "build" / "quarto" / "_site" / "tag" / "T-SOURCE.html").read_text()


def test_an_unlabelled_card_link_shows_the_title(page: str) -> None:
    assert '<a href="T-TARGET.html" class="wikilink">Heine–Borel theorem</a>' in page
    assert ">T-TARGET</a>" not in page


def test_an_authored_label_is_kept(page: str) -> None:
    assert 'class="wikilink">the covering argument</a>' in " ".join(page.split())


def test_card_wiki_path_resolves_at_every_rendering_location(tmp_path: Path) -> None:
    source = SOURCE.replace("By [[T-TARGET]]", "By [[Algebra/appendix/proofs|the appendix]]")
    work = fixture_repo(tmp_path, {"T-TARGET.md": TARGET, "T-SOURCE.md": source})
    chapter = work / "wiki" / "Algebra" / "appendix"
    chapter.mkdir()
    (chapter / "index.md").write_text("---\norder: 1\n---\n\n# Appendix\n")
    (chapter / "proofs.md").write_text("---\norder: 1\n---\n\n# Proofs\n\n[[T-SOURCE]]\n")
    result = run_qualc("build", work)
    assert result.returncode == 0, result.stderr
    site = work / "build" / "quarto" / "_site"
    destination = site / "wiki" / "algebra" / "appendix" / "proofs.html"
    assert destination.is_file()
    for page in (site / "tag" / "T-SOURCE.html", destination):
        links = LinkCollector()
        links.feed(page.read_text())
        hrefs = [href for href, classes, text in links.links if text == "the appendix" and "wikilink" in classes.split()]
        assert len(hrefs) == 1
        assert (page.parent / hrefs[0]).resolve() == destination.resolve()
