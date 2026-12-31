"""Practice questions on the compulsory content (Papers 1 and 2): data, personal finance, estimation and critical analysis.

Every number in a mark scheme is computed here from the numbers in the question, so answers and working always agree.
Mark schemes follow AQA's Core Maths style: M1 method, A1 accuracy (dependent on the method), B1 independent mark, E1 explanation."""
import math
from gen.model import Q, P, T


def gbp(x, dp=2):
    s = f"{abs(x):,.{dp}f}"
    return ("−£" if x < 0 else "£") + s


def r2(x, dp=2):
    return f"{x:,.{dp}f}"


def qty(s, unit):
    """a formatted number with its unit: £46.70 but 12.0 GB"""
    return f"£{s}" if unit == "£" else f"{s} {unit}"


QUESTIONS = []
add = QUESTIONS.append

# =========================================================================== 1.1 data collection and sampling
STRATA = [
    ("S-STR-1", "A sixth form has 180 Year 12 students and 140 Year 13 students. The head of sixth form wants a stratified sample of 40 students to ask about study spaces.",
     [("Year 12", 180), ("Year 13", 140)], 40, "students", "study spaces"),
    ("S-STR-2", "A company employs 64 office staff, 210 warehouse staff and 46 drivers. The manager wants a stratified sample of 50 employees for a survey on working hours.",
     [("office staff", 64), ("warehouse staff", 210), ("drivers", 46)], 50, "employees", "working hours"),
    ("S-STR-3", "A gym has 520 members aged under 30, 760 aged 30 to 59 and 220 aged 60 or over. It wants a stratified sample of 75 members to ask about opening times.",
     [("under 30", 520), ("30 to 59", 760), ("60 or over", 220)], 75, "members", "opening times"),
    ("S-STR-4", "A village has 312 households in the old town, 450 on the new estate and 138 on outlying farms. The council wants a stratified sample of 60 households about a bypass.",
     [("old town", 312), ("new estate", 450), ("farms", 138)], 60, "households", "the bypass"),
    ("S-STR-5", "A university department has 410 first-year, 365 second-year and 325 third-year students. A stratified sample of 80 students is wanted for a survey on lectures.",
     [("first-year", 410), ("second-year", 365), ("third-year", 325)], 80, "students", "lectures"),
]
for qid, intro, groups, n, who, topic_ in STRATA:
    N = sum(g for _, g in groups)
    raw = [(name, g * n / N) for name, g in groups]
    ans = "; ".join(f"{name}: {x:.2f} → {round(x)}" for name, x in raw)
    big = max(groups, key=lambda g: g[1])
    add(Q(qid, "data-collection", title="Stratified sampling", intro=intro, parts=[
        P(f"Work out how many {who} from each group should be in the sample.", 3,
          [f"M1: uses (group size ÷ {N}) × {n} for at least one group", f"A1: one group correct ({ans.split(';')[0]})",
           f"A1: all correct and the total is {n} ({ans})", "Accept rounding that keeps the total correct"], d=2),
        P(f"Explain why a stratified sample is better here than a simple random sample of {n} {who}.", 1,
          [f"E1: each group is represented in proportion to its size, so the views of each group on {topic_} are fairly represented (a random sample could, by chance, include too many {big[0]})"], d=2),
        P(f"The person doing the survey suggests instead asking the first {n} {who} they meet one morning. Give two reasons why this sample may be biased.", 2,
          [f"B1: not random / opportunity sample – only {who} present at that time and place can be chosen", "B1: some groups are more likely to be there (e.g. by timetable, shift or habit), so they are over-represented; others are excluded",
           "Accept: people may avoid the surveyor / friends of the surveyor chosen"], d=2),
    ]))

QUESTIONNAIRES = [
    ("S-QUE-1", "A café owner wants to know how often customers buy coffee. She writes this question:", "“How much coffee do you drink? ☐ A little ☐ Some ☐ A lot”",
     "“How many cups of coffee do you buy in a typical week? ☐ 0 ☐ 1–3 ☐ 4–6 ☐ 7–9 ☐ 10 or more”"),
    ("S-QUE-2", "A council wants views on a new cycle lane. Its survey asks:", "“Don’t you agree that the new cycle lane will make the town safer? ☐ Yes ☐ No”",
     "“What effect do you think the new cycle lane will have on road safety in the town? ☐ Much safer ☐ Safer ☐ No change ☐ Less safe ☐ Much less safe”"),
    ("S-QUE-3", "A student is investigating screen time. Her questionnaire asks:", "“How many hours a day do you spend on your phone? ☐ 0–2 ☐ 2–4 ☐ 4–6”",
     "“On a typical school day, how many hours do you spend on your phone? ☐ less than 2 ☐ 2 to less than 4 ☐ 4 to less than 6 ☐ 6 or more”"),
    ("S-QUE-4", "A gym manager writes this question for members:", "“How old are you? ☐ 18–25 ☐ 25–40 ☐ 40–60”",
     "“How old are you? ☐ 18–24 ☐ 25–39 ☐ 40–59 ☐ 60 or over”"),
    ("S-QUE-5", "A cinema asks customers:", "“Our snacks are great value, aren’t they? ☐ Yes ☐ No”",
     "“How would you rate the value for money of our snacks? ☐ Very good ☐ Good ☐ Fair ☐ Poor ☐ Very poor”"),
    ("S-QUE-6", "A bus company wants to know how far people travel to work. It asks:", "“Do you travel a long way to work? ☐ Yes ☐ No”",
     "“About how far do you travel to work each day (one way)? ☐ under 2 miles ☐ 2 to under 5 miles ☐ 5 to under 10 miles ☐ 10 miles or more”"),
]
CRIT = {
    "S-QUE-1": ["B1: response options are vague / subjective – ‘a little’ means different things to different people", "B1: no time frame (per day? per week?)"],
    "S-QUE-2": ["B1: leading question – it suggests the answer ‘yes’", "B1: only two options – no way to express a neutral or partial view"],
    "S-QUE-3": ["B1: overlapping classes – 2 and 4 appear in two boxes", "B1: no option for more than 6 hours / no time frame such as a school day"],
    "S-QUE-4": ["B1: overlapping classes (25 and 40 in two boxes)", "B1: no box for people over 60 / under 18"],
    "S-QUE-5": ["B1: leading question – it assumes the snacks are great value", "B1: only yes/no – no range of opinion"],
    "S-QUE-6": ["B1: ‘a long way’ is subjective / vague", "B1: yes/no answers give no measure of distance or time"],
}
for qid, intro, bad, good in QUESTIONNAIRES:
    add(Q(qid, "data-collection", title="Writing a survey question", intro=f"{intro} {bad}", parts=[
        P("Give two criticisms of this question.", 2, CRIT[qid], d=1),
        P("Write an improved version of the question, with response boxes.", 2,
          [f"B1: clear, neutral question with a time frame or measurable quantity – e.g. {good}", "B1: response boxes that do not overlap and cover all possible answers"], d=2),
    ]))

