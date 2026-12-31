"""Practice questions on the Paper 2 options: 2A Statistical techniques, 2B Critical path and risk analysis, 2C Graphical techniques.
All answers are computed from the question's numbers (statistics.NormalDist for the normal distribution)."""
import math
from statistics import NormalDist, mean as smean
from gen.model import Q, P, T


def gbp(x, dp=2):
    return ("−£" if x < 0 else "£") + f"{abs(x):,.{dp}f}"


def qty(s, unit):
    """a formatted number with its unit: £12.07 but 44.6 minutes"""
    return f"£{s}" if unit.startswith("£") else f"{s} {unit}"


def weeks(n, unit):
    return f"{n} {unit[:-1] if n == 1 else unit}"


QUESTIONS = []
add = QUESTIONS.append
Z = {90: 1.6449, 95: 1.9600, 99: 2.5758}

# =========================================================================== 2A.1 normal distribution
NORMS = [
    ("N-NRM-1", "The masses of loaves from a bakery are normally distributed with mean 812 g and standard deviation 14 g.", 812, 14, "g", 800, (790, 830), 0.05, "loaves", 600, "lightest"),
    ("N-NRM-2", "The times taken to complete a 10 km fun run are normally distributed with mean 58 minutes and standard deviation 9 minutes.", 58, 9, "minutes", 45, (50, 70), 0.10, "runners", 1200, "fastest"),
    ("N-NRM-3", "The lifetimes of a brand of light bulb are normally distributed with mean 1 250 hours and standard deviation 120 hours.", 1250, 120, "hours", 1000, (1100, 1400), 0.02, "bulbs", 5000, "shortest-lived"),
    ("N-NRM-4", "The heights of adult women in a country are normally distributed with mean 163.5 cm and standard deviation 6.8 cm.", 163.5, 6.8, "cm", 155, (160, 175), 0.05, "women", 2000, "shortest"),
    ("N-NRM-5", "The daily volumes of milk from a herd of cows are normally distributed with mean 27.4 litres and standard deviation 4.2 litres.", 27.4, 4.2, "litres", 20, (25, 32), 0.15, "cows", 180, "lowest-yielding"),
    ("N-NRM-6", "Scores on an aptitude test are normally distributed with mean 100 and standard deviation 15.", 100, 15, "points", 85, (90, 120), 0.10, "candidates", 450, "lowest-scoring"),
    ("N-NRM-7", "The lengths of bolts made by a machine are normally distributed with mean 50.0 mm and standard deviation 0.4 mm.", 50.0, 0.4, "mm", 49.3, (49.5, 50.5), 0.01, "bolts", 10000, "shortest"),
]
for qid, intro, mu, sd, u, a, (lo, hi), p, who, n, low_word in NORMS:
    D = NormalDist(mu, sd)
    pa = D.cdf(a)
    pab = D.cdf(hi) - D.cdf(lo)
    x = D.inv_cdf(p)
    add(Q(qid, "normal-distribution", title="The normal distribution", intro=intro, parts=[
        P(f"Find the probability that a randomly chosen value is less than {a:g} {u}.", 2, [f"M1: P(X < {a:g}) with X ~ N({mu:g}, {sd:g}²) – calculator or z = {(a - mu) / sd:.3f}", f"A1: {pa:.4f}"], d=2),
        P(f"Find the probability that a value is between {lo:g} and {hi:g} {u}.", 2, [f"M1: P({lo:g} < X < {hi:g})", f"A1: {pab:.4f}"], d=2),
        P(f"Out of {n:,} {who}, how many would you expect to be between {lo:g} and {hi:g} {u}?", 1, [f"B1: {n * pab:.0f} (follow through their probability)"], d=1),
        P(f"Find the value below which the {low_word} {p * 100:g}% lie.", 2, [f"M1: inverse normal with area {p:g} (z = {NormalDist().inv_cdf(p):.3f})", f"A1: {x:.4g} {u}"], d=3),
    ]))

CHECKS = [("N-CHK-1", "A sample of 40 exam marks has mean 61, median 63, standard deviation 12, minimum 18 and maximum 96.", 61, 12, 18, 96, "marks", True),
          ("N-CHK-2", "The waiting times at a doctor’s surgery have mean 14 minutes, standard deviation 11 minutes and minimum 0 minutes.", 14, 11, 0, 55, "minutes", False),
          ("N-CHK-3", "The masses of 100 eggs have mean 61.8 g, median 61.6 g and standard deviation 3.1 g; the lightest is 53.0 g and the heaviest 70.9 g.", 61.8, 3.1, 53.0, 70.9, "g", True)]
for qid, intro, mu, sd, mn, mx, u, ok in CHECKS:
    add(Q(qid, "normal-distribution", title="Is a normal model suitable?", intro=intro, parts=[
        P("Use the information to decide whether a normal distribution is a suitable model. Give two reasons.", 3,
          [f"M1: works out μ − 3σ = {mu - 3 * sd:.4g} and μ + 3σ = {mu + 3 * sd:.4g} (or μ ± 2σ)",
           f"E1: {'nearly all the data lie within 3 standard deviations of the mean' if ok else 'μ − σ is close to 0 – the data cannot be negative, so the distribution is skewed (positive skew)'}",
           f"E1: {'mean and median are close, suggesting a symmetrical distribution – a normal model is reasonable' if ok else 'a normal model would give a significant probability of impossible negative values – it is not suitable'}"], d=3),
    ]))

