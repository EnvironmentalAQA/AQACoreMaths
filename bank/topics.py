"""AQA Level 3 Certificate in Mathematical Studies (Core Maths, 1350) topic tree, from the specification.

Papers: 1350/1 (Paper 1) assesses the compulsory content; 1350/2A, 2B and 2C (Paper 2) assess the compulsory content and one option:
2A Statistical techniques, 2B Critical path and risk analysis, 2C Graphical techniques.  Each paper is 60 marks in 1 hour 30 minutes and
comes with preliminary material (articles and data) released before the exam.

`kw` are (regex, weight) pairs used only to sort the real AQA questions into topics (gen/pastidx.py).
"""

SECTIONS = [
    {"n": 1, "name": "Analysis of data", "short": "Data", "papers": (1, 2)},
    {"n": 2, "name": "Maths for personal finance", "short": "Finance", "papers": (1, 2)},
    {"n": 3, "name": "Estimation and critical analysis", "short": "Estimation", "papers": (1, 2)},
    {"n": 4, "name": "Option 2A: Statistical techniques", "short": "Statistics", "papers": (2,), "option": "A"},
    {"n": 5, "name": "Option 2B: Critical path and risk analysis", "short": "Critical path", "papers": (2,), "option": "B"},
    {"n": 6, "name": "Option 2C: Graphical techniques", "short": "Graphs", "papers": (2,), "option": "C"},
]
MODULES = SECTIONS
OPTIONS = {"A": 4, "B": 5, "C": 6}
OPTION_NAME = {"A": "Statistical techniques", "B": "Critical path and risk analysis", "C": "Graphical techniques"}
COMPULSORY = (1, 2, 3)

PAPERS = {
    1: {"code": "1350/1", "name": "Paper 1", "long": "Compulsory content", "marks": 60, "time": "1 hour 30 minutes", "minutes": 90,
        "sections": (1, 2, 3), "layout": "About 8–10 questions on the compulsory content, several using the preliminary material."},
    2: {"code": "1350/2", "name": "Paper 2", "long": "Compulsory content and one option (2A, 2B or 2C)", "marks": 60, "time": "1 hour 30 minutes", "minutes": 90,
        "sections": (1, 2, 3, 4, 5, 6), "layout": "About 6–9 questions: the option's techniques applied to contexts, with compulsory content throughout."},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]
REQUIRED_PRACTICALS = []