# =========================================================================== 1.2 representing data
HISTS = [
    ("R-HIS-1", "The table shows the times, t minutes, that 120 customers waited at a call centre.", "t minutes",
     [(0, 2, 18), (2, 5, 42), (5, 10, 35), (10, 20, 25)], 8, "customers waited more than 8 minutes"),
    ("R-HIS-2", "The table shows the masses, m grams, of 200 apples from an orchard.", "m grams",
     [(80, 100, 24), (100, 110, 46), (110, 120, 58), (120, 140, 52), (140, 180, 20)], 130, "apples have a mass greater than 130 g"),
    ("R-HIS-3", "The table shows the distances, d km, that 150 employees travel to work.", "d km",
     [(0, 5, 45), (5, 10, 39), (10, 20, 36), (20, 40, 30)], 15, "employees travel more than 15 km"),
    ("R-HIS-4", "The table shows the ages, a years, of 90 people at a concert.", "a years",
     [(15, 20, 21), (20, 25, 24), (25, 35, 27), (35, 55, 18)], 30, "people are aged 30 or over"),
    ("R-HIS-5", "The table shows the heights, h cm, of 160 seedlings.", "h cm",
     [(0, 4, 16), (4, 6, 34), (6, 8, 52), (8, 12, 40), (12, 20, 18)], 10, "seedlings are taller than 10 cm"),
]
for qid, intro, var, cls, cut, what in HISTS:
    rows = [[f"{a} ≤ {var.split()[0]} < {b}", str(f)] for a, b, f in cls]
    fds = [(a, b, f, f / (b - a)) for a, b, f in cls]
    a2, b2, f2, d2 = fds[1]
    a4, b4, f4, d4 = fds[-1]
    est = 0.0
    for a, b, f, d in fds:
        if b <= cut:
            continue
        est += f if a >= cut else f * (b - cut) / (b - a)
    split = next((a, b, f) for a, b, f in cls if a < cut < b)
    add(Q(qid, "data-representation", title="Histograms", intro=intro, figs=[T([var.capitalize(), "Frequency"], rows)], parts=[
        P(f"Work out the frequency densities for the classes {rows[1][0]} and {rows[-1][0]}.", 2,
          [f"M1: frequency ÷ class width for either class", f"A1: {d2:g} and {d4:g}"], d=1),
        P(f"A histogram is drawn. Explain why the bar for {rows[-1][0]} is not the tallest, even though it may not have the smallest frequency.", 1,
          ["E1: the height shows frequency density; the class is wide, so its frequency is spread over a wide interval (area represents frequency)"], d=2),
        P(f"Estimate how many {what}.", 3,
          [f"M1: identifies the part of the class {split[0]}–{split[1]} above {cut}: {split[2]} × ({split[1]} − {cut}) ÷ ({split[1]} − {split[0]})",
           "M1: adds the frequencies of the classes wholly above the value", f"A1: {est:.0f} (accept {math.floor(est)}–{math.ceil(est)})",
           "Note: the estimate assumes values are spread evenly within each class"], d=3),
    ]))

CFS = [
    ("R-CUM-1", "The cumulative frequency table shows the monthly mobile data used, in GB, by 80 customers.", "GB", [(0, 0), (5, 12), (10, 31), (15, 54), (20, 70), (30, 80)]),
    ("R-CUM-2", "The cumulative frequency table shows the journey times, in minutes, of 200 commuters.", "minutes", [(0, 0), (10, 22), (20, 70), (30, 128), (40, 172), (60, 200)]),
    ("R-CUM-3", "The cumulative frequency table shows the weekly earnings, in £, of 120 students with part-time jobs.", "£", [(0, 0), (20, 15), (40, 48), (60, 84), (80, 106), (120, 120)]),
    ("R-CUM-4", "The cumulative frequency table shows the reaction times, in milliseconds, of 60 drivers.", "ms", [(200, 0), (250, 9), (300, 27), (350, 45), (400, 54), (500, 60)]),
]


def interp(pts, target):
    for (x0, c0), (x1, c1) in zip(pts, pts[1:]):
        if c0 <= target <= c1 and c1 > c0:
            return x0 + (target - c0) * (x1 - x0) / (c1 - c0)
    return pts[-1][0]


for qid, intro, unit, pts in CFS:
    n = pts[-1][1]
    dp = 2 if unit == "£" else 1
    med, q1, q3 = interp(pts, n / 2), interp(pts, n / 4), interp(pts, 3 * n / 4)
    rows = [[f"≤ {x}", str(c)] for x, c in pts[1:]]
    add(Q(qid, "data-representation", title="Cumulative frequency", intro=intro, figs=[T([f"Upper class boundary ({unit})", "Cumulative frequency"], rows)], parts=[
        P(f"Use linear interpolation to estimate the median.", 2, [f"M1: finds the {n / 2:g}th value in the class containing it and interpolates", f"A1: {qty(f'{med:.{dp}f}', unit)} (accept ±0.5)"], d=2),
        P("Estimate the interquartile range.", 3,
          [f"M1: estimates the lower quartile ({n / 4:g}th value) or upper quartile ({3 * n / 4:g}th value)", f"A1: LQ ≈ {q1:.1f} and UQ ≈ {q3:.1f}", f"A1: IQR ≈ {qty(f'{q3 - q1:.{dp}f}', unit)} (follow through their quartiles)"], d=3),
        P("Explain why your answers are only estimates.", 1, ["E1: the raw data are not known – interpolation assumes the values are spread evenly within each class"], d=1),
    ]))

MISLEAD = [
    ("R-MIS-1", "A newspaper shows a bar chart of the number of burglaries in a town in two years. The vertical axis starts at 900. The bar for 2023 (950) looks half the height of the bar for 2024 (1000).",
     "the axis does not start at zero, so the increase of 50 (about 5%) looks like a doubling", "the chart gives no information about population change / no other years for context",
     "start the vertical axis at zero / show several years"),
    ("R-MIS-2", "An energy company’s advert shows its prices using pictures of light bulbs. Its price is shown by a bulb twice as tall and twice as wide as a rival’s bulb.",
     "the area of the bulb is four times as big, so the difference looks much larger than ×2", "there is no scale or units on the picture",
     "use bars (or bulbs) of equal width whose heights are in proportion to the prices / label the prices"),
    ("R-MIS-3", "A pie chart in a report shows the share of a council’s spending. The segments add up to 112%.",
     "the percentages add to more than 100%, so the chart cannot be accurate (categories overlap or there are errors)", "segment sizes cannot be compared fairly when the total is wrong",
     "correct the figures so that the segments add up to 100% / if the categories overlap, use a bar chart instead"),
    ("R-MIS-4", "A line graph of a company’s share price over 5 years has unequal intervals on the time axis: 2019, 2020, 2023, 2024.",
     "the time intervals are unequal, so the gradient (rate of change) is distorted", "a missing period hides what happened between 2020 and 2023",
     "use equal intervals for each year on the time axis / include the missing years"),
    ("R-MIS-5", "A website shows a 3D pie chart of phone brand market shares, tilted so the front segment is closest to the viewer.",
     "the 3D tilt makes the front segments look larger than their true share", "no percentages or totals are given, so the shares cannot be read accurately",
     "use a flat (2D) pie chart or a bar chart / label each segment with its percentage"),
]
for qid, intro, c1, c2, fix in MISLEAD:
    add(Q(qid, "data-representation", title="Misleading diagrams", intro=intro, parts=[
        P("Give two reasons why this diagram could be misleading.", 2, [f"B1: {c1}", f"B1: {c2}"], d=1),
        P("Suggest how the diagram could be improved.", 1, [f"B1: a correct improvement addressing one of the issues, e.g. {fix}"], d=1),
    ]))