# =========================================================================== 2A.2 confidence intervals
CIS = [
    ("N-CI-1", "A random sample of 50 bags of crisps has mean mass 25.6 g. The masses are known to have standard deviation 1.8 g.", 50, 25.6, 1.8, 95, "g", 25.0, "the mean mass is at least 25 g"),
    ("N-CI-2", "A random sample of 36 commuters has mean journey time 42.3 minutes. Assume the standard deviation is 8.4 minutes.", 36, 42.3, 8.4, 90, "minutes", 45, "the mean journey time is 45 minutes"),
    ("N-CI-3", "A random sample of 80 households used a mean of 9.62 kWh of electricity a day, with standard deviation 3.1 kWh.", 80, 9.62, 3.1, 99, "kWh", 8.5, "the mean daily use is 8.5 kWh"),
    ("N-CI-4", "A random sample of 64 bottles of juice has mean volume 497.8 ml; the standard deviation is 6 ml.", 64, 497.8, 6, 95, "ml", 500, "the mean volume is 500 ml"),
    ("N-CI-5", "The mean hourly pay of a random sample of 120 hospitality workers is £11.86, with standard deviation £1.40.", 120, 11.86, 1.40, 90, "£", 12.00, "the mean hourly pay is £12"),
    ("N-CI-6", "A random sample of 45 students revised for a mean of 6.4 hours a week; the standard deviation is 2.7 hours.", 45, 6.4, 2.7, 95, "hours", 7, "students revise for 7 hours a week on average"),
    ("N-CI-7", "A random sample of 200 ambulance call-outs in a rural area had mean response time 18.2 minutes; standard deviation 6.5 minutes.", 200, 18.2, 6.5, 99, "minutes", 18, "the mean response time is under 18 minutes"),
]
for qid, intro, n, xb, sd, lv, u, claim_v, claim in CIS:
    z = Z[lv]
    se = sd / math.sqrt(n)
    lo, hi = xb - z * se, xb + z * se
    inside = lo <= claim_v <= hi
    if "under" in claim or "at least" in claim:
        verdict = ("the interval lies entirely above 18, so the claim is not supported" if lo > claim_v else "the interval includes values below 18, so the claim is plausible") if "under" in claim else \
                  ("the whole interval is above 25 g, so the claim is supported" if lo > claim_v else "the interval includes values below 25 g, so the claim cannot be confirmed")
    else:
        verdict = f"{'£' if u == '£' else ''}{claim_v:g} is {'inside' if inside else 'outside'} the interval, so the claim is {'plausible / not rejected' if inside else 'not supported'}"
    add(Q(qid, "confidence-intervals", title="Confidence intervals", intro=intro, parts=[
        P(f"Construct a {lv}% confidence interval for the population mean.", 3,
          [f"B1: z = {z:.4g}", f"M1: {xb:g} ± {z:.4g} × {sd:g} ÷ √{n}", f"A1: (£{lo:.2f}, £{hi:.2f})" if u == "£" else f"A1: ({lo:.3f}, {hi:.3f}) {u}"], d=2),
        P(f"Someone claims that {claim}. Comment on this claim.", 1, [f"E1: {verdict} (follow through their interval)"], d=3),
        P("Explain why a larger sample would be useful.", 1, ["E1: it reduces the standard error (σ/√n), giving a narrower, more precise interval"], d=2),
    ]))

# =========================================================================== 2A.3 correlation and regression
DATASETS = [
    ("N-REG-1", "A café records the maximum temperature, x °C, and the number of iced drinks sold, y, on 8 days.", "x (°C)", "y (drinks)",
     [14, 17, 19, 21, 23, 25, 27, 30], [22, 31, 35, 44, 48, 55, 61, 70], 24, 40, "each extra 1 °C, about {} more iced drinks are sold"),
    ("N-REG-2", "A delivery firm records the distance, x km, and the time taken, y minutes, for 7 deliveries.", "x (km)", "y (min)",
     [3, 5, 8, 10, 12, 15, 18], [11, 16, 22, 26, 31, 36, 44], 9, 30, "each extra 1 km, the delivery takes about {} minutes longer"),
    ("N-REG-3", "A shop records the amount spent on advertising, £x hundred, and sales, £y thousand, over 8 months.", "x (£100s)", "y (£1000s)",
     [2, 3, 4, 5, 6, 7, 8, 10], [21, 24, 27, 26, 31, 34, 33, 39], 9, 20, "each extra £100 spent on advertising, sales rise by about £{} thousand"),
    ("N-REG-4", "The age, x years, and value, £y thousand, of 7 second-hand cars of one model.", "x (years)", "y (£1000s)",
     [1, 2, 3, 4, 6, 7, 9], [21.5, 19.0, 16.8, 15.1, 11.9, 10.2, 7.4], 5, 14, "each extra year of age, the value falls by about £{} thousand"),
    ("N-REG-5", "The hours of revision, x, and test score, y, of 8 students.", "x (hours)", "y (score)",
     [2, 4, 5, 6, 8, 9, 11, 12], [38, 45, 51, 49, 60, 64, 70, 72], 7, 25, "each extra hour of revision, the score rises by about {} marks"),
    ("N-REG-6", "The engine size, x litres, and fuel economy, y miles per gallon, of 7 cars.", "x (litres)", "y (mpg)",
     [1.0, 1.2, 1.4, 1.6, 2.0, 2.5, 3.0], [58, 55, 52, 49, 44, 38, 31], 1.8, 4.0, "each extra 1 litre of engine size, fuel economy falls by about {} miles per gallon"),
    ("N-REG-7", "The arm span, x cm, and height, y cm, of 8 students.", "x (cm)", "y (cm)",
     [152, 158, 163, 166, 170, 174, 179, 185], [155, 160, 162, 168, 171, 173, 181, 184], 168, 130, "each extra 1 cm of arm span, height is about {} cm greater"),
]
for qid, intro, hx, hy, xs, ys, xin, xout, grad in DATASETS:
    n = len(xs)
    mx, my = smean(xs), smean(ys)
    sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys))
    sxx = sum((a - mx) ** 2 for a in xs)
    syy = sum((b - my) ** 2 for b in ys)
    r = sxy / math.sqrt(sxx * syy)
    b = sxy / sxx
    a = my - b * mx
    kind = "strong positive" if r > 0.8 else "strong negative" if r < -0.8 else "moderate positive" if r > 0 else "moderate negative"
    add(Q(qid, "correlation-regression", title="Correlation and regression", intro=intro, figs=[T([hx] + [str(v) for v in xs], [[hy] + [str(v) for v in ys]])], parts=[
        P("Calculate the product moment correlation coefficient and interpret it in context.", 2,
          [f"B1: r = {r:.3f} (calculator)", f"E1: {kind} correlation – as x increases, y tends to {'increase' if r > 0 else 'decrease'}"], d=2),
        P("Find the equation of the regression line of y on x, in the form y = a + bx.", 2, [f"M1: a or b correct (b = {b:.4g})", f"A1: y = {a:.4g} {'+' if b >= 0 else '−'} {abs(b):.4g}x"], d=2),
        P(f"Interpret the gradient of the regression line in context.", 1, ["E1: for " + grad.format(f"{abs(b):.3g}") + " (on average)"], d=2),
        P(f"Use your equation to estimate y when x = {xin:g}, and explain why using it for x = {xout:g} would be unreliable.", 2,
          [f"B1: {a + b * xin:.4g} (follow through their line)", f"E1: x = {xout:g} is outside the range of the data ({min(xs):g} to {max(xs):g}) – extrapolation; the relationship may not continue"], d=3),
    ]))

