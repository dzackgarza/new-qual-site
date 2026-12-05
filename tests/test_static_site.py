"""What the emitted HTML says: which links resolve, which assets are owned,
and the order and shape a listing page presents its contents in."""

from __future__ import annotations

import html
import json
import re
from functools import partial
from html.parser import HTMLParser
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from threading import Thread
from urllib.parse import parse_qs, urlsplit

import pytest
import yaml
from playwright.sync_api import expect, sync_playwright
from conftest import ROOT, fixture_repo, run_qualc
from qualc.emit import mathjax_header
from qualc.static_site import Listing, StandardPage, build_asset_catalog, write_page
from test_invariants import read_html

LISTING_KEY = re.compile(r'data-pagefind-sort="listing:([^"]*)"')


def listing_key(page: Path) -> str:
    """The order key a page carries, which is the order its listing shows."""
    match = LISTING_KEY.search(page.read_text())
    assert match is not None, f"no listing sort key on {page}"
    return html.unescape(match.group(1))


def _mathjax_macros(header: str) -> dict[str, str]:
    match = re.search(r"macros: (\{.*?\}), inlineMath", header)
    assert match is not None, "the header must embed the macros JSON"
    parsed: dict[str, str] = json.loads(match.group(1))
    return parsed


def test_mathjax_macro_names_omit_the_tex_escape() -> None:
    header = mathjax_header({r"\DD": r"\mathbb{D}", r"\inner": r"\langle #1,#2\rangle"})

    macros = _mathjax_macros(header)
    assert macros["DD"] == r"\mathbb{D}"
    assert r"\DD" not in macros
    assert macros["inner"] == [r"\langle #1,#2\rangle", 2]


class LinkCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.hrefs: list[str] = []
        self.srcs: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        for key, value in attrs:
            if value is None:
                continue
            if key == "href":
                self.hrefs.append(value)
            elif key == "src":
                self.srcs.append(value)


def test_nested_page_rewrites_card_and_asset_links(tmp_path: Path) -> None:
    assets_root = tmp_path / "assets"
    image = assets_root / "figures" / "diagram.png"
    image.parent.mkdir(parents=True)
    image.write_bytes(b"image")
    site_root = tmp_path / "_site"

    write_page(
        site_root,
        Path("tag/P-ONE.html"),
        {"title": "One"},
        (
            '<p><a href="P-TWO">Two</a>'
            '<a href="problems.html?area=algebra&topic=Groups">Practice</a>'
            '<a href="assets/figures/diagram.png">Asset</a>'
            '<img src="../../assets/figures/diagram.png"></p>'
        ),
        "",
        {"P-TWO": Path("tag/P-TWO.html"), "problems.html": Path("problems.html")},
        build_asset_catalog(assets_root),
        StandardPage(Listing()),
    )

    links = LinkCollector()
    links.feed((site_root / "tag" / "P-ONE.html").read_text())
    assert {
        "P-TWO.html",
        "../problems.html?area=algebra&topic=Groups",
        "../assets/figures/diagram.png",
    } <= set(links.hrefs)
    assert "../assets/figures/diagram.png" in links.srcs
    assert (site_root / "assets" / "figures" / "diagram.png").samefile(image)