# =========================================================================== 1.3 averages and spread
GROUPED = [
    ("A-GRP-1", "The table shows the number of hours, h, that 50 students spent on homework last week.", "h", [(0, 5, 8), (5, 10, 19), (10, 15, 12), (15, 20, 8), (20, 30, 3)], "hours"),
    ("A-GRP-2", "The table shows the amounts, £x, that 80 customers spent at a garden centre.", "x", [(0, 20, 14), (20, 40, 25), (40, 60, 22), (60, 100, 15), (100, 200, 4)], "£"),
    ("A-GRP-3", "The table shows the lengths, l cm, of 60 fish caught in a lake.", "l", [(10, 15, 6), (15, 20, 15), (20, 25, 21), (25, 30, 12), (30, 40, 6)], "cm"),
    ("A-GRP-4", "The table shows the times, t seconds, that 40 runners took to complete a 400 m race.", "t", [(50, 60, 4), (60, 70, 11), (70, 80, 15), (80, 90, 7), (90, 120, 3)], "seconds"),
    ("A-GRP-5", "The table shows the ages, a years, of 120 people using a library in one day.", "a", [(0, 16, 22), (16, 30, 18), (30, 50, 27), (50, 70, 33), (70, 90, 20)], "years"),
]
for qid, intro, v, cls, unit in GROUPED:
    n = sum(f for *_, f in cls)
    sfx = sum((a + b) / 2 * f for a, b, f in cls)
    mean = sfx / n
    modal = max(cls, key=lambda c: c[2] / (c[1] - c[0]) if False else c[2])
    cum, medc = 0, None
    for a, b, f in cls:
        cum += f
        if medc is None and cum >= n / 2:
            medc = (a, b)
    rows = [[f"{a} ≤ {v} < {b}", str(f)] for a, b, f in cls]
    add(Q(qid, "data-summary", title="Estimating the mean", intro=intro, figs=[T(["Class", "Frequency"], rows)], parts=[
        P("Work out an estimate of the mean.", 3, ["M1: uses midpoints of the classes", f"M1: Σfx ÷ Σf = {sfx:g} ÷ {n}", f"A1: {qty(f'{mean:.2f}', unit)} (accept {mean + 1e-9:.1f})"], d=2),
        P("Write down the class that contains the median.", 1, [f"B1: {medc[0]} ≤ {v} < {medc[1]}"], d=1),
        P("Explain why your answer to the first part is an estimate.", 1, ["E1: the exact values are not known; the midpoint is used to represent every value in a class"], d=1),
    ]))

COMPARE = [
    ("A-CMP-1", "A teacher compares the test marks of two classes.", "Class A", "Class B", (54, 12), (61, 25), "marks", "marks"),
    ("A-CMP-2", "A delivery firm compares the delivery times, in hours, of two couriers.", "Courier P", "Courier Q", (26, 9), (22, 18), "hours", "delivery times"),
    ("A-CMP-3", "A farmer compares the yields, in kg per tree, of two varieties of plum tree.", "Variety 1", "Variety 2", (38, 6), (34, 15), "kg", "yields"),
    ("A-CMP-4", "A gym compares the resting heart rates, in beats per minute, of members who swim and members who run.", "swimmers", "runners", (64, 11), (58, 8), "bpm", "resting heart rates"),
    ("A-CMP-5", "A council compares the waiting times, in days, for repairs in two areas.", "the North", "the South", (12, 7), (9, 13), "days", "waiting times"),
]
for qid, intro, g1, g2, (m1, i1), (m2, i2), unit, what in COMPARE:
    hi = g1 if m1 > m2 else g2
    cons = g1 if i1 < i2 else g2
    add(Q(qid, "data-summary", title="Comparing distributions", intro=intro,
          figs=[T(["", "Median", "Interquartile range"], [[g1, f"{m1} {unit}", f"{i1} {unit}"], [g2, f"{m2} {unit}", f"{i2} {unit}"]])], parts=[
        P(f"Make two comparisons between the {what} for {g1} and {g2}.", 4,
          [f"B1: the median for {hi} is higher", f"B1: in context – e.g. on average the {what} for {hi} are higher ({max(m1, m2)} {unit} against {min(m1, m2)} {unit})",
           f"B1: the interquartile range for {cons} is smaller", f"B1: in context – the {what} for {cons} are more consistent / vary less"], d=2),
        P("Give one reason why the median and interquartile range may be better measures to use here than the mean and range.", 1,
          ["E1: they are not affected by extreme values / outliers"], d=2),
    ]))

OUTL = [
    ("A-OUT-1", "The lower quartile of the prices of houses sold in a town last month was £186 000 and the upper quartile was £254 000. One house sold for £395 000.", 186000, 254000, 395000, "£", "house price"),
    ("A-OUT-2", "For the times taken by 30 students to run 1 km, the lower quartile was 4.6 minutes and the upper quartile 6.2 minutes. One student took 9.0 minutes.", 4.6, 6.2, 9.0, "", "time"),
    ("A-OUT-3", "For the daily rainfall in a city in March, the lower quartile was 1.2 mm and the upper quartile 5.8 mm. On one day 13.1 mm fell.", 1.2, 5.8, 13.1, "", "rainfall"),
    ("A-OUT-4", "For the weekly sales of a magazine at 40 shops, the lower quartile was 85 copies and the upper quartile 140 copies. One shop sold 205 copies.", 85, 140, 205, "", "sales figure"),
]
for qid, intro, q1, q3, x, cur, what in OUTL:
    iqr = q3 - q1
    lim = q3 + 1.5 * iqr
    out = x > lim
    fmt = (lambda v: f"£{v:,.0f}") if cur else (lambda v: f"{v:g}")
    add(Q(qid, "data-summary", title="Outliers", intro=intro + " An outlier is a value more than 1.5 × IQR above the upper quartile.", parts=[
        P(f"Is the value {fmt(x)} an outlier? Show how you decide.", 3,
          [f"M1: IQR = {fmt(iqr)}", f"M1: upper limit = {fmt(q3)} + 1.5 × {fmt(iqr)} = {fmt(lim)}", f"A1: {'yes – it is above' if out else 'no – it is below'} the limit (dependent on both M marks)"], d=2),
        P(f"Give one reason why an outlier should not always be removed from a data set.", 1,
          [f"E1: it may be a genuine value (e.g. a real {what}) and removing it would misrepresent the data; only remove it if it is an error"], d=2),
    ]))