CAUSES = [("N-CAU-1", "A study finds a strong positive correlation (r = 0.86) between ice-cream sales and the number of sunburn cases treated in a town each week.", "hot, sunny weather increases both"),
          ("N-CAU-2", "Across 30 towns, there is a strong positive correlation between the number of fast-food outlets and the number of GP surgeries.", "population size – bigger towns have more of both"),
          ("N-CAU-3", "Data from 20 countries show a strong negative correlation between internet use per person and the birth rate.", "wealth / economic development affects both")]
for qid, intro, conf in CAUSES:
    add(Q(qid, "correlation-regression", title="Correlation and causation", intro=intro + " A journalist says one causes the other.", parts=[
        P("Explain why the journalist may be wrong.", 2, ["E1: correlation does not prove causation", f"E1: a third (confounding) variable may explain it – {conf}"], d=2),
        P("Describe how a fair investigation of cause and effect could be carried out.", 1, ["B1: a controlled experiment / compare groups that differ only in the suspected cause, with other variables kept the same"], d=3),
    ]))

# =========================================================================== 2B.1 critical path analysis
def cpa(acts):
    """acts: {name: (duration, [preds])} -> (es, lf, total float, length, critical list)."""
    order, done = [], set()
    while len(order) < len(acts):
        for k, (d, pr) in acts.items():
            if k not in done and all(p in done for p in pr):
                order.append(k)
                done.add(k)
    es = {}
    for k in order:
        es[k] = max((es[p] + acts[p][0] for p in acts[k][1]), default=0)
    length = max(es[k] + acts[k][0] for k in acts)
    lf = {}
    for k in reversed(order):
        succ = [s for s in acts if k in acts[s][1]]
        lf[k] = min((lf[s] - acts[s][0] for s in succ), default=length)
    fl = {k: lf[k] - es[k] - acts[k][0] for k in acts}
    crit = [k for k in order if fl[k] == 0]
    return es, lf, fl, length, crit


def crit_paths(acts, es, fl, length):
    """each critical path as a list of activities, start to finish"""
    def walk(k):
        nxt = [s for s in acts if k in acts[s][1] and fl[s] == 0 and es[s] == es[k] + acts[k][0]]
        return [[k] + p for s in nxt for p in walk(s)] if nxt else [[k]]
    return [p for k in acts if fl[k] == 0 and es[k] == 0 for p in walk(k)]


