"""A* deep dives for AQA Core Maths (1350): critical path analysis, normal distribution, compound interest, confidence intervals."""
import math
import random
from _svg import *

# ---------------------------------------------------------------- critical path (activity on node)
ACT = {"A": (3, 110, 90, []), "B": (4, 110, 290, []), "C": (2, 330, 190, ["A"]), "D": (5, 330, 50, ["A"]),
       "E": (3, 550, 250, ["B", "C"]), "F": (2, 700, 130, ["D", "E"])}
EST = {"A": 0, "B": 0, "C": 3, "D": 3, "E": 5, "F": 8}
LFT = {"A": 3, "B": 5, "C": 5, "D": 8, "E": 8, "F": 10}
CRIT = {"A", "C", "D", "E", "F"}


def _node(n):
    d, x, y, _ = ACT[n]
    out = [box(x, y, 120, 70, "", "blue", fo=.08), line(x - 60, y - 10, x + 60, y - 10, "ink", 1, arrow=False),
           text(x, y - 24, f"{n}  ({d} days)", 14, weight="700"),
           g(text(x - 30, y + 14, f"EST {EST[n]}", 12, weight="700", fill=C["green"]), s="2"),
           g(text(x + 30, y + 14, f"LFT {LFT[n]}", 12, weight="700", fill=C["red"]), s="3")]
    fl = LFT[n] - d - EST[n]
    out.append(g(text(x, y + 50, f"float {fl}", 12, weight="700", fill=C["purple"] if fl else C["orange"]), s="4"))
    if n in CRIT:
        out.append(g(box(x, y, 124, 74, "", "orange", fo=.18, under=False, sw=4), s="4"))
    return "".join(out)


def _arrow(a, b):
    _, x1, y1, _ = ACT[a]
    _, x2, y2, _ = ACT[b]
    crit = a in CRIT and b in CRIT and EST[a] + ACT[a][0] == EST[b]
    return line(x1 + 60, y1, x2 - 62, y2, "ink", 2) + (g(line(x1 + 60, y1, x2 - 62, y2, "orange", 5, arrow=False), s="4") if crit else "")


CPA = svg(800, 360,
    *[_arrow(p, n) for n, (_, _, _, ps) in ACT.items() for p in ps],
    *[_node(n) for n in ACT],
    g(text(600, 340, "minimum project time = 10 days", 14, weight="700", fill=C["orange"]), s="4"),
)
CPA_CAPS = [
    "Each box is an activity with its duration. Arrows show precedence: C and D need A; E needs B and C; F needs D and E.",
    "<b>Forward pass:</b> earliest start time (EST) = the <b>largest</b> (earliest start + duration) of all predecessors. E: max(0 + 4, 3 + 2) = 5. F: max(3 + 5, 5 + 3) = 8. Project ends at 8 + 2 = 10.",
    "<b>Backward pass:</b> latest finish time (LFT) = the <b>smallest</b> (LFT − duration) of all successors, starting from 10 at the end. A: min(5 − 2, 8 − 5) = 3.",
    "<b>Float</b> = LFT − duration − EST. Activities with zero float are <b>critical</b>: here A–C–E–F and A–D–F are both critical paths. B has 1 day of float, so it can be delayed by a day without delaying the project.",
]

# ---------------------------------------------------------------- normal distribution
MU, SD = 100, 15


def nx(v):
    return 80 + (v - 40) / 120 * 660


def ny(p):
    return 320 - p * 9000


def pdf(v):
    return math.exp(-((v - MU) / SD) ** 2 / 2) / (SD * math.sqrt(2 * math.pi))


def _band(a, b, col, op):
    pts = [(nx(a), ny(0))] + [(nx(a + (b - a) * i / 60), ny(pdf(a + (b - a) * i / 60))) for i in range(61)] + [(nx(b), ny(0))]
    return f'<path d="M{" L".join(f"{x:.1f},{y:.1f}" for x, y in pts)} Z" fill="{C[col]}" fill-opacity="{op}"/>'