SDS = [
    ("A-SD-1", "A machine fills bags of flour. For a sample of 12 bags, Σx = 12 072 g and Σx² = 12 145 296.", 12, 12072, 12145296, "g", "masses of the bags"),
    ("A-SD-2", "The numbers of goals scored in 10 matches give Σx = 28 and Σx² = 104.", 10, 28, 104, "goals", "numbers of goals"),
    ("A-SD-3", "The prices of 8 second-hand bikes give Σx = 1 760 and Σx² = 418 400 (in £).", 8, 1760, 418400, "£", "prices"),
]
for qid, intro, n, sx, sxx, unit, what in SDS:
    mean = sx / n
    sd = math.sqrt(sxx / n - mean ** 2)
    add(Q(qid, "data-summary", title="Mean and standard deviation", intro=intro, parts=[
        P("Work out the mean and the standard deviation. Use the formula σ = √(Σx²/n − x̄²).", 3,
          [f"B1: mean = {sx} ÷ {n} = {qty(f'{mean:.2f}', unit)}", f"M1: √({sxx} ÷ {n} − {mean:.2f}²)", f"A1: σ = {qty(f'{sd:.2f}', unit)} (accept 3 s.f.)"], d=3),
        P("Explain what the standard deviation tells you in this context.", 1, [f"E1: the typical distance of the values from the mean – a measure of how consistent the {what} are"], d=2),
    ]))

# =========================================================================== 2.1 percentages, interest and borrowing
COMPOUND = [
    ("F-CMP-1", "Amir invests £4 500 in a savings account paying 3.8% compound interest per year.", 4500, 3.8, 5),
    ("F-CMP-2", "Beth puts £12 000 into a fixed-rate bond paying 4.25% compound interest per year.", 12000, 4.25, 3),
    ("F-CMP-3", "Callum’s grandparents invest £2 000 for him at 5.1% compound interest per year.", 2000, 5.1, 10),
    ("F-CMP-4", "A club invests £7 250 at 2.9% compound interest per year.", 7250, 2.9, 4),
    ("F-CMP-5", "Dana saves £850 at 4.6% compound interest per year.", 850, 4.6, 6),
]
for qid, intro, P0, r, n in COMPOUND:
    V = P0 * (1 + r / 100) ** n
    S = P0 * (1 + r * n / 100)
    yrs = math.ceil(math.log(2) / math.log(1 + r / 100))
    add(Q(qid, "percentages-interest", title="Compound interest", intro=intro, parts=[
        P(f"Work out the value of the investment after {n} years.", 3,
          [f"M1: multiplier 1 + {r}/100 = {1 + r / 100:g}", f"M1: {P0:,} × {1 + r / 100:g}^{n}", f"A1: {gbp(V)}"], d=1),
        P(f"How much more interest is earned than with simple interest at the same rate?", 2,
          [f"M1: simple interest total = {P0:,} × {r}/100 × {n} = {gbp(S - P0)}", f"A1: {gbp(V - S)} (follow through their compound value)"], d=2),
        P("After how many whole years will the investment first be worth at least double its original value?", 2,
          ["M1: trial of values of n, or uses logarithms, with at least one correct evaluation", f"A1: {yrs} years"], d=3),
    ]))

AERS = [("F-AER-1", 0.35, "Account X pays 4.1% AER"), ("F-AER-2", 0.42, "Account X pays 5.2% AER"), ("F-AER-3", 0.3, "Account X pays 3.5% AER"),
        ("F-AER-4", 0.25, "Account X pays 3.1% AER")]
for qid, m, other in AERS:
    aer = ((1 + m / 100) ** 12 - 1) * 100
    xr = float(other.split()[3].rstrip("%"))
    better = "Account Y" if aer > xr else "Account X"
    add(Q(qid, "percentages-interest", title="AER", intro=f"Account Y pays {m}% interest per month, compounded monthly. {other}.", parts=[
        P("Work out the AER of Account Y.", 2, [f"M1: (1 + {m}/100)^12 − 1", f"A1: {aer:.2f}%"], d=2),
        P("Which account gives the better return? Give a reason.", 1, [f"B1: {better}, with comparison of {aer:.2f}% and {xr}% (follow through their AER)"], d=2),
        P("Explain why the AER is useful when comparing savings accounts.", 1, ["E1: it shows the interest over a year including compounding, so accounts that pay interest at different intervals can be compared fairly"], d=1),
    ]))

DEPS = [("F-DEP-1", "A new car costs £24 500. Its value falls by 15% each year.", 24500, 15, 3, 10000),
        ("F-DEP-2", "A laptop costs £1 150 and loses 28% of its value each year.", 1150, 28, 2, 300),
        ("F-DEP-3", "A van costs £31 000 and depreciates by 18% a year.", 31000, 18, 4, 8000),
        ("F-DEP-4", "A tractor costs £68 000 and depreciates by 12% a year.", 68000, 12, 5, 30000)]
for qid, intro, c, r, n, thr in DEPS:
    v = c * (1 - r / 100) ** n
    k = 0
    while c * (1 - r / 100) ** k >= thr:
        k += 1
    add(Q(qid, "percentages-interest", title="Depreciation", intro=intro, parts=[
        P(f"Work out its value after {n} years.", 3, [f"M1: multiplier {1 - r / 100:g}", f"M1: {c:,} × {1 - r / 100:g}^{n}", f"A1: {gbp(v)}"], d=1),
        P(f"After how many complete years is it first worth less than £{thr:,}?", 2, ["M1: trial and improvement or logarithms with a correct evaluation", f"A1: {k} years"], d=2),
    ]))

LOANS = [("F-LOAN-1", "Erin borrows £8 000 for a car. She repays £245.50 a month for 3 years.", 8000, 245.50, 36),
         ("F-LOAN-2", "Femi takes a £15 000 loan for home improvements, repaying £318.20 a month for 5 years.", 15000, 318.20, 60),
         ("F-LOAN-3", "Gina buys a sofa for £1 600 on credit, paying £74.90 a month for 2 years.", 1600, 74.90, 24),
         ("F-LOAN-4", "Harry borrows £4 500, repaying £143.80 a month for 3 years.", 4500, 143.80, 36)]