NETS = [
    ("K-CPA-1", "A family is renovating a kitchen. The activities, durations (days) and immediate predecessors are:",
     {"A": (2, []), "B": (3, []), "C": (4, ["A"]), "D": (2, ["A", "B"]), "E": (5, ["C"]), "F": (3, ["D"]), "G": (2, ["E", "F"])},
     {"A": "remove old units", "B": "order new units", "C": "replumb", "D": "rewire", "E": "plaster and tile", "F": "fit worktops", "G": "decorate"}),
    ("K-CPA-2", "A school is organising a concert. The activities, durations (days) and immediate predecessors are:",
     {"A": (5, []), "B": (3, []), "C": (4, ["A"]), "D": (6, ["A"]), "E": (2, ["B", "C"]), "F": (3, ["D", "E"]), "G": (1, ["F"])},
     {"A": "choose music", "B": "book hall", "C": "print tickets", "D": "rehearse", "E": "sell tickets", "F": "dress rehearsal", "G": "set up hall"}),
    ("K-CPA-3", "A company is launching an app. The activities, durations (weeks) and immediate predecessors are:",
     {"A": (3, []), "B": (2, ["A"]), "C": (6, ["A"]), "D": (4, ["B"]), "E": (3, ["B"]), "F": (2, ["C", "D"]), "G": (4, ["E"]), "H": (2, ["F", "G"])},
     {"A": "specify", "B": "design screens", "C": "build back end", "D": "build front end", "E": "write content", "F": "integrate", "G": "marketing", "H": "test and launch"}),
    ("K-CPA-4", "A builder is building a garage. The activities, durations (days) and immediate predecessors are:",
     {"A": (1, []), "B": (3, ["A"]), "C": (2, ["A"]), "D": (4, ["B"]), "E": (3, ["B", "C"]), "F": (2, ["D"]), "G": (3, ["E"]), "H": (1, ["F", "G"])},
     {"A": "clear site", "B": "foundations", "C": "deliver materials", "D": "walls", "E": "electrics", "F": "roof", "G": "door and windows", "H": "inspect"}),
    ("K-CPA-5", "A charity is running a fundraising event. The activities, durations (days) and immediate predecessors are:",
     {"A": (4, []), "B": (2, []), "C": (3, ["A"]), "D": (5, ["A", "B"]), "E": (2, ["C"]), "F": (4, ["C", "D"]), "G": (3, ["E", "F"])},
     {"A": "find venue", "B": "recruit volunteers", "C": "publicity", "D": "train volunteers", "E": "sell tickets", "F": "catering", "G": "event day"}),
    ("K-CPA-6", "A cafe is being refitted. The activities, durations (days) and immediate predecessors are:",
     {"A": (3, []), "B": (5, []), "C": (2, ["A"]), "D": (4, ["A"]), "E": (3, ["B", "C"]), "F": (2, ["D", "E"]), "G": (4, ["D"]), "H": (1, ["F", "G"])},
     {"A": "strip out", "B": "order furniture", "C": "flooring", "D": "kitchen fit", "E": "furniture fit", "F": "lighting", "G": "health inspection prep", "H": "open"}),
]
for qid, intro, acts, names in NETS:
    es, lf, fl, length, crit = cpa(acts)
    paths = [" → ".join(p) for p in crit_paths(acts, es, fl, length)]
    rows = [[k, names[k], str(d), ", ".join(pr) or "–"] for k, (d, pr) in acts.items()]
    noncrit = next(k for k in acts if fl[k] > 0)
    unit = "weeks" if "weeks" in intro else "days"
    add(Q(qid, "critical-path", title="Critical path analysis", intro=intro, figs=[T(["Activity", "Description", f"Duration ({unit})", "Preceded by"], rows)], parts=[
        P("Draw an activity network and find the earliest start time of every activity.", 3,
          ["M1: network with correct dependencies (activity on node or arc)", "M1: forward pass – earliest start = largest (earliest start + duration) over predecessors",
           "A1: " + ", ".join(f"{k} {es[k]}" for k in acts)], d=3),
        P("Find the minimum completion time and the critical path" + ("." if len(paths) == 1 else "(s)."), 2,
          [f"B1: {length} {unit}", f"B1: {paths[0]}" if len(paths) == 1 else f"B1: there are two critical paths: {' and '.join(paths)}"], d=2),
        P(f"Find the total float of activity {noncrit}, and explain what it means.", 2,
          [f"B1: {weeks(fl[noncrit], unit)} (latest finish {lf[noncrit]} − earliest start {es[noncrit]} − duration {acts[noncrit][0]})",
           f"E1: activity {noncrit} can be delayed by up to {weeks(fl[noncrit], unit)} without delaying the whole project"], d=3),
        P(f"Activity {crit[1]} is delayed by 2 {unit}. What effect does this have on the project?", 1, [f"B1: the project is delayed by 2 {unit} (to {length + 2}) because {crit[1]} is critical"], d=2),
    ]))

GANTTS = [("K-GNT-1", "A project has a critical path of 14 days. Activity P (3 days) can start on day 2 and must finish by day 9. Activity Q (4 days) must start on day 5.", 2, 9, 3),
          ("K-GNT-2", "A project has a critical path of 22 days. Activity R (5 days) has earliest start 6 and latest finish 15.", 6, 15, 5)]
for qid, intro, est, lft, d in GANTTS:
    add(Q(qid, "critical-path", title="Gantt charts and float", intro=intro, parts=[
        P("Work out the float of the first activity described and show on a Gantt (cascade) chart how it is represented.", 2,
          [f"B1: float = {lft} − {est} − {d} = {lft - est - d} days", "B1: bar of the activity’s duration from its earliest start, with the float shown as a dashed/shaded box after it"], d=2),
        P("Explain why the manager might choose to start this activity at its earliest start time.", 1, ["E1: keeps the float available in case of delays / frees resources later"], d=2),
    ]))

# =========================================================================== 2B.2 probability and expected value
SCREEN = [("K-SCR-1", "A disease affects 2% of a population. A test gives a positive result for 95% of people with the disease and for 6% of people without it.", 0.02, 0.95, 0.06, 5000),
          ("K-SCR-2", "1 in 200 people carry a gene. A screening test detects 98% of carriers but gives a false positive for 3% of non-carriers.", 0.005, 0.98, 0.03, 10000),
          ("K-SCR-3", "8% of components from a factory are faulty. An inspection machine rejects 90% of faulty components and 4% of good ones.", 0.08, 0.90, 0.04, 2500),
          ("K-SCR-4", "A virus infects 5% of people in a town. A rapid test is positive for 85% of infected people and 2% of uninfected people.", 0.05, 0.85, 0.02, 8000),
          ("K-SCR-5", "In an airport, 1% of bags contain a banned item. A scanner flags 97% of these bags and 5% of others.", 0.01, 0.97, 0.05, 20000)]
