"""Data model for the AQA Core Maths (1350) question bank.

Text markup (gen/markup.py): maths and quantities in $...$ (LaTeX that both KaTeX and matplotlib mathtext accept:
write \\leq/\\geq, \\times, \\mathrm{...} for upright units inside maths).  Units outside maths: m s$^{-1}$.
Outside maths: <b>, <i>, <br>.

Difficulty d: 1 Foundation (E-D) · 2 Core (C) · 3 Standard (B) · 4 Hard (A) · 5 Stretch (A*).

Mark schemes (P.ms) follow AQA's layout: one marking point per mark (✓); more points than marks means "max n".
Lines beginning "Accept", "Reject", "Ignore", "Note", "Allow", "Condone", "Do not accept" or "ECF" go in the
Comments column and earn nothing themselves.  For a calculation give `answer` (the final value with unit);
the first marking point then restates it.
"""
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union


@dataclass
class T:
    """Table.  blank=True: a table the candidate completes ('' cells are left blank)."""
    header: List[str]
    rows: List[List[str]]
    caption: str = ""
    blank: bool = False
    widths: Optional[List[float]] = None


@dataclass
class C:
    """Graph on graph paper.  series: {label: [(x, y) or (x, y, error), ...]}.
    style 'line' joins points, 'curve' a smooth curve, 'points' crosses only, 'bars' a bar chart, 'blank' empty axes."""
    x_label: str
    y_label: str
    series: dict
    style: str = "line"
    caption: str = ""
    xlim: Optional[Tuple[float, float]] = None
    ylim: Optional[Tuple[float, float]] = None
    size: Tuple[float, float] = (6.0, 3.8)
    logy: bool = False


Figure = Union[T, C]


@dataclass
class P:
    """One numbered part, printed "0 3 . 2".
    ms      marking points (one mark each); extra points = "max n"
    answer  the correct answer for a calculation ("Correct answer = 2 marks")
    unit    answer line: None = ordinary answer lines; "" = "........"; "m s$^{-1}$" = "...... m s⁻¹"
    ext     extended response (a 6-mark quality-of-written-communication question)
    """
    text: str
    marks: int
    ms: List[str] = field(default_factory=list)
    d: int = 3
    answer: str = ""
    unit: Optional[str] = None
    lines: Optional[int] = None
    figs: List[Figure] = field(default_factory=list)
    after: str = ""
    ext: bool = False
    draw: int = 0


@dataclass
class Q:
    id: str
    topic: str                    # main topic slug (bank/topics.py)
    parts: List[P]
    intro: str = ""
    figs: List[Figure] = field(default_factory=list)
    also: List[str] = field(default_factory=list)
    title: str = ""
    kind: str = ""                # "" structured · "prac" Paper 3 Section A (practical / data analysis)

    @property
    def marks(self):
        return sum(p.marks for p in self.parts)

    @property
    def ext_marks(self):
        return sum(p.marks for p in self.parts if p.ext)

    @property
    def passage(self):
        return []

    @property
    def d(self):
        tot = self.marks or 1
        return max(1, min(5, round(sum(p.d * p.marks for p in self.parts) / tot + 0.01)))

    def leaves(self):
        return self.parts


@dataclass
class M:
    """A one-mark multiple-choice question (quick checks, quick-fire and Section B of the mock papers)."""
    id: str
    topic: str
    stem: str
    options: List[str]
    answer: str = "A"
    d: int = 2
    why: str = ""
    figs: List[Figure] = field(default_factory=list)
    marks = 1


@dataclass
class Note:
    """Revision notes for one topic: sections of (heading, [bullet, ...]); keys = key equations/terms;
    mistakes = where marks are lost; examples = worked examples (question, [steps])."""
    topic: str
    sections: List[Tuple[str, List[str]]]
    keys: List[Tuple[str, str]] = field(default_factory=list)
    mistakes: List[str] = field(default_factory=list)
    examples: List[Tuple[str, List[str]]] = field(default_factory=list)
