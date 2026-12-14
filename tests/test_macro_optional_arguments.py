r"""Declared macro parameters and native delimiters reach both renderers.

`\surjectsvia` has an empty optional first default and one mandatory argument.
The declaration, not its replacement body alone, supplies that calling convention.
"""

from __future__ import annotations

import json
import re

from qualc.emit import mathjax_header, tex_preamble

BODY = r"\xrightarrow[#1]{#2} { \mathrel{\mkern-16mu}\rightarrow }\,"


def test_the_emitted_preamble_declares_the_optional_parameter() -> None:
    assert tex_preamble({"\\surjectsvia": [BODY, 2, ""]}) == (
        "\\newcommand{\\surjectsvia}[2][]{" + BODY + "}"
    )


def test_mathjax_receives_the_optional_default() -> None:
    header = mathjax_header({"\\surjectsvia": [BODY, 2, ""]}, {})
    match = re.search(r"macros: (\{.*?\}), inlineMath", header)
    assert match is not None, "the header must embed the macros JSON"
    assert json.loads(match.group(1))["surjectsvia"] == [BODY, 2, ""]


ADDBASE_BODY = r"{ {}_{pt} }"


def test_declared_mandatory_arity_reaches_both_renderers() -> None:
    macros = {"\\base": [ADDBASE_BODY, 2]}
    assert tex_preamble(macros) == "\\newcommand{\\base}[2]{{ {}_{pt} }}"
    header = mathjax_header(macros, {})
    match = re.search(r"macros: (\{.*?\}), inlineMath", header)
    assert match is not None, "the header must embed the macros JSON"
    assert json.loads(match.group(1)) == {"base": [ADDBASE_BODY, 2]}


def test_mathjax_receives_native_paired_delimiters() -> None:
    header = mathjax_header({}, {"\\pair": ["\\lvert", "\\rvert"]})
    match = re.search(r"pairedDelimiters: (\{.*?\}) \}", header)
    assert match is not None, "the header must embed native paired delimiters"
    assert json.loads(match.group(1)) == {"pair": ["\\lvert", "\\rvert"]}