for qid, intro, prev, sens, fp, n in SCREEN:
    ppos = prev * sens + (1 - prev) * fp
    cond = prev * sens / ppos
    add(Q(qid, "probability-expected", title="Screening tests", intro=intro, parts=[
        P("Draw a tree diagram and find the probability that a randomly chosen case tests positive.", 3,
          [f"B1: tree with correct probabilities {prev:g}, {1 - prev:g}; {sens:g}, {1 - sens:.3g}; {fp:g}, {1 - fp:.3g}", f"M1: {prev:g} × {sens:g} + {1 - prev:g} × {fp:g}", f"A1: {ppos:.4f}"], d=2),
        P("Given that a case tests positive, find the probability that it really is positive.", 2, [f"M1: {prev * sens:.4f} ÷ {ppos:.4f}", f"A1: {cond:.3f}"], d=4),
        P(f"Out of {n:,} cases, how many false positives would you expect?", 1, [f"B1: {(1 - prev) * fp * n + 1e-9:.0f}"], d=2),
        P("Comment on the usefulness of the test.", 1, [f"E1: {'most' if cond < 0.5 else 'many'} positive results are false (only {cond:.0%} are true), so positives need a follow-up test; it is good at finding true cases"], d=3),
    ]))

GAMES = [("K-EV-1", "A raffle sells 500 tickets at £2. Prizes: one £250, two £50, five £10.", [(250, 1), (50, 2), (10, 5)], 500, 2),
         ("K-EV-2", "A charity game costs £1 to play. A spinner gives £5 with probability 0.1, £2 with probability 0.2 and nothing otherwise.", None, None, 1),
         ("K-EV-3", "A school fair sells 300 scratch cards at £1. There is one £50 prize, four £10 prizes and twenty £2 prizes.", [(50, 1), (10, 4), (2, 20)], 300, 1)]
for qid, intro, prizes, N, cost in GAMES:
    if prizes is None:
        ev = 5 * 0.1 + 2 * 0.2
        add(Q(qid, "probability-expected", title="Expected value", intro=intro, parts=[
            P("Work out the expected winnings per game and the expected profit per game for the charity.", 3, ["M1: 5 × 0.1 + 2 × 0.2", "A1: expected winnings £0.90", "A1: expected profit £0.10 per game"], d=2),
            P("Find the expected profit if 400 people play.", 1, ["B1: £40"], d=1),
        ]))
        continue
    tot = sum(v * k for v, k in prizes)
    ev = tot / N
    add(Q(qid, "probability-expected", title="Expected value", intro=intro, parts=[
        P("Work out the expected value of the prize won per ticket.", 2, [f"M1: total prizes {gbp(tot, 0)} ÷ {N}", f"A1: {gbp(ev)}"], d=2),
        P("Work out the expected loss per ticket for a buyer and the profit if all tickets are sold.", 2, [f"B1: {gbp(cost - ev)} per ticket", f"B1: {gbp(cost * N - tot, 0)}"], d=2),
    ]))

INSUR = [("K-INS-1", "A phone costs £720 to replace. The probability it is lost or broken beyond repair in a year is 0.08. Insurance costs £8.50 a month.", 720, 0.08, 8.50 * 12),
         ("K-INS-2", "A bike costs £950. The probability of it being stolen in a year is 0.05. Insurance costs £64 a year with a £50 excess.", 950, 0.05, 64),
         ("K-INS-3", "An extended warranty for a £499 washing machine costs £89 for 3 years. The probability of a costly fault in that time is 0.12; an average repair costs £180.", 180, 0.12, 89)]
for qid, intro, cost, p, prem in INSUR:
    ex = cost * p
    total = prem + (50 * p if "excess" in intro else 0)        # the excess is still paid if there is a claim
    add(Q(qid, "probability-expected", title="Insurance and expected cost", intro=intro, parts=[
        P("Work out the expected cost per year without insurance, and compare it with the cost of the insurance." if "3 years" not in intro else
          "Work out the expected cost of repairs without the warranty, and compare it with the cost of the warranty.", 3,
          [f"M1: {cost} × {p}", f"A1: expected cost {gbp(ex)}",
           (f"A1: insurance costs {gbp(prem)}" if total == prem else f"A1: expected cost with insurance {gbp(prem)} + {p} × £50 excess = {gbp(total)}") + f", which is {'more' if total > ex else 'less'} than the expected cost without it"], d=2),
        P("Give one reason why someone might still buy the insurance.", 1, ["E1: to avoid a large, unaffordable one-off cost – peace of mind; expected value ignores how bad the loss would be"], d=2),
    ]))

TREES = [("K-DT-1", "A festival organiser must decide whether to buy weather insurance for £4 000. If it rains (probability 0.3) they lose £20 000 without insurance; insurance pays £18 000 if it rains.", 0.3, 20000, 4000, 18000)]
for qid, intro, p, loss, prem, pay in TREES:
    ev_no = -p * loss
    ev_yes = -prem - p * (loss - pay)
    add(Q(qid, "probability-expected", title="Decision trees", intro=intro, parts=[
        P("Draw a decision tree and find the expected cost of each option.", 3, ["M1: decision tree with two options and chance nodes", f"A1: no insurance: {p} × {gbp(loss, 0)} = {gbp(-ev_no, 0)}", f"A1: insurance: {gbp(prem, 0)} + {p} × {gbp(loss - pay, 0)} = {gbp(-ev_yes, 0)}"], d=3),
        P("Which option should they choose on expected value? Give one other factor they should consider.", 2,
          [f"B1: {'no insurance' if ev_no > ev_yes else 'insurance'} (lower expected cost)", "E1: e.g. whether they could survive a £20 000 loss – attitude to risk"], d=3),
    ]))

TWOWAY = [("K-TW-1", "In a survey of 240 adults, 132 have a pet. Of the 96 people living in flats, 30 have a pet.", 240, 132, 96, 30, "live in a flat", "have a pet"),
          ("K-TW-2", "Of 400 students, 180 study a science. 150 students play a sport, and 70 study a science and play a sport.", 400, 180, 150, 70, "play a sport", "study a science")]