for qid, intro, L, pm, n in LOANS:
    tot = pm * n
    add(Q(qid, "percentages-interest", title="The cost of a loan", intro=intro, parts=[
        P("Work out the total amount repaid and the total interest paid.", 3, [f"M1: {pm} × {n}", f"A1: total repaid {gbp(tot)}", f"A1: interest {gbp(tot - L)}"], d=1),
        P("Work out the interest as a percentage of the amount borrowed.", 2, [f"M1: {gbp(tot - L)} ÷ {gbp(L)} × 100", f"A1: {(tot - L) / L * 100:.1f}%"], d=1),
        P("A friend says the APR is this percentage divided by the number of years. Explain why this is not correct.", 1,
          ["E1: the amount owed falls as repayments are made, so the interest is charged on a reducing balance – the APR is higher than this simple average (and includes fees)"], d=3),
    ]))

REVERSE = [("F-REV-1", "In a sale, a coat costs £68 after a 15% reduction.", 68, -15, "the original price"),
           ("F-REV-2", "A bill is £258 including VAT at 20%.", 258, 20, "the price before VAT"),
           ("F-REV-3", "After a 6% pay rise, Ian earns £31 535 a year.", 31535, 6, "his salary before the rise"),
           ("F-REV-4", "A house is worth £276 000 after rising in value by 8% in a year.", 276000, 8, "its value a year ago")]
for qid, intro, after, pc, what in REVERSE:
    orig = after / (1 + pc / 100)
    add(Q(qid, "percentages-interest", title="Reverse percentages", intro=intro, parts=[
        P(f"Work out {what}.", 2, [f"M1: {after:,} ÷ {1 + pc / 100:g}", f"A1: {gbp(orig)}"], d=2),
        P(f"Explain why finding {abs(pc)}% of £{after:,} and {'adding' if pc < 0 else 'subtracting'} it gives the wrong answer.", 1,
          [f"E1: the {abs(pc)}% is a percentage of the original amount, not of the new amount"], d=2),
    ]))

MORT = [("F-MOR-1", "Jo and Kai buy a flat for £215 000 with a 10% deposit. Their mortgage is repaid at £1 065 a month for 25 years.", 215000, 10, 1065, 25),
        ("F-MOR-2", "Lena buys a house for £340 000 with a 15% deposit. Her repayments are £1 712 a month for 30 years.", 340000, 15, 1712, 30),
        ("F-MOR-3", "Max buys a house for £182 500 with a 5% deposit, repaying £1 008 a month for 30 years.", 182500, 5, 1008, 30)]
for qid, intro, price, dep, pm, yrs in MORT:
    D = price * dep / 100
    M = price - D
    tot = pm * 12 * yrs
    add(Q(qid, "percentages-interest", title="Mortgages", intro=intro, parts=[
        P("Work out the size of the deposit and of the mortgage.", 2, [f"B1: deposit {gbp(D, 0)}", f"B1: mortgage {gbp(M, 0)}"], d=1),
        P("Work out the total cost of the mortgage repayments and the total interest paid.", 3,
          [f"M1: {pm:,} × 12 × {yrs}", f"A1: {gbp(tot, 0)}", f"A1: interest {gbp(tot - M, 0)}"], d=2),
        P("Give one reason why a buyer might choose a larger deposit.", 1, ["B1: e.g. a lower interest rate / smaller loan so less interest paid / lower monthly payments / less risk of negative equity"], d=1),
    ]))

# =========================================================================== 2.2 income, tax and budgeting
PA, BR_TOP = 12570, 50270
TAXCASES = [("T-TAX-1", "Nadia", 28400), ("T-TAX-2", "Owen", 41750), ("T-TAX-3", "Priya", 62300), ("T-TAX-4", "Quinn", 19850), ("T-TAX-5", "Rhys", 55000)]
for qid, who, sal in TAXCASES:
    basic = max(0, min(sal, BR_TOP) - PA)
    higher = max(0, sal - BR_TOP)
    tax = 0.2 * basic + 0.4 * higher
    ni = 0.08 * basic + 0.02 * higher
    net_m = (sal - tax - ni) / 12
    intro = (f"{who} earns £{sal:,} a year. Income tax: personal allowance £12 570 (no tax); 20% on income from £12 571 to £50 270; 40% above £50 270. "
             f"National Insurance: 8% on earnings from £12 571 to £50 270 and 2% above.")
    ms_tax = [f"M1: taxable at 20%: £{basic:,} (× 0.2 = {gbp(0.2 * basic)})"]
    if higher:
        ms_tax.append(f"M1: taxable at 40%: £{higher:,} (× 0.4 = {gbp(0.4 * higher)})")
    else:
        ms_tax.append("M1: recognises that none of the income is taxed at 40%")
    ms_tax.append(f"A1: income tax {gbp(tax)}")
    add(Q(qid, "tax-income", title="Income tax and National Insurance", intro=intro, parts=[
        P(f"Work out the income tax {who} pays in a year.", 3, ms_tax, d=2 if not higher else 3),
        P(f"Work out {who}’s National Insurance and take-home pay per month.", 3,
          [f"M1: NI = 0.08 × {basic:,}" + (f" + 0.02 × {higher:,}" if higher else "") + f" = {gbp(ni)}", f"M1: ({sal:,} − tax − NI) ÷ 12", f"A1: {gbp(net_m)} (follow through)"], d=3),
    ]))

TARIFFS = [("T-TRF-1", "Supplier A charges a standing charge of 53p per day plus 24.5p per kWh. Supplier B charges 39p per day plus 27.0p per kWh.", 53, 24.5, 39, 27.0, 2700),
           ("T-TRF-2", "Plan A for mobile data costs £12 a month plus £1.50 per GB over 10 GB. Plan B costs £20 a month with unlimited data.", None, None, None, None, None),
           ("T-TRF-3", "Gas tariff X: 31p per day plus 6.2p per kWh. Gas tariff Y: 18p per day plus 6.9p per kWh.", 31, 6.2, 18, 6.9, 11500),
           ("T-TRF-4", "Electricity tariff P: 60p per day plus 22.0p per kWh. Tariff Q: 45p per day plus 24.0p per kWh.", 60, 22.0, 45, 24.0, 3100)]
