# AQA Level 3 Certificate in Mathematical Studies – Core Maths (1350) revision site

Static site: the 17 topics of the 1350 specification (compulsory content plus options 2A Statistical techniques, 2B Critical path and
risk analysis, 2C Graphical techniques) with notes, practice questions with AQA-style M1/A1/B1/E1 mark schemes (every answer computed
from the question's numbers, difficulty 1–5), quick checks, every real AQA 1350 question (specimen, June 2016 – June 2025) by topic with
its mark scheme, mock papers (Paper 1 and Paper 2A/2B/2C, 60 marks each), a formulae page, a paper builder with PDF export, search
and quick-fire. Progress is kept in localStorage under the `aqacm:` prefix.

The preliminary material pages a question uses are shown under it (`tools/context.py`; June 2016 and June 2019 are not on AQA's site). There is no older qualification, so no old-spec questions.

## Build
    python tools/fetch_aqa.py                  # real papers, mark schemes, inserts, preliminary material -> official-papers/
    python tools/past.py --crops --pdfdata     # split official-papers/ into questions -> data/past.json, crops
    python build.py                            # -> site/   (--no-pdf skips the PDFs)

Never edit `site/` by hand. Preview: `python -m http.server 8813 --directory site`.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