for qid, intro, n, a, b, ab, bdesc, adesc in TWOWAY:
    add(Q(qid, "probability-expected", title="Two-way tables and conditional probability", intro=intro, parts=[
        P("Show the information in a two-way table.", 2, ["B1: correct table structure with totals", f"B1: all entries correct ({ab}, {b - ab}, {a - ab}, {n - a - b + ab})"], d=1),
        P(f"A person is chosen at random. Find the probability that they {adesc} given that they {bdesc}.", 2, [f"M1: {ab} ÷ {b}", f"A1: {ab / b:.4g}"], d=2),
        P("Are the two events independent? Give a reason.", 1, [f"B1: {'no' if abs(ab / b - a / n) > 1e-9 else 'yes'} – P({adesc} | {bdesc}) = {ab / b:.4g}, which is not equal to P({adesc}) = {a / n:.4g}"], d=3),
    ]))

# =========================================================================== 2B.3 cost-benefit and risk
CBAS = [("K-CBA-1", "A family is considering solar panels costing £6 400. They expect to save £580 a year on electricity and earn £120 a year selling surplus energy. Maintenance is £60 a year.", 6400, 580 + 120 - 60, 20),
        ("K-CBA-2", "A council is considering LED street lights costing £2.1 million. They would save £260 000 a year in energy and £45 000 in maintenance.", 2.1e6, 305000, 10),
        ("K-CBA-3", "A café is considering a new coffee machine costing £3 800. It would increase profit by £95 a month but cost £180 a year to service.", 3800, 95 * 12 - 180, 5)]
for qid, intro, cost, net, life in CBAS:
    payback = cost / net
    tot = net * life - cost
    add(Q(qid, "cost-benefit-risk", title="Cost–benefit analysis", intro=intro, parts=[
        P("Work out the net annual benefit and the payback period.", 3, [f"B1: net annual benefit {gbp(net, 0)}", f"M1: {cost:,.0f} ÷ {net:,.0f}", f"A1: {payback:.1f} years"], d=2),
        P(f"Work out the net benefit over {life} years.", 1, [f"B1: {gbp(tot, 0)}"], d=2),
        P("Give two non-financial factors that should be considered.", 2, ["B1: e.g. environmental benefit / reduced emissions", "B1: e.g. disruption during installation / appearance / reliability / future price changes"], d=2),
    ]))

RISKM = [("K-RSK-1", "A company scores risks on a 1–5 scale for likelihood and impact. Risk score = likelihood × impact.", [("supplier failure", 3, 4), ("IT outage", 3, 3), ("fire", 1, 5), ("staff illness", 4, 2)]),
         ("K-RSK-2", "A school trip leader scores risks as likelihood (1–5) × impact (1–5).", [("coach delay", 4, 2), ("student injury", 2, 5), ("lost passport", 2, 3), ("bad weather", 3, 2)])]
for qid, intro, risks in RISKM:
    sc = [(nm, l * i) for nm, l, i in risks]
    top = max(sc, key=lambda x: x[1])
    add(Q(qid, "cost-benefit-risk", title="Risk matrices", intro=intro,
          figs=[T(["Risk", "Likelihood", "Impact"], [[nm, str(l), str(i)] for nm, l, i in risks])], parts=[
        P("Work out the risk score for each risk and state which should be dealt with first.", 2, ["B1: " + ", ".join(f"{nm} {s}" for nm, s in sc), f"B1: {top[0]} (score {top[1]})"], d=1),
        P("Suggest one way to reduce the score of that risk, saying whether it reduces likelihood or impact.", 1, ["B1: a sensible action matched to likelihood or impact"], d=2),
    ]))

# =========================================================================== 2C.1 graphs of functions and models
EXPS = [("G-EXP-1", "The number of users of a new app, N thousand, t months after launch is modelled by N = 4.5 × 1.32ᵗ.", 4.5, 1.32, 6, 100, "thousand users", "months"),
        ("G-EXP-2", "The value of a painting, £V thousand, t years after purchase is modelled by V = 12 × 1.07ᵗ.", 12, 1.07, 10, 30, "£", "years"),
        ("G-EXP-3", "The temperature difference, D °C, between a cup of tea and the room, t minutes after it is made, is modelled by D = 70 × 0.93ᵗ.", 70, 0.93, 10, 20, "°C", "minutes"),
        ("G-EXP-4", "The mass, m grams, of a radioactive sample after t days is modelled by m = 250 × 0.85ᵗ.", 250, 0.85, 5, 50, "g", "days"),
        ("G-EXP-5", "The population of a town, P thousand, t years after 2020 is modelled by P = 38 × 1.024ᵗ.", 38, 1.024, 8, 50, "thousand", "years")]
for qid, intro, A, b, t1, thr, u, tu in EXPS:
    v = A * b ** t1
    tt = math.log(thr / A) / math.log(b)
    grow = b > 1
    add(Q(qid, "graphs-functions", title="Exponential models", intro=intro, parts=[
        P(f"Interpret the numbers {A:g} and {b:g} in this model.", 2, [f"B1: {A:g} is the initial value (at t = 0)", f"B1: {b:g} means the quantity is multiplied by {b:g} each {tu[:-1]} – {'an increase' if grow else 'a decrease'} of {abs(b - 1) * 100:.3g}% per {tu[:-1]}"], d=2),
        P(f"Work out the value when t = {t1}.", 1, [f"B1: £{v:.4g} thousand" if u == "£" else f"B1: {v:.4g} {u}"], d=1),
        P(f"Find the value of t when the model first {'reaches' if grow else 'falls below'} {thr:g}.", 2,
          [f"M1: trial and improvement, graph, or logarithms: {A:g} × {b:g}ᵗ = {thr:g}", f"A1: t = {tt:.2f} ({tu}) – so during the {math.ceil(tt)}{'th' if math.ceil(tt) % 10 not in (1, 2, 3) or 10 < math.ceil(tt) % 100 < 14 else {1: 'st', 2: 'nd', 3: 'rd'}[math.ceil(tt) % 10]} {tu[:-1]}"], d=3),
        P("Give one limitation of using this model in the long term.", 1, [f"E1: {'exponential growth cannot continue for ever – limits such as market size or resources' if grow else 'the model never reaches zero / real conditions may change'}"], d=2),
    ]))