for qid, intro, sa, ua, sb, ub, use in TARIFFS:
    if sa is None:
        add(Q(qid, "tax-income", title="Comparing deals", intro=intro, parts=[
            P("Sam uses 14 GB a month. Which plan is cheaper for Sam, and by how much per year?", 3,
              ["M1: Plan A cost = 12 + 1.50 × (14 − 10) = £18", "M1: compares with £20 per month", "A1: Plan A, cheaper by £24 a year"], d=2),
            P("Find the monthly data use at which both plans cost the same.", 2, ["M1: 12 + 1.5(x − 10) = 20", "A1: x = 15.3 GB (accept 15⅓ GB)"], d=2),
            P("Give one reason, other than cost, why Sam might choose Plan B.", 1, ["B1: e.g. use varies from month to month / no risk of large extra charges / budgeting certainty"], d=1),
        ]))
        continue
    ca = (365 * sa + use * ua) / 100
    cb = (365 * sb + use * ub) / 100
    be = 365 * (sa - sb) / (ub - ua)
    cheaper = "A" if ca < cb else "B"
    lab = qid[-1]
    na, nb = ("A", "B") if lab in "1" else (("X", "Y") if lab == "3" else ("P", "Q"))
    add(Q(qid, "tax-income", title="Comparing energy tariffs", intro=intro, parts=[
        P(f"A household uses {use:,} kWh in a year. Work out the annual cost on each tariff.", 3,
          [f"M1: 365 × standing charge + {use:,} × unit rate for either tariff", f"A1: {na}: {gbp(ca)}", f"A1: {nb}: {gbp(cb)}"], d=2),
        P("Work out the annual usage at which the two tariffs cost the same.", 2, [f"M1: 365 × ({sa} − {sb}) = ({ub} − {ua}) × u", f"A1: {be:,.0f} kWh"], d=3),
        P("Comment on which tariff suits a household with very low usage.", 1, [f"B1: {nb} (lower standing charge) – the daily charge dominates when usage is low"], d=2),
    ]))

SLS = [("T-SL-1", "Tara", 34000, 27295, "Plan 2"), ("T-SL-2", "Umar", 29500, 25000, "Plan 5"), ("T-SL-3", "Vic", 46200, 27295, "Plan 2")]
for qid, who, sal, thr, plan in SLS:
    rep_ = 0.09 * (sal - thr)
    add(Q(qid, "tax-income", title="Student loan repayments", intro=f"{who} has a {plan} student loan: repayments are 9% of income above £{thr:,} a year. {who} earns £{sal:,}.", parts=[
        P(f"Work out {who}’s monthly student loan repayment.", 2, [f"M1: 0.09 × ({sal:,} − {thr:,})", f"A1: {gbp(rep_ / 12)} per month ({gbp(rep_)} a year)"], d=1),
        P(f"{who} gets a pay rise of £2 000. By how much do the monthly repayments rise?", 1, [f"B1: 0.09 × 2000 ÷ 12 = £15.00"], d=2),
        P("Explain why a student loan is different from a bank loan.", 1, ["E1: repayments depend on income, not the amount owed; nothing is repaid below the threshold and any balance is written off after a fixed period"], d=2),
    ]))

BUDGETS = [("T-BUD-1", "Wes takes home £1 820 a month. His fixed costs are rent £725, bills £168, travel £96 and phone £22. He wants to save 15% of his take-home pay.", 1820, [725, 168, 96, 22], 15),
           ("T-BUD-2", "Xia takes home £2 340 a month. Her fixed costs are mortgage £890, council tax £152, energy £140, car £215 and insurance £38. She wants to save 10%.", 2340, [890, 152, 140, 215, 38], 10)]
for qid, intro, net, costs, sv in BUDGETS:
    left = net - sum(costs) - net * sv / 100
    add(Q(qid, "tax-income", title="Budgeting", intro=intro, parts=[
        P("How much is left each month for food and other spending?", 3, [f"M1: fixed costs = {gbp(sum(costs), 0)}", f"M1: savings = {sv}% of {gbp(net, 0)} = {gbp(net * sv / 100)}", f"A1: {gbp(left)}"], d=1),
        P("Express the fixed costs as a percentage of take-home pay.", 2, [f"M1: {sum(costs)} ÷ {net} × 100", f"A1: {sum(costs) / net * 100:.1f}%"], d=1),
    ]))

# =========================================================================== 2.3 inflation and exchange rates
FX = [("X-FX-1", "Yara changes £750 into euros at a bureau that offers €1.162 per £1 and charges 2.5% commission on the pounds changed.", 750, 1.162, 2.5, "€", 140),
      ("X-FX-2", "Zac changes £1 200 into US dollars at &#36;1.268 per £1, with a commission of 1.8%.", 1200, 1.268, 1.8, "&#36;", 220),
      ("X-FX-3", "Ali changes £400 into Japanese yen at ¥188.4 per £1, with a fixed fee of £4 taken first.", 400, 188.4, None, "¥", 9500),
      ("X-FX-4", "Bea changes £950 into Swiss francs at CHF 1.112 per £1, with 3% commission.", 950, 1.112, 3, "CHF ", 300)]
for qid, intro, gbp_, rate, com, sym, back in FX:
    if com is None:
        got = (gbp_ - 4) * rate
        ms1 = ["M1: (400 − 4) × 188.4", f"A1: ¥{got:,.0f}"]
    else:
        got = gbp_ * (1 - com / 100) * rate
        ms1 = [f"M1: {gbp_:,} × {1 - com / 100:g} (commission removed)", f"A1: {sym}{got:,.2f}"]
    sell = round(rate * 1.06, 3)            # the rate printed in the question
    add(Q(qid, "inflation-exchange", title="Exchange rates", intro=intro, parts=[
        P("How much foreign currency does the customer receive?", 2, ms1, d=1),
        P(f"On returning, they change {sym}{back:,} back into pounds. The bureau now buys at {sym}{sell:.3f} per £1 with no commission. How many pounds do they get?", 2,
          [f"M1: {back:,} ÷ {sell:.3f}", f"A1: {gbp(back / sell)}"], d=2),
        P("Explain why changing money and changing it back loses money even if the rate does not move.", 1, ["E1: the bureau sells at one rate and buys at another (the spread) and/or charges commission"], d=1),
    ]))

CPIS = [("X-CPI-1", "A basket of goods cost £84.20 in 2020, when the price index was 100. In 2024 the index was 125.3.", 84.20, 100, 125.3, "the basket in 2024"),
        ("X-CPI-2", "A season ticket cost £1 240 in 2019 (index 108.2). The index in 2024 was 133.9.", 1240, 108.2, 133.9, "the ticket in 2024 if it had risen with inflation"),
        ("X-CPI-3", "A meal cost £32 in 2021 (index 102.4). The index in 2024 was 131.5.", 32, 102.4, 131.5, "the meal in 2024 if it had risen in line with inflation")]
for qid, intro, p0, i0, i1, what in CPIS:
    p1 = p0 * i1 / i0
    add(Q(qid, "inflation-exchange", title="Price indices", intro=intro, parts=[
        P(f"Work out the expected cost of {what}.", 2, [f"M1: {p0:,} × {i1} ÷ {i0}", f"A1: {gbp(p1)}"], d=2),
        P("Work out the percentage increase in prices over the period.", 2, [f"M1: ({i1} − {i0}) ÷ {i0} × 100", f"A1: {(i1 - i0) / i0 * 100:.1f}%"], d=2),
    ]))

REALW = [("X-REAL-1", "Cara’s salary rose from £26 000 to £27 300 in a year when inflation (CPI) was 6.7%.", 26000, 27300, 6.7),
         ("X-REAL-2", "Dev’s hourly pay rose from £11.44 to £12.21 when inflation was 4.0%.", 11.44, 12.21, 4.0),
         ("X-REAL-3", "A pension rose from £203.85 to £221.20 a week while inflation was 3.2%.", 203.85, 221.20, 3.2)]