def test_every_page_carries_generation_and_repository_footer(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    revision = "0123456789abcdef0123456789abcdef01234567"
    monkeypatch.setenv("GITHUB_SHA", revision)
    assets_root = tmp_path / "assets"
    assets_root.mkdir()
    site_root = tmp_path / "_site"

    write_page(
        site_root,
        Path("tag/P-FOOTER.html"),
        {"title": "Footer fixture"},
        "<p>Mathematics.</p>",
        "",
        {},
        build_asset_catalog(assets_root),
        StandardPage(Listing()),
    )

    built = read_html(site_root / "tag" / "P-FOOTER.html")
    footer = built.root.find_all("footer", **{"class": "site-footer"})
    assert len(footer) == 1
    times = footer[0].find_all("time")
    assert len(times) == 1
    assert times[0].text.startswith("Generated ")
    assert times[0].attrs["datetime"].endswith("Z")
    revision_links = [
        a for a in footer[0].find_all("a") if a.text == "Revision 012345678"
    ]
    assert len(revision_links) == 1
    assert (
        revision_links[0].attrs["href"]
        == f"https://github.com/dzackgarza/new-qual-site/commit/{revision}"
    )
    source = footer[0].find_all("a", **{"class": "footer-repository"})
    assert len(source) == 1
    assert source[0].attrs["href"] == "https://github.com/dzackgarza/new-qual-site"
    assert source[0].attrs["aria-label"] == "Source repository on GitHub"
    assert source[0].find_all("svg") != []


def test_random_problem_topic_selector_is_in_the_shared_header(
    built_fixture: Path,
) -> None:
    work = built_fixture

    site = work / "build" / "quarto" / "_site"
    routes = (
        Path("index.html"),
        Path("tag/PRB-INDEXP.html"),
        Path("wiki/algebra/index.html"),
        Path("404.html"),
    )
    for route in routes:
        page = read_html(site / route)
        header = page.root.find_all("header", **{"class": "site-header"})
        assert len(header) == 1, route
        forms = header[0].find_all("form", id="random-problem")
        assert len(forms) == 1, route
        selects = forms[0].find_all("select", id="random-problem-subject")
        assert len(selects) == 1, route
        options = selects[0].find_all("option")
        assert [(option.attrs["value"], option.text) for option in options] == [
            ("", "Choose subject"),
            ("algebra", "Algebra"),
            ("complex-analysis", "Complex Analysis"),
            ("real-analysis", "Real Analysis"),
            ("topology", "Topology"),
        ]

        form = forms[0]
        assert form.attrs["method"] == "get"
        assert (
            site / route.parent / form.attrs["action"]
        ).resolve() == site / "problems.html"
        assert selects[0].attrs["name"] == "area"
        assert form.find_all("input", name="sample")[0].attrs["value"] == "1"


LIST_PROBLEM = r"""---
schema: qual/card@1
id: P-LIST
kind: problem
title: Units and maximal ideals in a power-series ring
classification:
  areas: [algebra]
  topics: [Rings]
relations: []
review: draft
---

::: problem
Let $R$ be a ring.

- Show that
  $$
  \sum_{i=0}^\infty a_i x^i \in R[[x]]^\times \iff a_0 \in R^\times.
  $$
- If $R$ is a field:
  - show that the zero-constant-term series form a maximal ideal;
  - show that it is the unique maximal ideal.
:::
"""


def test_problem_lists_survive_display_math_and_keep_nested_items(
    static_site: Path,
) -> None:
    """Display math inside one item must not flatten the authored list to prose."""
    page = read_html(static_site / "build" / "quarto" / "_site" / "tag" / "P-LIST.html")
    statement = page.root.find_all("div", **{"class": "card-statement"})[0]
    assert len(statement.find_all("ul")) == 2
    assert any(item.find_all("ul") for item in statement.find_all("li"))
    assert any(
        item.find_all("span", **{"class": "math display"})
        for item in statement.find_all("li")
    )


def test_missing_asset_fails_the_build(tmp_path: Path) -> None:
    assets_root = tmp_path / "assets"
    assets_root.mkdir()

    with pytest.raises(ValueError, match="referenced asset does not exist"):
        write_page(
            tmp_path / "_site",
            Path("tag/P-ONE.html"),
            {"title": "One"},
            '<img src="../../assets/figures/missing.png">',
            "",
            {},
            build_asset_catalog(assets_root),
            StandardPage(Listing()),
        )


PACKET_PROBLEM = """---
schema: qual/card@1
id: P-PACKET-1
kind: problem
title: Classify the groups of order $pq$
classification:
  areas:
  - algebra
  topics:
  - Groups
relations: []
review: draft
---

::: problem
Let $p < q$ be primes. Classify the groups of order $pq$ up to isomorphism.
:::
"""

COMPILATION_LISTING_A_SIBLING = """---
schema: qual/card@1
id: SRC-PACKET
kind: collection
title: Algebra qual packet
classification:
  areas:
  - algebra
  topics:
  - Groups
relations: []
review: draft
source:
  source_kind: compilation
  date:
    kind: year
    year: 2019
  sections:
  - name: Reprinted exam
    problems:
    - SRC-UGA-FIX
  - name: Additional problems
    problems:
    - P-PACKET-1
---

::: remark
A compilation reprints whole exams. Those entries are collections, not problems.
:::
"""


def test_every_internal_card_or_asset_link_resolves_in_the_built_site(
    static_site: Path,
) -> None:
    """Published card and asset links must name files in the built site.

    `SRC-PACKET` lists a sibling collection among its contents, which is the
    shape the real compilations use. A link written for it as a problem points
    at `tag/SRC-UGA-FIX.html`, and nothing writes that file.
    """
    work = static_site

    site = work / "build" / "quarto" / "_site"
    assert (site / "source" / "SRC-PACKET.html").exists()

    dead = []
    for page in sorted(site.rglob("*.html")):
        links = LinkCollector()
        links.feed(page.read_text())
        for href in [*links.hrefs, *links.srcs]:
            target = html.unescape(href).split("#")[0].split("?", 1)[0]
            if not target or target.startswith(
                ("http:", "https:", "mailto:", "data:", "//")
            ):
                continue
            if not (
                re.search(r"(?:^|/)(?:tag|exam|source)/[A-Z]", target)
                or "/assets/" in f"/{target}"
                or target.startswith("assets/")
            ):
                continue
            if not (page.parent / target).resolve().exists():
                dead.append(f"{page.relative_to(site)} -> {href}")
    assert dead == []


def test_the_not_found_page_resolves_its_links_from_the_site_root(
    built_fixture: Path,
) -> None:
    """404.html is served for a request at any depth, so `../` cannot be used.

    It installs a `<base>` naming the site root instead. The stylesheet and the
    script cannot be written as tags at all: Chrome's preload scanner fetches
    them against the address the reader asked for before any script runs, and
    the page arrives unstyled. The same script that sets the base creates them.
    """
    work = built_fixture

    page = (work / "build" / "quarto" / "_site" / "404.html").read_text()
    head = page.split("</head>", 1)[0]
    assert "Page not found" in page
    assert "The requested page could not be found." in page
    assert "Return to the home page" in page
    assert "This address names no page" not in page
    assert "reads the whole corpus" not in page
    assert 'href="styles.css"' not in head
    assert 'src="app.js"' not in head
    assert head.index('createElement("base")') < head.index('root + "styles.css"')
    assert 'root + "app.js"' in head

    links = LinkCollector()
    links.feed(page)
    nav = [href for href in links.hrefs if not href.startswith("data:")]
    assert "problems.html" in nav
    assert [href for href in nav if href.startswith(("../", "/"))] == []


def _uga_sitting(card_id: str, year: int, term: str) -> str:
    return f"""---
schema: qual/card@1
id: {card_id}
kind: collection
title: UGA Algebra qualifying exam, {term.title()} {year}
classification:
  areas:
  - algebra
  topics:
  - Groups
relations: []
review: draft
source:
  source_kind: university-exam
  institution: uga
  area: algebra
  date:
    kind: academic-term
    year: {year}
    term: {term}
---

::: remark
One sitting.
:::
"""


def test_exams_lists_the_sittings_of_a_year_in_the_order_they_were_sat(
    static_site: Path,
) -> None:
    """Spring 2019 was sat before Fall 2019, so it is listed first.

    Ordering by card id put Fall ahead of Spring in every year on the real
    site, because `FALL` precedes `SPRING`. The listing asks the index for the
    rows it shows, so the order it shows them in is the key each page carries.
    """
    work = static_site

    site = work / "build" / "quarto" / "_site"
    sittings = ["SRC-UGA-FIX", "SRC-UGA-FALL-2019", "SRC-UGA-SPRING-2020"]
    keyed = sorted(
        sittings, key=lambda name: listing_key(site / "exam" / f"{name}.html")
    )
    assert keyed == sittings


FORMULA_TITLED_PROBLEM = """---
schema: qual/card@1
id: P-PACKET-2
kind: problem
title: $\\mathbb{Z}[x]$ is not a principal ideal domain
classification:
  areas:
  - algebra
  topics:
  - Groups
relations: []
review: draft
---

::: problem
Exhibit an ideal of $\\mathbb{Z}[x]$ that no single element generates.
:::
"""


def test_the_problem_browser_groups_by_area_and_leads_with_prose_titles(
    static_site: Path,
) -> None:
    """Some titles begin with mathematics, and `$` sorts under every
    letter, so ordering by the raw title opened the page on a wall of formulas
    with nothing above them naming a subject.
    """
    work = static_site

    site = work / "build" / "quarto" / "_site"
    prose = listing_key(site / "tag" / "P-PACKET-1.html")
    formula = listing_key(site / "tag" / "P-PACKET-2.html")
    assert prose.startswith("algebra\t"), prose
    assert prose < formula, (prose, formula)

    page = (site / "problems.html").read_text()
    assert 'id="problem-table"' in page
    assert "listing-row" not in page
    table_data = json.loads((site / "problems.json").read_text())
    keyed = {row["id"]: row["order"] for row in table_data["rows"]}
    assert keyed["P-PACKET-1"] == prose
    assert keyed["P-PACKET-2"] == formula


def test_the_source_index_lists_every_collection_under_its_kind(
    built_fixture: Path,
) -> None:
    """The listing held only the 338 sittings.

    Munkres, 586 problems and the largest collection on the site, was one of the
    43 that appeared on no index at all: a reader reached it from a problem card
    or not at all. The index now answers the listing, so what puts a collection
    on it is the filter its own page carries.
    """
    work = built_fixture

    site = work / "build" / "quarto" / "_site"
    filed = {
        "exam/SRC-UGA-FIX.html": "university-exam",
        "source/SRC-NEILNOTES.html": "compilation",
        "source/SRC-HW.html": "homework",
        "source/SRC-DUMMIT.html": "textbook",
    }
    for route, kind in filed.items():
        page = (site / route).read_text()
        assert f'data-pagefind-filter="source_kind:{kind}"' in page, route
        assert "data-pagefind-body" in page, route

    source_rows = json.loads((site / "sources.json").read_text())["rows"]
    assert {row["sourceKind"] for row in source_rows} == {
        "University exams",
        "Compiled scans",
        "Homework sets",
        "Textbooks",
    }


def test_problem_browser_uses_datatables_searchpanes(built_fixture: Path) -> None:
    work = built_fixture

    page = read_html(work / "build" / "quarto" / "_site" / "problems.html")
    assert len(page.root.find_all("table", id="problem-table")) == 1
    markup = (work / "build" / "quarto" / "_site" / "problems.html").read_text()
    assert "dataTables.dataTables.min.css" in markup
    assert "searchPanes.dataTables.min.css" in markup
    assert "dataTables.searchPanes.min.js" in markup
    assert "assets/scripts/catalog-tables.js" in html.unescape(markup)
    assert "listing-filters" not in markup
    assert len(page.root.find_all("button", id="practice-sample")) == 1
    assert len(page.root.find_all("button", id="practice-print")) == 1


def test_sources_are_one_named_route_and_area_labels_come_from_the_registry(
    built_fixture: Path,
) -> None:
    site = built_fixture / "build" / "quarto" / "_site"
    home = read_html(site / "index.html")
    main = home.root.find_all("main")[0]
    assert [h.text for h in main.find_all("h2")] == []
    links = {a.text: a.attrs["href"] for a in main.find_all("a")}
    assert links["Sources"] == "sources.html"
    assert (site / "sources.html").is_file()
    assert not (site / "exams.html").exists()


def test_a_card_area_is_labelled_by_the_subject_registry(tmp_path: Path) -> None:
    """The label is the subject's wiki title, not the area id title-cased."""
    work = fixture_repo(tmp_path)
    (work / "wiki" / "Algebra" / "index.md").write_text(
        "---\ntitle: Abstract Algebra\norder: 1\n---\n\n# Abstract Algebra\n"
    )
    result = run_qualc("build", work)
    assert result.returncode == 0, result.stderr
    card = read_html(work / "build" / "quarto" / "_site" / "tag" / "PRB-INDEXP.html")
    [facts] = card.root.find_all("dl", **{"class": "page-facts"})
    assert "data-pagefind-ignore" in facts.attrs
    [area] = [
        fact.find_all("dd")[0].text
        for fact in facts.find_all("div")
        if fact.find_all("dt")[0].text == "Area"
    ]
    assert area == "Abstract Algebra"


def test_solution_navigation_in_browser(static_site: Path) -> None:
    site = static_site / "build" / "quarto" / "_site"
    with ThreadingHTTPServer(("127.0.0.1", 0), partial(SimpleHTTPRequestHandler, directory=site)) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                page = browser.new_page()
                page.goto(f"http://127.0.0.1:{server.server_port}/index.html")
                page.get_by_role("link", name="Problems", exact=True).first.click()
                solved = page.locator('#problem-table tbody a[href="tag/PRB-INDEXP.html"]')
                unsolved = page.locator('#problem-table tbody a[href="tag/P-CENTER.html"]')
                expect(solved).to_be_visible(timeout=30000)
                expect(unsolved).to_be_visible()
                page.get_by_role("link", name="With solutions", exact=True).first.click()
                expect(solved).to_be_visible(timeout=30000)
                expect(unsolved).to_have_count(0)
                solved.click()
                expect(page.locator(".qual-solution")).to_contain_text("left translation")
                browser.close()
        finally:
            server.shutdown()
            worker.join()


def test_solution_navigation_and_prefilled_submission_without_status_labels(
    static_site: Path,
) -> None:
    work = static_site

    site = work / "build" / "quarto" / "_site"
    home_links = LinkCollector()
    home_links.feed((site / "index.html").read_text())
    assert "problems.html?solution=available" in home_links.hrefs

    rows = {
        row["id"]: row
        for row in json.loads((site / "problems.json").read_text())["rows"]
    }
    assert rows["PRB-INDEXP"]["solutionUrl"] == rows["PRB-INDEXP"]["url"]
    assert "solutionUrl" not in rows["P-CENTER"]
    assert all("solutionStatus" not in row for row in rows.values())
    for row in rows.values():
        if "solutionUrl" in row:
            assert 'qual-solution' in (site / row["solutionUrl"]).read_text()
    collections = json.loads((site / "collection-problems.json").read_text())
    for source in collections.values():
        for item in source["items"]:
            assert "solution_status" not in item["meta"]
            assert item["meta"].get("solution_url") == rows[item["id"]].get("solutionUrl")

    unsolved = LinkCollector()
    unsolved.feed((site / "tag" / "P-CENTER.html").read_text())
    submission = [
        href
        for href in unsolved.hrefs
        if href.startswith("https://github.com/dzackgarza/new-qual-site/issues/new?")
    ]
    assert len(submission) == 1
    query = parse_qs(urlsplit(submission[0]).query)
    assert query["template"] == ["solution.yml"]
    assert query["card-id"] == ["P-CENTER"]
    assert query["card-title"] == ["The centre of a nontrivial $p\\dash$group"]
    assert query["source-appearance"] == [
        "UGA Algebra qualifying exam, Spring 2019, Problem 7"
    ]
    assert query["card-url"] == [
        "https://dzackgarza.github.io/new-qual-site/tag/P-CENTER.html"
    ]

    solved = LinkCollector()
    solved.feed((site / "tag" / "PRB-INDEXP.html").read_text())
    assert not any(
        href.startswith("https://github.com/dzackgarza/new-qual-site/issues/new?")
        for href in solved.hrefs
    )


def test_solution_issue_form_exposes_every_prefilled_card_field() -> None:
    issue_form = yaml.safe_load(
        (ROOT / ".github" / "ISSUE_TEMPLATE" / "solution.yml").read_text()
    )
    fields = {
        item["id"]
        for item in issue_form["body"]
        if item["type"] in {"input", "textarea"}
    }
    assert {
        "card-id",
        "card-title",
        "source-appearance",
        "card-url",
        "solution",
    } <= fields


def test_result_slogan_renders_with_prefilled_suggestion_link(
    built_fixture: Path,
) -> None:
    work = built_fixture

    site = work / "build" / "quarto" / "_site"
    page = (site / "tag" / "THM-SYLOW.html").read_text()
    assert "result-slogan-badge" in page
    assert "Sylow subgroups are as large as the $p$-part allows." in page

    links = LinkCollector()
    links.feed(page)
    suggestion = next(href for href in links.hrefs if "template=slogan.yml" in href)
    query = parse_qs(urlsplit(suggestion).query)
    assert query["card-id"] == ["THM-SYLOW"]
    assert query["card-title"] == ["Sylow's first theorem"]
    assert query["card-url"] == [
        "https://dzackgarza.github.io/new-qual-site/tag/THM-SYLOW.html"
    ]


def test_slogan_issue_form_exposes_every_prefilled_card_field() -> None:
    issue_form = yaml.safe_load(
        (ROOT / ".github" / "ISSUE_TEMPLATE" / "slogan.yml").read_text()
    )
    fields = {
        item["id"]
        for item in issue_form["body"]
        if item["type"] in {"input", "textarea"}
    }
    assert {"card-id", "card-title", "card-url", "slogan"} <= fields


def test_problem_pagination_is_library_owned(built_fixture: Path) -> None:
    """There is no bespoke Show-more implementation beside DataTables paging."""
    work = built_fixture

    app = (work / "build" / "quarto" / "_site" / "app.js").read_text()
    table_script = (
        work / "build" / "quarto" / "_site" / "assets" / "scripts" / "catalog-tables.js"
    ).read_text()
    assert (
        "listing-more"
        not in (work / "build" / "quarto" / "_site" / "problems.html").read_text()
    )
    assert "moreButton" not in app
    assert "pageLength: 50" in table_script
    assert 'bottomEnd: "paging"' in table_script
    assert "if (!filled) column.searchPanes.show = false;" in table_script


def test_a_subject_is_called_what_its_wiki_branch_calls_it(static_site: Path) -> None:
    """A subject is a wiki folder, and the branch's own title is its name.

    Every label used to be the area id with hyphens swapped and title case
    applied, which agreed with the registry that also listed the areas only
    because nobody had made the two disagree yet. Generate had a second version
    of the same problem: it read its areas out of the problem data, so it
    offered the same subjects in whatever order the first problem carrying each
    happened to appear.
    """
    work = static_site

    site = work / "build" / "quarto" / "_site"

    browser_data = json.loads((site / "problems.json").read_text())
    assert browser_data["areaNames"]["algebra"] == "Abstract Algebra"

    legacy = (site / "generate.html").read_text()
    assert "location.replace(target.href)" in legacy
    assert 'new URL("problems.html",document.baseURI)' in legacy



def test_the_build_emits_a_contents_rail_from_authored_headings(
    static_site: Path,
) -> None:
    """The in-page Contents rail is built at compile time, not in the browser.

    A page's own <h2>/<h3> become the rail, in document order, each anchor
    resolving to an id written onto the heading; an <h3> is marked a
    subsection. This is the guarantee app.js used to provide at load, now the
    compiler's.
    """
    work = static_site

    built = read_html(
        work / "build" / "quarto" / "_site" / "wiki" / "algebra" / "reading-order.html"
    )
    aside = built.root.find_all("aside", id="page-toc")[0]
    assert [a.attrs["href"] for a in aside.find_all("a")] == [
        "#groups",
        "#sylow",
        "#rings",
    ]
    assert [a.text for a in aside.find_all("a")] == ["Groups", "Sylow", "Rings"]
    assert [li.attrs.get("class", "") for li in aside.find_all("li")] == [
        "",
        "toc-subsection",
        "",
    ]

    body = built.root.find_all("article", **{"class": "page-body"})[0]
    heading_ids = {h.attrs["id"] for h in body.find_all("h2")} | {
        h.attrs["id"] for h in body.find_all("h3")
    }
    assert heading_ids == {"groups", "sylow", "rings"}
    assert built.root.find_all("details", **{"class": "page-toc-narrow"}) != []


def test_contents_rail_excludes_relation_apparatus(tmp_path: Path) -> None:
    site_root = tmp_path / "_site"
    assets_root = tmp_path / "assets"
    assets_root.mkdir()
    write_page(
        site_root,
        Path("tag/P-ONE.html"),
        {"title": "One"},
        (
            "<h2>Authored section</h2><p>Mathematics.</p>"
            '<section class="relation-group" data-relation-group="wiki-backlinks">'
            "<h2>What links to this</h2><ul><li>Backlink</li></ul></section>"
        ),
        "",
        {},
        build_asset_catalog(assets_root),
        StandardPage(Listing()),
    )

    built = read_html(site_root / "tag" / "P-ONE.html")
    aside = built.root.find_all("aside", id="page-toc")[0]
    assert aside.text.startswith("Contents")
    assert [a.text for a in aside.find_all("a")] == ["Authored section"]
    body = built.root.find_all("article", **{"class": "page-body"})[0]
    relation = body.find_all("section", **{"data-relation-group": "wiki-backlinks"})[0]
    assert relation.find_all("h2")[0].text == "What links to this"


@pytest.fixture(scope="module")
def static_site(tmp_path_factory: pytest.TempPathFactory) -> Path:
    """One build carrying the cards and pages this module's additive tests read.

    Each test reads its own card, page or listing row, or states a property of
    every page, which extra content cannot make false.
    """
    work = fixture_repo(
        tmp_path_factory.mktemp("static"),
        {
            "P-LIST.md": LIST_PROBLEM,
            "SRC-PACKET.md": COMPILATION_LISTING_A_SIBLING,
            "P-PACKET-1.md": PACKET_PROBLEM,
            "P-PACKET-2.md": FORMULA_TITLED_PROBLEM,
            "SRC-UGA-FALL-2019.md": _uga_sitting("SRC-UGA-FALL-2019", 2019, "fall"),
            "SRC-UGA-SPRING-2020.md": _uga_sitting(
                "SRC-UGA-SPRING-2020", 2020, "spring"
            ),
        },
    )
    legacy = work / "corpus" / "EXE-CENTER.md"
    (work / "corpus" / "P-CENTER.md").write_text(
        legacy.read_text().replace("id: EXE-CENTER", "id: P-CENTER", 1)
    )
    exam = work / "corpus" / "SRC-UGA-FIX.md"
    exam.write_text(
        exam.read_text().replace(
            "  area: algebra\n  date:\n",
            "  area: algebra\n  problems:\n  - id: P-CENTER\n    comment: Problem 7\n  date:\n",
        )
    )
    branch = work / "wiki" / "Algebra" / "index.md"
    branch.write_text(
        branch.read_text().replace("title: Algebra", "title: Abstract Algebra")
    )
    (work / "wiki" / "Algebra" / "reading-order.md").write_text(
        "---\ntitle: Reading Order\norder: 5\n---\n\n# Reading Order\n\n## Groups\n\ntext\n\n### Sylow\n\nmore\n\n## Rings\n\neven more\n"
    )
    result = run_qualc("build", work)
    assert result.returncode == 0, result.stderr
    return work


def test_a_source_counts_only_the_problem_cards_it_lists(static_site: Path) -> None:
    """SRC-PACKET lists P-PACKET-1 and a reprinted exam listing P-CENTER; the exam itself is not a problem."""
    site = static_site / "build" / "quarto" / "_site"
    rows = {
        row["id"]: row
        for row in json.loads((site / "sources.json").read_text())["rows"]
    }
    assert rows["SRC-PACKET"]["problemCount"] == 2
    assert all("worked" not in row for row in rows.values())


def test_an_institution_is_named_by_the_vocabulary(static_site: Path) -> None:
    site = static_site / "build" / "quarto" / "_site"
    sources = {
        row["id"]: row
        for row in json.loads((site / "sources.json").read_text())["rows"]
    }
    assert sources["SRC-UGA-FIX"]["institution"] == "University of Georgia"
    problems = {
        row["id"]: row
        for row in json.loads((site / "problems.json").read_text())["rows"]
    }
    assert problems["P-CENTER"]["institutions"] == ["University of Georgia"]


def test_site_apparatus_is_kept_out_of_the_search_index(built_fixture: Path) -> None:
    """Search excerpts should quote mathematics, not the slogan prompt."""
    page = read_html(
        built_fixture / "build" / "quarto" / "_site" / "tag" / "THM-SYLOW.html"
    )
    suggest = page.root.find_all("a", **{"class": "result-slogan-suggest"})[0]
    assert "data-pagefind-ignore" in suggest.attrs


def test_default_problem_order_is_by_first_area_then_title(tmp_path: Path) -> None:
    """Unsearched, the browser lists algebra before algebraic geometry, and a
    card classified under algebra and topology sits with algebra, after the
    algebra-only cards."""
    base = (ROOT / "tests" / "fixtures" / "kinds" / "PRB-INDEXP.md").read_text()

    def card(card_id: str, title: str, areas: list[str]) -> str:
        text = base.replace("PRB-INDEXP", card_id)
        text = text.replace(
            "title: Show a subgroup of index $p$ in a $p\\dash$group is normal",
            f"title: {title}",
        )
        return text.replace(
            "  areas:\n  - algebra\n",
            "  areas:\n" + "".join(f"  - {area}\n" for area in areas),
        )

    work = fixture_repo(
        tmp_path,
        {
            "P-ORDAG.md": card(
                "P-ORDAG", "Aaa geometric problem", ["algebraic-geometry"]
            ),
            "P-ORDMULTI.md": card(
                "P-ORDMULTI", "Aaa shared problem", ["algebra", "topology"]
            ),
            "P-ORDALG.md": card("P-ORDALG", "Zzz algebra problem", ["algebra"]),
        },
    )
    branch = work / "wiki" / "algebraic-geometry"
    branch.mkdir()
    (branch / "index.md").write_text(
        "---\ntitle: Algebraic Geometry\norder: 1\n---\n\n# Algebraic Geometry\n"
    )
    result = run_qualc("build", work)
    assert result.returncode == 0, result.stderr

    rows = json.loads(
        (work / "build" / "quarto" / "_site" / "problems.json").read_text()
    )["rows"]
    ordered = [
        row["id"]
        for row in sorted(rows, key=lambda row: row["order"])
        if row["id"].startswith("P-ORD")
    ]
    assert ordered == ["P-ORDALG", "P-ORDMULTI", "P-ORDAG"]


def test_a_search_excerpt_is_never_cut_inside_mathematics() -> None:
    """The 120-character excerpt drops a math span it would split, including
    one Pagefind's stored excerpt itself left unclosed."""
    import subprocess

    app = (ROOT / "site" / "app.js").read_text()
    source = app[app.index("const MATH_DELIMITER") : app.index("const dialog")]
    cases = {
        "Consider the ideal generated by two polynomials in the plane, whose radical is wanted: "
        + r"\(I = (x^2 - y^3,\; x - y^2) \subseteq \CC[x, y]\)"
        + " and more.": "Consider the ideal generated by two polynomials in the plane, whose radical is wanted: …",
        "Determine I for " + r"\[ I\definedas": "Determine I for …",
        "Short " + r"\(x\)" + " text.": "Short " + r"\(x\)" + " text.",
        "a" * 130: "a" * 120 + " …",
    }
    script = (
        source
        + "\nconst cases = "
        + json.dumps(list(cases))
        + ";\nconsole.log(JSON.stringify(cases.map((text) => excerptOf(text, 120))));\n"
    )
    result = subprocess.run(
        ["node", "-e", script], capture_output=True, text=True, check=True
    )
    assert json.loads(result.stdout) == list(cases.values())