LINS = [("G-LIN-1", "A plumber charges a fixed call-out fee plus an hourly rate. A 2-hour job costs £115 and a 5-hour job costs £235.", 2, 115, 5, 235, "hours", 3.5),
        ("G-LIN-2", "A taxi fare is a fixed charge plus a rate per mile. A 4-mile trip costs £11.60 and a 10-mile trip costs £24.80.", 4, 11.60, 10, 24.80, "miles", 7),
        ("G-LIN-3", "A water tank is being filled at a constant rate. After 3 minutes it holds 142 litres; after 8 minutes it holds 302 litres.", 3, 142, 8, 302, "minutes", 12)]
for qid, intro, x1, y1, x2, y2, u, xq in LINS:
    m = (y2 - y1) / (x2 - x1)
    c = y1 - m * x1
    add(Q(qid, "graphs-functions", title="Linear models", intro=intro, parts=[
        P("Find an equation for the cost (or amount), y, in terms of x.", 3, [f"M1: gradient = ({y2:g} − {y1:g}) ÷ ({x2:g} − {x1:g})", f"A1: m = {m:.4g}", f"A1: y = {m:.4g}x + {c:.4g}"], d=2),
        P("Interpret the gradient and the intercept in context.", 2, [f"B1: gradient {m:.4g} = the rate per {u[:-1]}", f"B1: intercept {c:.4g} = the fixed amount when x = 0"], d=2),
        P(f"Use your equation to find y when x = {xq:g}.", 1, [f"B1: {m * xq + c:.4g}"], d=1),
    ]))

QUADS = [("G-QUA-1", "A company’s weekly profit, £P, from selling items at £x each is modelled by P = −20x² + 1 400x − 15 000.", -20, 1400, -15000, "£", "price", "the company breaks even (makes no profit) at these two prices, and makes a loss outside them"),
         ("G-QUA-2", "The height, h m, of a ball t seconds after being thrown is h = 1.5 + 14t − 4.9t².", -4.9, 14, 1.5, "m", "time", "the ball lands after about 2.96 s; the negative value is before the throw, so it has no meaning here"),
         ("G-QUA-3", "A farmer has 120 m of fencing to make a rectangular pen against a wall. If the side perpendicular to the wall is x m, the area is A = x(120 − 2x).", -2, 120, 0, "m²", "width", "at x = 0 or x = 60 one side of the pen has no length, so there is no area")]
for qid, intro, a, b, c, u, what, meaning in QUADS:
    xv = -b / (2 * a)
    yv = a * xv ** 2 + b * xv + c
    disc = b * b - 4 * a * c
    roots = sorted(((-b - math.sqrt(disc)) / (2 * a), (-b + math.sqrt(disc)) / (2 * a)))
    add(Q(qid, "graphs-functions", title="Quadratic models", intro=intro, parts=[
        P(f"Find the {what} that gives the maximum value, and the maximum value.", 3, [f"M1: x = −b ÷ 2a or completes the square or uses a graph", f"A1: {what} = {xv:.4g}", f"A1: maximum = {qty(f'{yv:,.4g}', u)}"], d=3),
        P("Find the values where the model equals zero, and interpret one in context.", 2, [f"B1: {roots[0] + 0.0:.3g} and {roots[1]:.3g}", f"E1: correct interpretation, e.g. {meaning}"], d=3),
    ]))

# =========================================================================== 2C.2 gradients and rates of change
TANS = [("G-TAN-1", "A graph shows the number of people, N, infected in an outbreak against time t days. A tangent to the curve at t = 10 passes through (4, 30) and (16, 210).", (4, 30), (16, 210), "people per day", 10),
        ("G-TAN-2", "A graph shows the distance, d m, travelled by a cyclist against time t s. The tangent at t = 20 passes through (10, 40) and (30, 180).", (10, 40), (30, 180), "m/s", 20),
        ("G-TAN-3", "A graph shows the value of an investment, £V, against time t years. The tangent at t = 5 passes through (0, 4 200) and (10, 7 400).", (0, 4200), (10, 7400), "£ per year", 5),
        ("G-TAN-4", "A graph shows the depth, h cm, of water in a draining bath against time t minutes. The tangent at t = 6 passes through (2, 34) and (10, 10).", (2, 34), (10, 10), "cm per minute", 6)]
for qid, intro, (xa, ya), (xb, yb), u, t0 in TANS:
    g = (yb - ya) / (xb - xa)
    add(Q(qid, "gradients-rates", title="Rates of change from a tangent", intro=intro, parts=[
        P(f"Estimate the rate of change at t = {t0}.", 2, [f"M1: ({yb:,} − {ya:,}) ÷ ({xb} − {xa})", f"A1: {qty(f'{g:.4g}'.replace('-', '−'), u) if u != '£ per year' else f'£{g:.4g} per year'}"], d=2),
        P("Explain why this is only an estimate.", 1, ["E1: the tangent is drawn by eye, so its gradient is approximate"], d=1),
        P(f"Explain the difference between this value and the average rate of change over the whole period.", 1, ["E1: the tangent gives the instantaneous rate at one moment; the average rate is the gradient of the chord between the end points"], d=2),
    ]))