for qid, intro, a, b, inf in REALW:
    nom = (b - a) / a * 100
    real = ((b / a) / (1 + inf / 100) - 1) * 100
    add(Q(qid, "inflation-exchange", title="Real terms", intro=intro, parts=[
        P("Work out the percentage increase in pay.", 2, [f"M1: ({b:,} − {a:,}) ÷ {a:,} × 100", f"A1: {nom:.2f}%"], d=1),
        P("Has the pay risen in real terms? Show working to support your answer.", 2,
          [f"M1: compares {nom:.2f}% with {inf}% or works out {a:,} × {1 + inf / 100:g} = {a * (1 + inf / 100):,.2f}",
           f"A1: {'yes' if real > 0 else 'no'} – real change about {real:+.1f}%"], d=2),
    ]))

# =========================================================================== 3.1 estimation
FERMI = [
    ("E-FER-1", "Estimate the number of litres of water drunk by all the students at a school of 1 200 students in one school year.",
     ["B1: sensible number of drinks / litres per student per day (e.g. 0.5–1 litre)", "B1: sensible number of school days (about 190)",
      "M1: multiplies their values with 1 200", "A1: answer consistent with their assumptions (e.g. 1 200 × 0.75 × 190 ≈ 170 000 litres)"]),
    ("E-FER-2", "Estimate how many times a typical person’s heart beats in a year.",
     ["B1: sensible heart rate (60–100 per minute)", "B1: correct minutes in a year (525 600) or equivalent", "M1: multiplies their values", "A1: about 4 × 10⁷ (accept 3 × 10⁷ to 5 × 10⁷)"]),
    ("E-FER-3", "Estimate the cost of fuel for a commuter who drives to work and back for a year.",
     ["B1: sensible one-way distance and number of working days (e.g. 15 miles, 225 days)", "B1: sensible fuel economy and price (e.g. 45 mpg, £6.50 per gallon or about £1.45 a litre)",
      "M1: total miles ÷ mpg × price per gallon (or equivalent)", "A1: answer consistent with their assumptions (typically £800–£2 000)"]),
    ("E-FER-4", "Estimate the number of pizzas sold in the UK in one week.",
     ["B1: UK population about 67–68 million", "B1: sensible fraction or rate of pizza eating (e.g. 1 in 4 people eats one a week; a pizza feeds 2)",
      "M1: combines their values correctly", "A1: answer consistent (e.g. about 8–15 million)"]),
    ("E-FER-5", "A charity plans to cover a football pitch with 1p coins. Estimate the value of the coins needed.",
     ["B1: sensible pitch size (about 100 m × 65 m)", "B1: sensible coin diameter (about 2 cm) or coins per m² (about 2 500)",
      "M1: area ÷ area per coin (or × coins per m²)", "A1: answer consistent with assumptions (about 1.6 × 10⁷ coins ≈ £160 000)"]),
    ("E-FER-6", "Estimate how many hours of TV and streaming the people in a town of 40 000 watch in a year.",
     ["B1: sensible hours per person per day (2–4)", "B1: uses 365 days", "M1: multiplies their values with 40 000", "A1: answer consistent (e.g. 40 000 × 3 × 365 ≈ 4.4 × 10⁷ hours)"]),
    ("E-FER-7", "Estimate the mass of all the paper used by a sixth form of 400 students in a year.",
     ["B1: sensible sheets per student per day (5–20)", "B1: sensible mass of a sheet (about 5 g) and school days (about 190)",
      "M1: combines their values", "A1: answer consistent (e.g. 400 × 10 × 190 × 5 g ≈ 3 800 kg)"]),
]
for qid, stem, ms in FERMI:
    add(Q(qid, "estimation", title="Fermi estimation", parts=[
        P(stem + " You must show your assumptions clearly.", 4, ms, d=3),
        P("Describe one way your estimate could be improved.", 1, ["B1: e.g. research a more accurate value for one assumption / survey real data / use a range of values"], d=1),
    ]))

BOUNDS = [("E-BND-1", "A rectangular room is 4.2 m long and 3.6 m wide, both measured to the nearest 0.1 m. Carpet costs £18.50 per m².", 4.2, 3.6, 0.05, 18.50),
          ("E-BND-2", "A garden is 12 m by 8 m, measured to the nearest metre. Turf costs £6.40 per m².", 12, 8, 0.5, 6.40),
          ("E-BND-3", "A notice board is 1.25 m by 0.85 m, measured to the nearest cm. Cork tiles cost £24 per m².", 1.25, 0.85, 0.005, 24)]
for qid, intro, a, b, h, price in BOUNDS:
    ub = (a + h) * (b + h)
    lb = (a - h) * (b - h)
    add(Q(qid, "estimation", title="Upper and lower bounds", intro=intro, parts=[
        P("Work out the upper and lower bounds of the area.", 3, [f"B1: bounds of the lengths {a - h:g} and {a + h:g}, {b - h:g} and {b + h:g}", f"M1: upper × upper or lower × lower",
                                                                  f"A1: upper {ub:.6g} m², lower {lb:.6g} m²"], d=2),
        P("Work out the maximum possible cost of covering the area.", 1, [f"B1: {ub:.6g} × {price:g} = {gbp(ub * price)} (follow through their upper bound)"], d=2),
    ]))

SPEEDS = [("E-SPD-1", "A runner covers 400 m, measured to the nearest metre, in 52.3 s, measured to the nearest 0.1 s.", 400, 0.5, 52.3, 0.05, "m/s"),
          ("E-SPD-2", "A car travels 135 km, to the nearest km, in 1.8 hours, to the nearest 0.1 hour.", 135, 0.5, 1.8, 0.05, "km/h")]
for qid, intro, d, hd, t, ht, u in SPEEDS:
    vmax = (d + hd) / (t - ht)
    add(Q(qid, "estimation", title="Bounds in calculations", intro=intro, parts=[
        P("Work out the upper bound of the average speed.", 3, [f"B1: {d + hd:g} or {t - ht:g} seen", f"M1: upper distance ÷ lower time", f"A1: {vmax:.3f} {u}"], d=3),
        P("Explain why the upper bound of the speed does not use the upper bound of the time.", 1, ["E1: dividing by a smaller number gives a larger answer, so the lower bound of the time gives the greatest speed"], d=2),
    ]))