# (code, slug, name, section, summary, keywords)
_T = [
    # ------------------------------------------------------------------ compulsory: data
    ("1.1", "data-collection", "Data, sampling and bias", 1,
     "Types of data (qualitative, quantitative, discrete, continuous, primary, secondary); populations and samples; sampling methods (random, "
     "systematic, stratified, quota, opportunity, cluster); bias; designing questionnaires and surveys.",
     [(r"\bsampl|\bsurvey|questionnaire|\bbias|qualitative|quantitative|discrete|continuous data|primary data|secondary data|population|stratified|systematic|\bquota\b|opportunity sample|cluster sample", 6)]),
    ("1.2", "data-representation", "Representing data", 1,
     "Bar charts, pie charts, line graphs, scatter diagrams, histograms (frequency density), cumulative frequency graphs, box plots, stem-and-leaf "
     "diagrams; choosing and criticising representations; misleading graphs.",
     [(r"\bchart|histogram|frequency density|cumulative frequency|box (plot|and whisker)|stem.and.leaf|\bgraph\b|diagram|misleading|\bkey\b|\baxis\b|\baxes\b|scale", 4)]),
    ("1.3", "data-summary", "Averages, spread and comparing data", 1,
     "Mean, median, mode (including from grouped frequency tables); range, interquartile range, standard deviation; outliers (1.5 × IQR, mean ± 2 or 3 "
     "standard deviations); comparing distributions in context; percentiles.",
     [(r"\bmean\b|\bmedian\b|\bmode\b|\baverage|interquartile|\biqr\b|standard deviation|\brange\b|outlier|quartile|percentile|compare the distribution|grouped frequency|estimate of the mean|\bspread\b|consistent", 5)]),
    # ------------------------------------------------------------------ compulsory: finance
    ("2.1", "percentages-interest", "Percentages, interest and borrowing", 2,
     "Percentage change, reverse percentages and multipliers; simple and compound interest; AER and APR; savings, loans, credit cards, mortgages and "
     "repayments; depreciation and appreciation; using spreadsheets for finance calculations.",
     [(r"interest|\baer\b|\bapr\b|compound|savings?|\bloan|mortgage|credit card|repay|borrow|depreciat|apprecia|percentage (increase|decrease|change)|invest", 6)]),
    ("2.2", "tax-income", "Income, tax and budgeting", 2,
     "Gross and net pay; income tax bands and personal allowance; National Insurance; student loan repayments; pensions; VAT; household budgets; "
     "payslips; comparing deals and tariffs.",
     [(r"income tax|tax(able)? (band|rate|allowance)|personal allowance|national insurance|student loan|salary|\bwage|gross|net pay|take.home|\bvat\b|pension|budget|payslip|tariff|bills?\b", 6)]),
    ("2.3", "inflation-exchange", "Inflation and exchange rates", 2,
     "Inflation measures (CPI, RPI), index numbers and real terms; exchange rates and currency conversion with commission; comparing prices "
     "abroad; buying and selling rates.",
     [(r"inflation|\bcpi\b|\brpi\b|index number|real terms|exchange rate|currenc|commission|euro|dollar|\bpounds? sterling|convert", 7)]),
    # ------------------------------------------------------------------ compulsory: estimation and analysis
    ("3.1", "estimation", "Estimation (Fermi problems) and accuracy", 3,
     "Fermi estimation – breaking a problem into estimable parts and stating assumptions; rounding, significant figures and standard form; upper and "
     "lower bounds; checking the reasonableness of answers; percentage error.",
     [(r"\bestimat|fermi|assumption|rounded|significant figure|standard form|upper bound|lower bound|order of magnitude|approximat|percentage error|reasonable", 5)]),
    ("3.2", "critical-analysis", "Critical analysis of data and models", 3,
     "Critically analysing articles, claims and statistics in the media and the preliminary material; validity of conclusions; modelling and its "
     "assumptions; spreadsheet formulae and tabular data; comparing information to make decisions; risk communicated in the news.",
     [(r"preliminary material|article|\bclaim|valid|conclusion|justify|\bmodel\b|spreadsheet|formula|\bcell\b|newspaper|headline|evidence|critic|comment on|suggest", 4)]),
    # ------------------------------------------------------------------ option 2A
    ("A.1", "normal-distribution", "The normal distribution", 4,
     "Properties of the normal distribution; using a calculator for probabilities; 68–95–99.7 rule; standardising; inverse normal; checking whether "
     "data could be normally distributed; using it to model real data.",
     [(r"normal(ly)? distribut|bell.shaped|\bn\(|standardi|inverse normal|z.value|\bz\b", 9)]),
    ("A.2", "confidence-intervals", "Estimating the mean: confidence intervals", 4,
     "Point estimates; standard error of the mean; confidence intervals for the mean of a normal population (known σ, or large samples); 90%, 95%, "
     "99% intervals; interpreting intervals and testing claims.",
     [(r"confidence interval|standard error|90 ?%|95 ?%|99 ?%|\bμ\b|population mean|point estimate", 9)]),
    ("A.3", "correlation-regression", "Correlation and regression", 4,
     "Scatter diagrams; types and strength of correlation; product moment correlation coefficient (calculator); correlation and causation; "
     "least squares regression line y = a + bx; interpreting gradient and intercept; interpolation and extrapolation; outliers in bivariate data.",
     [(r"correlation|regression|scatter|\bpmcc\b|line of best fit|least squares|causation|extrapolat|interpolat|explanatory|response variable", 9)]),
    # ------------------------------------------------------------------ option 2B
    ("B.1", "critical-path", "Critical path analysis", 5,
     "Activity networks (activity on node and on arc); precedence tables; earliest start and latest finish times; critical activities and the critical "
     "path; float; Gantt (cascade) charts; resource histograms and levelling; minimum completion time; crashing.",
     [(r"critical path|activity network|precedence|earliest start|latest finish|\bfloat\b|gantt|cascade|resource histogram|critical activit|duration|project", 9)]),
    ("B.2", "probability-expected", "Probability and expected value", 5,
     "Probability, mutually exclusive and independent events; tree diagrams and conditional probability; two-way tables and Venn diagrams; relative "
     "frequency; expected value; decision trees; screening tests and false positives.",
     [(r"probabilit|tree diagram|expected (value|gain|cost|number)|decision tree|venn|two.way table|relative frequency|false positive|independent|mutually exclusive|odds|insurance", 8)]),
    ("B.3", "cost-benefit-risk", "Cost–benefit analysis and risk", 5,
     "Identifying costs and benefits (financial and non-financial); net benefit; cost–benefit decisions; risk = likelihood × impact; risk matrices; "
     "communicating risk (absolute and relative risk); insurance and extended warranties.",
     [(r"cost.benefit|\bbenefits?\b|\brisk\b|relative risk|absolute risk|risk matrix|likelihood|impact|warrant|net benefit", 7)]),
    # ------------------------------------------------------------------ option 2C
    ("C.1", "graphs-functions", "Graphs of functions and models", 6,
     "Linear, quadratic, cubic, reciprocal and exponential graphs; y = mx + c; plotting from tables; solving equations graphically; fitting models to "
     "data (linear and exponential); exponential growth and decay; interpreting parameters in context.",
     [(r"exponential|quadratic|reciprocal|\bcubic|y ?= ?|plot the graph|sketch|equation of the line|growth|decay|half.life|model", 7)]),
    ("C.2", "gradients-rates", "Gradients and rates of change", 6,
     "Gradient of a straight line; gradient of a curve from a tangent; rates of change in context (speed, rate of flow, rate of growth); "
     "distance–time and velocity–time graphs; average and instantaneous rates.",
     [(r"gradient|rate of change|tangent|\bspeed|velocity|accelerat|distance.time|per (hour|second|minute|year)|instantaneous", 8)]),
    ("C.3", "area-under-graph", "Area under a graph", 6,
     "Area under a graph by counting squares, triangles and trapezia; the trapezium rule; interpreting area (distance from a velocity–time graph, "
     "total quantity from a rate graph); over- and under-estimates.",
     [(r"area under|trapezium rule|trapezi|strips?\b|total distance|underestimate|overestimate", 9)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    s = next(x for x in SECTIONS if x["n"] == sec)
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": s["name"], "summary": summary, "kw": kw, "papers": s["papers"],
                   "order": i, "option": s.get("option"), "group": None, "rps": []})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
HEADING = {}