SPEEDS = [("G-DT-1", "A train travels 18 km in 12 minutes, stops for 3 minutes, then travels 27 km in 15 minutes.", [(18, 12), (0, 3), (27, 15)]),
          ("G-DT-2", "A walker climbs 4.2 km in 75 minutes, rests for 20 minutes, then descends the same 4.2 km in 45 minutes.", [(4.2, 75), (0, 20), (4.2, 45)]),
          ("G-DT-3", "A delivery van travels 36 miles in 50 minutes, stops for 15 minutes, then travels 22 miles in 40 minutes.", [(36, 50), (0, 15), (22, 40)])]
for qid, intro, legs in SPEEDS:
    unit = "km" if "km" in intro else "miles"
    d = sum(l[0] for l in legs)
    t = sum(l[1] for l in legs)
    s1 = legs[0][0] / legs[0][1] * 60
    add(Q(qid, "gradients-rates", title="Distance–time graphs", intro=intro, parts=[
        P(f"Work out the speed on the first stage in {unit} per hour.", 2, [f"M1: {legs[0][0]:g} ÷ {legs[0][1]} × 60", f"A1: {s1:.4g} {unit} per hour"], d=1),
        P("Work out the average speed for the whole journey.", 2, [f"M1: {d:g} ÷ {t} × 60", f"A1: {d / t * 60:.4g} {unit} per hour"], d=2),
        P("On a distance–time graph, how would you tell which moving stage was fastest?", 1, ["E1: the steepest line (greatest gradient) shows the fastest speed"], d=1),
    ]))

ACCS = [("G-ACC-1", "A car accelerates uniformly from 0 to 24 m/s in 8 s, travels at 24 m/s for 20 s, then decelerates uniformly to rest in 6 s.", 24, 8, 20, 6),
        ("G-ACC-2", "A lift accelerates from rest to 3 m/s in 2 s, moves at 3 m/s for 9 s, then slows to rest in 3 s.", 3, 2, 9, 3)]
for qid, intro, v, t1, t2, t3 in ACCS:
    dist = 0.5 * v * t1 + v * t2 + 0.5 * v * t3
    add(Q(qid, "gradients-rates", title="Velocity–time graphs", intro=intro, parts=[
        P("Work out the acceleration in the first stage.", 1, [f"B1: {v} ÷ {t1} = {v / t1:.3g} m/s²"], d=1),
        P("Work out the total distance travelled.", 3, ["M1: area under the velocity–time graph", f"M1: ½ × {t1} × {v} + {t2} × {v} + ½ × {t3} × {v}", f"A1: {dist:g} m"], d=2),
    ]))

# =========================================================================== 2C.3 area under a graph
TRAPS = [("G-TRP-1", "The speed of a cyclist, v m/s, is recorded every 10 seconds:", [0, 10, 20, 30, 40, 50, 60], [0, 4.8, 7.6, 8.9, 9.4, 9.6, 9.7], "m", "distance travelled", "t (s)", "v (m/s)", "concave"),
         ("G-TRP-2", "The rate of flow of water into a reservoir, r m³ per hour, is measured every 2 hours:", [0, 2, 4, 6, 8, 10], [120, 165, 190, 182, 150, 110], "m³", "volume of water", "t (hours)", "r (m³/h)", "concave"),
         ("G-TRP-3", "The power used by a factory, p kW, is recorded every hour from 8 am:", [0, 1, 2, 3, 4, 5, 6], [40, 95, 130, 140, 128, 101, 60], "kWh", "energy used", "t (hours)", "p (kW)", "concave"),
         ("G-TRP-4", "The speed of a car, v m/s, is recorded every 5 seconds as it accelerates:", [0, 5, 10, 15, 20], [2, 3.5, 6.3, 11.0, 19.4], "m", "distance travelled", "t (s)", "v (m/s)", "convex"),
         ("G-TRP-5", "The rate of new sign-ups to a website, s per day, is recorded every 4 days:", [0, 4, 8, 12, 16, 20], [50, 82, 135, 220, 360, 590], "sign-ups", "total number of sign-ups", "t (days)", "s (per day)", "convex"),
         ("G-TRP-6", "The depth of a river, d m, is measured every 3 m across its width of 18 m:", [0, 3, 6, 9, 12, 15, 18], [0, 1.4, 2.3, 2.6, 2.2, 1.3, 0], "m²", "cross-sectional area", "x (m)", "d (m)", "concave")]
for qid, intro, xs, ys, u, what, hx, hy, shape in TRAPS:
    h = xs[1] - xs[0]
    area = h / 2 * (ys[0] + ys[-1] + 2 * sum(ys[1:-1]))
    under = shape == "concave"
    add(Q(qid, "area-under-graph", title="The trapezium rule", intro=intro, figs=[T([hx] + [str(x) for x in xs], [[hy] + [f"{y:g}" for y in ys]])], parts=[
        P(f"Use the trapezium rule with all the values to estimate the {what}.", 3,
          [f"B1: strip width h = {h:g}", f"M1: {h / 2:g} × [{ys[0]:g} + {ys[-1]:g} + 2({' + '.join(f'{y:g}' for y in ys[1:-1])})]", f"A1: {area:,.4g} {u}"], d=2),
        P("The curve through the points is " + ("concave (bends downwards)" if under else "convex (bends upwards)") + ". Is your answer an overestimate or an underestimate? Explain.", 2,
          [f"B1: {'underestimate' if under else 'overestimate'}", f"E1: the trapezia lie {'below' if under else 'above'} the curve"], d=3),
        P("Suggest how the estimate could be made more accurate.", 1, ["B1: use more, narrower strips (more frequent readings)"], d=1),
    ]))