# =========================================================================== 3.2 critical analysis
CLAIMS = [
    ("C-CLM-1", "A headline says: “Eating bacon every day raises your risk of bowel cancer by 18%.” The lifetime risk of bowel cancer is about 6 in 100.",
     6, 18, "people", 100),
    ("C-CLM-2", "A report says: “Using a phone while driving makes a crash 4 times as likely.” For a typical driver the chance of a crash on a given journey is about 1 in 50 000.",
     None, None, None, None),
    ("C-CLM-3", "An advert says: “Our toothpaste reduces tooth decay by 25%.” In a year, about 8 in 100 adults develop a new cavity.", 8, -25, "adults", 100),
    ("C-CLM-4", "A newspaper says: “Taking the drug doubles the risk of a blood clot.” The usual risk of a blood clot is 2 in 10 000 per year.", 2, 100, "people", "10 000"),
]
for qid, intro, base, rel, who, per in CLAIMS:
    if base is None:
        add(Q(qid, "critical-analysis", title="Interpreting risk", intro=intro, parts=[
            P("Work out the risk of a crash on a journey for a driver using a phone, and explain what “4 times as likely” means in absolute terms.", 3,
              ["M1: 4 × 1/50 000", "A1: 1 in 12 500 (4 in 50 000)", "E1: the absolute risk on one journey is still small, but over many journeys and many drivers the extra crashes are significant"], d=2),
            P("Give one reason why the figure “4 times” may not apply to every driver.", 1, ["B1: e.g. it is an average; depends on type of phone use (hands-free, texting), road, experience; study population may differ"], d=2),
        ]))
        continue
    new = base * (1 + rel / 100)
    add(Q(qid, "critical-analysis", title="Relative and absolute risk", intro=intro, parts=[
        P(f"Work out the new risk per {per} {who}.", 2, [f"M1: {base:g} × {1 + rel / 100:g}", f"A1: {new:.4g} in {per}"], d=2),
        P("Explain why the headline may be misleading.", 2,
          [f"E1: it gives only the relative change; the {'increase' if rel > 0 else 'reduction'} in absolute risk is only {abs(new - base):.3g} in {per}",
           "E1: without the base rate, readers cannot tell how big the risk is" + (f" – they may think the risk itself {'is' if rel > 0 else 'falls by'} {abs(rel)}{'%' if rel > 0 else ' percentage points'}" if rel != 100 else " – doubling a very small risk still leaves a very small risk")], d=2),
    ]))

SHEETS = [
    ("C-SPR-1", "A spreadsheet works out savings growth. Cell B1 holds the interest rate (3.5%), cell A4 the opening balance £1 000, and row 4 onwards each year’s balance.",
     ["B1: =A4*(1+&#36;B&#36;1) or equivalent", "B1: absolute reference to B1 (so the formula can be copied down)"], "Write a formula for cell A5 that can be copied down to give each year’s balance.",
     ["B1: £1 187.69 (= 1000 × 1.035^5)"], "What value appears in cell A9?"),
    ("C-SPR-2", "A spreadsheet records sales. Column B holds the number sold and column C the price of each item, in rows 2 to 21.",
     ["B1: =B2*C2 in D2", "B1: =SUM(D2:D21) for the total"], "Write formulae to work out the revenue for row 2 (in D2) and the total revenue for all items.",
     ["B1: if a price is entered with a £ sign or as text, the formula may give an error / the total includes all rows correctly only if every row is filled"], "Give one way the total could be wrong even if the formulae are correct."),
    ("C-SPR-3", "A spreadsheet works out VAT. Cell B2 holds a price without VAT and cell E1 the VAT rate (20%).",
     ["B1: =B2*(1+&#36;E&#36;1)", "B1: absolute reference so the rate is fixed when copied"], "Write a formula for C2 that gives the price including VAT and can be copied down.",
     ["B1: one formula changes everything – change E1 to the new rate; no other cells need editing"], "Explain the advantage of putting the VAT rate in its own cell."),
]
for qid, intro, ms1, q1, ms2, q2 in SHEETS:
    add(Q(qid, "critical-analysis", title="Spreadsheets", intro=intro, parts=[P(q1, 2, ms1, d=2), P(q2, 1, ms2, d=2)]))

CRITS = [
    ("C-ART-1", "An article claims: “Average house prices in the town rose by £20 000 last year, so every homeowner is £20 000 richer.”",
     ["B1: an average – some houses rose more, some less or fell", "B1: homeowners only gain if they sell; their mortgage is unchanged / the mean may be skewed by a few expensive sales"]),
    ("C-ART-2", "A gym advert says: “90% of members who completed our 12-week plan lost weight.”",
     ["B1: only members who completed the plan are counted – those who dropped out (perhaps because it did not work) are excluded", "B1: no information on how much weight, sample size, or a comparison group"]),
    ("C-ART-3", "A survey of 50 people outside a gym found that 70% exercise at least 3 times a week. A newspaper reports: “70% of adults exercise 3 times a week.”",
     ["B1: the sample is biased – people outside a gym are more likely to exercise", "B1: a sample of 50 is small / not representative of all adults"]),
    ("C-ART-4", "A council says: “Car crime fell from 120 to 90 incidents, a 25% fall, thanks to our new street lights.”",
     ["B1: the fall may be due to other factors (correlation is not causation) / natural variation", "B1: one year’s comparison only; no comparison with areas without new lights"]),
    ("C-ART-5", "An article states that unemployment fell from 4.2% to 3.9%, “a fall of 0.3%”.",
     ["B1: it is a fall of 0.3 percentage points", "B1: as a percentage of 4.2% it is a fall of about 7.1%"]),
]
for qid, intro, ms in CRITS:
    add(Q(qid, "critical-analysis", title="Evaluating a claim", intro=intro, parts=[
        P("Give two reasons why this claim should be treated with caution.", 2, ms, d=2),
        P("Suggest what further information would help you judge the claim.", 1, ["B1: e.g. sample size and method / data for other years or areas / the base figures / a comparison group"], d=1),
    ]))

MODELS = [("C-MOD-1", "A café models its daily profit as P = 2.4c − 180, where c is the number of customers.", 2.4, 180, "customers", 75),
          ("C-MOD-2", "A festival models its profit as P = 18t − 42 000, where t is the number of tickets sold.", 18, 42000, "tickets", 2333.33),
          ("C-MOD-3", "A taxi driver models daily profit as P = 1.6m − 95, where m is the number of miles driven.", 1.6, 95, "miles", 59.375)]
for qid, intro, a, b, unit, be in MODELS:
    add(Q(qid, "critical-analysis", title="Using a model", intro=intro, parts=[
        P(f"Work out the number of {unit} needed to break even.", 2, [f"M1: {a}x − {b:,} = 0", f"A1: {math.ceil(be):,} {unit} (must be a whole number, rounded up)"], d=2),
        P("Give two assumptions made by this model.", 2, [f"B1: every one of the {unit} adds the same amount ({a}) to profit", f"B1: costs ({b:,}) are fixed / do not change with the number of {unit} / no other costs or income"], d=2),
        P("Give one limitation of the model.", 1, ["B1: e.g. it allows any value, including impossible ones; costs rise at high volumes; capacity limits"], d=2),
    ]))