NORM = svg(820, 380,
    _band(55, 145, "blue", .15), _band(70, 130, "blue", .2), _band(85, 115, "blue", .3), _band(120, 160, "red", .5),
    path("M" + " L".join(f"{nx(40 + i * 0.6):.1f},{ny(pdf(40 + i * 0.6)):.1f}" for i in range(201)), "blue", 3),
    line(60, 320, 770, 320, "ink", 1.5),
    *[g(line(nx(v), 320, nx(v), 328, "ink", 1.5, arrow=False), text(nx(v), 342, str(v), 12)) for v in range(55, 146, 15)],
    *[text(nx(v), 360, lab, 11, cls="mu") for v, lab in ((55, "μ−3σ"), (70, "μ−2σ"), (85, "μ−σ"), (100, "μ"), (115, "μ+σ"), (130, "μ+2σ"), (145, "μ+3σ"))],
    text(nx(100), 180, "68%", 15, weight="700"), text(90, 100, "within 1σ: 68%", 13, "start", weight="700"), text(90, 120, "within 2σ: 95%", 13, "start", weight="700", fill=C["blue"]), text(90, 140, "within 3σ: 99.7%", 13, "start", cls="mu"),
    text(nx(128), 250, "P(X > 120)", 13, "start", weight="700", fill=C["red"]), text(nx(128), 268, "= 0.0912", 13, "start", weight="700", fill=C["red"]),
)

# ---------------------------------------------------------------- compound vs simple interest
def ix(t):
    return 90 + t * 32


def iy(v):
    return 330 - (v - 800) * 0.13


INT = svg(820, 380,
    axes(90, 330, 740, 40, "years", "value / £", [(ix(t), str(t)) for t in range(0, 21, 5)], [(iy(v), f"£{v}") for v in (1000, 1500, 2000, 2500)]),
    path("M" + " L".join(f"{ix(t):.1f},{iy(1000 + 50 * t):.1f}" for t in range(21)), "grey", 3, dash="6 4"),
    path("M" + " L".join(f"{ix(t / 4):.1f},{iy(1000 * 1.05 ** (t / 4)):.1f}" for t in range(81)), "green", 3.5),
    circle(ix(20), iy(2653.3), 6, "green", fo=1), text(ix(20) - 8, iy(2653.3) - 16, "£2653.30 compound", 13, "end", weight="700", fill=C["green"]),
    circle(ix(20), iy(2000), 6, "grey", fo=1), text(ix(20) - 8, iy(2000) + 20, "£2000 simple", 13, "end", weight="700", fill=C["grey"]),
)

# ---------------------------------------------------------------- confidence intervals: repeated samples
random.seed(7)
CI_ROWS = []
MISS = 0
for i in range(20):
    m = 50 + random.gauss(0, 1)
    if i == 13:
        m = 52.3                                       # make the one in twenty that misses visible
    lo, hi = m - 1.96, m + 1.96
    miss = not (lo <= 50 <= hi)
    MISS += miss
    y = 40 + i * 15
    col = "red" if miss else "blue"
    CI_ROWS.append(line(470 + (lo - 50) * 60, y, 470 + (hi - 50) * 60, y, col, 3, arrow=False))
    CI_ROWS.append(circle(470 + (m - 50) * 60, y, 4, col, fo=1))
CI = svg(820, 360,
    line(470, 25, 470, 340, "green", 2, arrow=False, dash="6 4"), text(470, 352, "true mean μ (unknown in practice)", 12, weight="700", fill=C["green"]),
    *CI_ROWS,
    text(120, 120, "20 samples,", 13, weight="700"), text(120, 140, "20 different 95%", 13, weight="700"), text(120, 160, "intervals", 13, weight="700"),
    text(110, 220, "red: misses μ", 13, weight="700", fill=C["red"]), text(110, 240, "(about 1 in 20)", 13, weight="700", fill=C["red"]),
)

DEEP = [
    dict(topic="critical-path", title="Critical path analysis: forward pass, backward pass, float",
         intro="Full marks need <b>both passes</b> shown on the network, the float calculated for every activity and the critical path(s) stated with the minimum project time.",
         blocks=[
             ("anim", "Analysing a six-activity project", CPA, CPA_CAPS),
             ("tip", "On the forward pass take the <b>maximum</b>; on the backward pass take the <b>minimum</b>. Swapping them is the single most common error."),
             ("model", "Activity B is delayed by 3 days. What is the effect on the project?", 2, [
                 "B has a float of 1 day, so 1 day of the delay is absorbed.",
                 "The project is delayed by 3 − 1 = 2 days, finishing in 12 days, and B (then E, F) becomes critical.",
             ]),
             ("pitfalls", ["Missing an arrow when an activity has several immediate predecessors (check every row of the precedence table).", "Giving only one critical path when there are two.", "Confusing earliest start with earliest finish."]),
             ("check", [("Why might a project manager focus resources on critical activities?", "Any delay to a critical activity delays the whole project; speeding them up is the only way to shorten it.")]),
         ]),
    dict(topic="normal-distribution", title="Normal distribution: picture, standardise, interpret",
         intro="Always sketch the curve and shade the region you want before calculating. It catches most errors.",
         blocks=[
             ("fig", NORM, "IQ-style scores with μ = 100, σ = 15. About 68% lie within one standard deviation of the mean; the red tail is P(X > 120)."),
             ("steps", [
                 ("Standardise", "\\(z = \\frac{x - \\mu}{\\sigma} = \\frac{120 - 100}{15} = 1.333\\)."),
                 ("Use the calculator or table", "P(Z > 1.333) = 1 − P(Z < 1.333) = 1 − 0.9088 = 0.0912 (tables with z = 1.33 give 0.0918)."),
                 ("Interpret", "About 9% of people score above 120."),
                 ("Check it is reasonable", "Is the data roughly symmetric and bell-shaped? Values beyond 3σ should be very rare."),
             ]),
             ("model", "Battery lifetimes are normally distributed, mean 40 hours, s.d. 4 hours. The maker offers a refund if one lasts under 34 hours. What proportion is refunded?", 3, [
                 "\\(z = (34 - 40)/4 = -1.5\\).",
                 "P(Z < −1.5) = 0.0668.",
                 "About 6.7% of batteries would be refunded.",
             ]),
             ("pitfalls", ["Using the variance instead of the standard deviation.", "Giving P(Z < z) when the question asks for 'more than'.", "Not interpreting the probability in context."]),
         ]),
    dict(topic="percentages-interest", title="Compound interest and AER",
         intro="Compound growth is multiplicative: each year's interest earns interest. Comparing products fairly needs the <b>AER</b>.",
         blocks=[
             ("fig", INT, "£1000 invested at 5% per year for 20 years. Simple interest adds £50 each year; compound interest multiplies by 1.05 each year."),
             ("steps", [
                 ("Compound formula", "\\(A = P(1 + r)^n\\): \\(1000 \\times 1.05^{20} = £2653.30\\)."),
                 ("AER", "If interest is paid n times a year at nominal rate r: AER = \\((1 + r/n)^n - 1\\). E.g. 6% paid monthly: \\((1.005)^{12} - 1 = 6.17\\%\\)."),
                 ("Reverse percentages", "After a 20% rise a price is £84, so the original is 84 ÷ 1.2 = £70 (not 84 × 0.8)."),
                 ("Real terms", "Real growth ≈ (1 + nominal rate) ÷ (1 + inflation) − 1. At 5% interest and 3% inflation: 1.05 ÷ 1.03 − 1 = 1.9%."),
             ]),
             ("model", "Account X pays 4.8% a year compounded annually. Account Y pays 0.4% a month compounded monthly. Which is better? Show your working.", 3, [
                 "Y's AER = \\(1.004^{12} - 1 = 0.0491\\) = 4.91%.",
                 "X's AER = 4.8%.",
                 "Y is better because its AER is higher (ignoring any restrictions or fees).",
             ]),
             ("pitfalls", ["Adding percentages over several years instead of multiplying.", "Using 12 × 0.4% = 4.8% as the AER.", "Reverse percentages by subtracting the percentage."]),
         ]),
    dict(topic="confidence-intervals", title="What a 95% confidence interval really means",
         intro="The interval changes from sample to sample; the true mean does not. That idea is what examiners test in the interpretation marks.",
         blocks=[
             ("fig", CI, "Twenty samples from the same population, each giving its own 95% confidence interval. In the long run about 95% of such intervals contain μ."),
             ("steps", [
                 ("Formula", "95% CI for a mean: \\(\\bar{x} \\pm 1.96 \\frac{\\sigma}{\\sqrt{n}}\\) (use s for σ if n is large)."),
                 ("Worked", "n = 50, \\(\\bar{x}\\) = 12.4, s = 3.1: standard error = 3.1/√50 = 0.438; 1.96 × 0.438 = 0.859; CI = (11.54, 13.26)."),
                 ("Width", "Larger n gives a narrower interval (√n in the denominator)."),
             ]),
             ("model", "Interpret the 95% confidence interval (11.54, 13.26) for the mean time in minutes to complete a task.", 2, [
                 "We are 95% confident that the true (population) mean time lies between 11.54 and 13.26 minutes.",
                 "That is, 95% of intervals constructed this way would contain the true mean.",
             ]),
             ("pitfalls", ["Saying '95% of the data lies in the interval'.", "Saying 'there is a 95% chance the sample mean is in the interval' (it always is: it is the centre).", "Forgetting to divide by √n."]),
             ("check", [("A claim says the mean is 14 minutes. What does the CI suggest?", "14 is outside (11.54, 13.26), so there is evidence the claim is too high.")]),
         ]),
]
