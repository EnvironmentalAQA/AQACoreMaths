"""More practice questions: at least one more for every Core Maths topic, two more for the topics with the fewest.

Mark schemes follow AQA's Core Maths style: M1 method, A1 accuracy, B1 independent mark, E1 explanation."""
from gen.model import Q, P

QUESTIONS = []
add = QUESTIONS.append

# ---------------------------------------------------------------- 1.1 data collection
add(Q("X-DC-1", "data-collection", title="Surveying a town’s bus users", intro=
      "A town council wants to find out what residents think of a new bus timetable. A council officer stands at the main bus station "
      "from 8 am to 9 am on a Monday and asks 60 people who are waiting for buses.", parts=[
    P("Give two reasons why the results may not represent the views of all residents.", 2,
      ["B1: only people who already use the bus (at that station) are asked – non-users or people put off by the timetable are excluded",
       "B1: only one time of one day – e.g. commuters over-represented; shoppers, shift workers or weekend users missed",
       "Accept: opportunity sample / not random, so open to the officer’s choice"], d=2),
    P("The council has a list of the 8 400 households in the town. Describe how it could take a simple random sample of 200 households.", 3,
      ["B1: number the households 1 to 8 400 (or 0001–8400)", "M1: use a random number generator (calculator / spreadsheet) to choose numbers",
       "A1: ignore repeats and numbers outside the range until 200 different households are chosen"], d=2),
]))

# ---------------------------------------------------------------- 1.2 data representation
add(Q("X-DR-1", "data-representation", title="Histogram of journey times", intro=
      "The table shows the journey times to work of 120 employees.\n\n"
      "Time, $t$ minutes: $0 < t \\le 10$ (frequency 18); $10 < t \\le 20$ (frequency 36); $20 < t \\le 40$ (frequency 44); $40 < t \\le 70$ (frequency 22).", parts=[
    P("Work out the frequency density for each class.", 2,
      ["M1: frequency ÷ class width for at least two classes", "A1: 1.8, 3.6, 2.2, $0.7\\dot{3}$ (accept 0.73)"], d=2),
    P("Estimate the number of employees whose journey takes between 30 and 50 minutes.", 2,
      ["M1: $\\frac{10}{20} \\times 44$ or $\\frac{10}{30} \\times 22$ seen", "A1: $22 + 7.3 = 29$ (accept 29 or 30)"], d=3),
    P("A manager draws a bar chart of these figures with all bars the same width. Explain why this is misleading.", 1,
      ["E1: the classes have different widths, so equal-width bars make the wide 20–40 class look much more common than it really is per minute (area should show frequency)"], d=2),
]))

# ---------------------------------------------------------------- 1.3 data summary
add(Q("X-DS-1", "data-summary", title="Comparing delivery times", intro=
      "Two delivery companies recorded their delivery times in a week.\n\n"
      "Company A: mean 2.6 days, standard deviation 0.4 days. Company B: mean 2.2 days, standard deviation 1.3 days.", parts=[
    P("Compare the delivery times of the two companies.", 2,
      ["B1: Company B is quicker on average (lower mean)", "B1: Company A is more consistent / reliable (lower standard deviation)",
       "Both comments must be in context"], d=2),
    P("A shop needs parcels to arrive within 3 days. Which company should it use? Give a reason using the figures.", 2,
      ["M1: considers mean + standard deviation (or 2 sd) for each: A $2.6 + 0.4 = 3.0$; B $2.2 + 1.3 = 3.5$",
       "A1: Company A – most of its deliveries are within 3 days, while B’s large spread means many take longer"], d=3),
]))

# ---------------------------------------------------------------- 2.1 percentages and interest
add(Q("X-PI-1", "percentages-interest", title="Comparing two savings accounts", intro=
      "Asha has £6 000 to save for 3 years.\n\n"
      "Account P pays 4.2% per year compound interest.\n"
      "Account Q pays 1.05% compound interest every quarter (four times a year).", parts=[
    P("Work out the value of Asha’s savings after 3 years in Account P.", 2,
      ["M1: $6000 \\times 1.042^3$", "A1: £6 788.20 (6 788.196…)"], d=2),
    P("Work out the AER for Account Q and state which account Asha should choose.", 3,
      ["M1: $1.0105^4$ (= 1.04266…)", "A1: AER = 4.27% (accept 4.26%–4.27%)", "A1: Account Q, because its AER is higher than 4.2%"], d=3),
]))

# ---------------------------------------------------------------- 2.2 tax and income
add(Q("X-TI-1", "tax-income", title="Take-home pay", intro=
      "Leon earns £54 000 a year. Use these rates:\n\n"
      "Personal allowance £12 570. Basic rate 20% on taxable income up to £37 700. Higher rate 40% on taxable income above £37 700.", parts=[
    P("Work out Leon’s annual income tax.", 3,
      ["M1: taxable income $54\\,000 - 12\\,570 = 41\\,430$", "M1: $0.2 \\times 37\\,700 + 0.4 \\times (41\\,430 - 37\\,700)$",
       "A1: $7\\,540 + 1\\,492 = £9\\,032$"], d=3),
    P("Leon says ‘I pay 40% tax on my salary.’ Explain why he is wrong.", 1,
      ["E1: 40% is only paid on the part of taxable income above £37 700 (£3 730); his overall tax is $9\\,032 \\div 54\\,000 \\approx 16.7\\%$ of his salary"], d=2),
]))

# ---------------------------------------------------------------- 2.3 inflation and exchange
add(Q("X-IE-1", "inflation-exchange", title="Real-terms pay", intro=
      "Mia’s hourly pay rose from £11.20 to £11.65 over a year. Over the same year the consumer price index rose from 128.4 to 136.1.", parts=[
    P("Work out the percentage increase in Mia’s pay.", 2,
      ["M1: $\\frac{11.65 - 11.20}{11.20} \\times 100$", "A1: 4.0% (4.017…)"], d=2),
    P("Work out the rate of inflation and decide whether Mia’s pay has risen in real terms.", 2,
      ["M1: $\\frac{136.1 - 128.4}{128.4} \\times 100 = 6.0\\%$ (5.997…)", "A1: no – inflation (6.0%) is greater than her pay rise (4.0%), so her pay has fallen in real terms"], d=2),
]))
add(Q("X-IE-2", "inflation-exchange", title="Buying currency", intro=
      "A bureau sells euros at £1 = €1.142 and buys them back at £1 = €1.198. Ravi changes £800 into euros before a holiday. He spends €700 and changes the rest back into pounds.", parts=[
    P("How many pounds does Ravi get back?", 3,
      ["M1: $800 \\times 1.142 = €913.60$", "M1: $(913.60 - 700) \\div 1.198$", "A1: £178.30 (178.297…)"], d=2),
    P("Explain why the bureau uses two different rates.", 1,
      ["E1: the difference between the buying and selling rates is how the bureau makes a profit – customers get fewer euros per pound when buying and need more euros per pound when selling back"], d=1),
]))

# ---------------------------------------------------------------- 3.1 estimation
add(Q("X-ES-1", "estimation", title="Estimating paper use", intro=
      "A head teacher wants to estimate how many sheets of paper the school uses in a year. The school has 1 100 students.", parts=[
    P("Make an estimate, stating the assumptions you make.", 4,
      ["B1: a reasonable assumption for sheets per student per day (e.g. 5–20)", "B1: a reasonable assumption for school days (e.g. 190)",
       "M1: multiplies their assumptions consistently (e.g. $1\\,100 \\times 10 \\times 190$)", "A1: a final answer of the right order of magnitude (about $10^6$, e.g. 2 million sheets)"], d=3),
    P("State one way the estimate could be made more accurate.", 1,
      ["E1: e.g. check the number of reams bought last year / survey how many sheets a sample of classes uses in a week"], d=1),
]))

# ---------------------------------------------------------------- 3.2 critical analysis
add(Q("X-CA-1", "critical-analysis", title="A headline about cycling", intro=
      "A newspaper headline says: “Cycling to work now twice as dangerous!” The article states that cycling injuries in a city rose from 120 to 240 over five years, "
      "while the number of people cycling to work rose from 15 000 to 40 000.", parts=[
    P("Work out the injury rate per 1 000 cyclists at the start and end of the period.", 2,
      ["M1: $\\frac{120}{15\\,000} \\times 1000$ or $\\frac{240}{40\\,000} \\times 1000$", "A1: 8 per 1 000 and 6 per 1 000"], d=2),
    P("Comment on the headline.", 2,
      ["E1: the number of injuries doubled, but the number of cyclists more than doubled", "E1: the injury rate per cyclist fell (8 → 6 per 1 000), so cycling has become safer, not twice as dangerous"], d=2),
]))

# ---------------------------------------------------------------- A.1 normal distribution
add(Q("X-ND-1", "normal-distribution", title="Bags of flour", intro=
      "The mass of flour in a bag is modelled by $X \\sim N(1005, 4^2)$ grams. Bags labelled 1 kg must contain at least 1 000 g.", parts=[
    P("Find the probability that a bag contains less than 1 000 g.", 2,
      ["M1: $P(X < 1000)$ with $\\mu = 1005$, $\\sigma = 4$ (or $Z = -1.25$)", "A1: 0.106 (0.1056…)"], d=2),
    P("The company wants no more than 1% of bags under 1 000 g. Find the smallest mean it should set, keeping $\\sigma = 4$.", 3,
      ["M1: inverse normal for 0.01 gives $z = -2.326$", "M1: $\\frac{1000 - \\mu}{4} = -2.326$", "A1: $\\mu = 1009.3$ g (1009.30…)"], d=4),
]))

# ---------------------------------------------------------------- A.2 confidence intervals (thin topic: two questions)
add(Q("X-CI-1", "confidence-intervals", title="Battery life", intro=
      "A manufacturer claims its batteries last 40 hours on average. A sample of 50 batteries has mean life 38.6 hours. "
      "The standard deviation of battery life is known to be 4.5 hours.", parts=[
    P("Find a 95% confidence interval for the mean battery life.", 3,
      ["M1: standard error $4.5 \\div \\sqrt{50} = 0.6364$", "M1: $38.6 \\pm 1.96 \\times 0.6364$", "A1: (37.35, 39.85) hours"], d=3),
    P("Comment on the manufacturer’s claim.", 1,
      ["E1: 40 lies above (outside) the interval, so there is evidence that the mean life is less than 40 hours – the claim may be too high"], d=2),
]))
add(Q("X-CI-2", "confidence-intervals", title="Choosing a sample size", intro=
      "A researcher estimates the mean time students spend on homework each week. The standard deviation is 3.2 hours. "
      "A 95% confidence interval from a sample of 64 students is (9.42, 10.98) hours.", parts=[
    P("Find the sample mean.", 1, ["B1: $\\frac{9.42 + 10.98}{2} = 10.2$ hours"], d=1),
    P("Show that the width of the interval is about 1.57 hours.", 2,
      ["M1: $2 \\times 1.96 \\times \\frac{3.2}{\\sqrt{64}}$", "A1: $= 1.568 \\approx 1.57$"], d=2),
    P("How many students would be needed to halve the width of the interval? Explain your answer.", 2,
      ["B1: 256 students", "E1: width is proportional to $\\frac{1}{\\sqrt{n}}$, so halving the width needs four times the sample size"], d=3),
]))

# ---------------------------------------------------------------- A.3 correlation and regression
add(Q("X-CR-1", "correlation-regression", title="Temperature and sales", intro=
      "A café records the daily maximum temperature, $x$ °C, and the number of cold drinks sold, $y$, on 12 days. Temperatures ranged from 14 °C to 29 °C. "
      "The regression line of $y$ on $x$ is $y = 6.8x - 52$ and the product moment correlation coefficient is 0.91.", parts=[
    P("Describe the correlation in context.", 1, ["B1: strong positive correlation – on hotter days more cold drinks tend to be sold"], d=1),
    P("Interpret the value 6.8 in context.", 1, ["E1: for each extra 1 °C, about 6.8 more cold drinks are sold (on average)"], d=2),
    P("Use the line to predict sales when the temperature is 22 °C and when it is 5 °C. Comment on the reliability of each.", 3,
      ["A1: $6.8 \\times 22 - 52 = 97.6$ (about 98 drinks)", "A1: $6.8 \\times 5 - 52 = -18$",
       "E1: 22 °C is interpolation with strong correlation, so reliable; 5 °C is extrapolation outside 14–29 °C and gives an impossible negative value, so unreliable"], d=3),
]))

# ---------------------------------------------------------------- B.1 critical path (thin topic: two questions)
add(Q("X-CP-1", "critical-path", title="Fitting a kitchen", intro=
      "The table shows the activities in fitting a kitchen.\n\n"
      "A remove old units (2 days, no predecessor); B rewire (3 days, after A); C re-plumb (2 days, after A); D plaster walls (2 days, after B and C); "
      "E fit units (3 days, after D); F tile (2 days, after E); G paint ceiling (1 day, after D).", parts=[
    P("Find the earliest start time of each activity and the minimum completion time.", 3,
      ["M1: forward pass with A 0; B 2; C 2; D 5 (max of 5 and 4)", "A1: E 7; G 7; F 10", "A1: minimum completion time 12 days"], d=3),
    P("State the critical path.", 1, ["B1: A – B – D – E – F"], d=2),
    P("Find the float of activity C and of activity G.", 2, ["B1: C: $5 - 2 - 2 = 1$ day", "B1: G: $12 - 7 - 1 = 4$ days"], d=3),
]))
add(Q("X-CP-2", "critical-path", title="Delays and resources", intro=
      "In a project, activity K has earliest start 4 days, latest finish 13 days and duration 6 days. Activity L is critical and lasts 5 days.", parts=[
    P("Find the float of activity K.", 1, ["B1: $13 - 4 - 6 = 3$ days"], d=2),
    P("Activity K is delayed by 4 days and activity L by 1 day. Explain the effect of each delay on the project completion time.", 2,
      ["E1: K is delayed by 1 day more than its float, so (if nothing else changes) the project is delayed by 1 day",
       "E1: L is critical, so its 1-day delay delays the project by 1 day"], d=4),
]))

# ---------------------------------------------------------------- B.2 probability and expected value
add(Q("X-PE-1", "probability-expected", title="A screening test", intro=
      "1 in 200 people have a certain condition. A test correctly gives a positive result for 98% of people with the condition, "
      "and gives a false positive for 3% of people without it. Consider 20 000 people.", parts=[
    P("Work out how many people would test positive.", 3,
      ["M1: 100 have the condition, 19 900 do not", "M1: $0.98 \\times 100 = 98$ and $0.03 \\times 19\\,900 = 597$", "A1: 695 test positive"], d=3),
    P("Find the probability that a person who tests positive has the condition, and comment.", 2,
      ["A1: $\\frac{98}{695} = 0.141$", "E1: only about 14% of positives have the condition, so a positive result should be followed by further tests"], d=3),
]))

# ---------------------------------------------------------------- B.3 cost-benefit and risk (thin topic: two questions)
add(Q("X-CB-1", "cost-benefit-risk", title="A solar panel decision", intro=
      "A family is deciding whether to install solar panels costing £7 200. They expect to save £540 a year on electricity bills "
      "and to earn £110 a year selling electricity back to the grid. The panels are expected to last 20 years.", parts=[
    P("Work out how many years it takes for the panels to pay for themselves.", 2,
      ["M1: $7200 \\div (540 + 110)$", "A1: 11.1 years (so 12 years to fully pay back)"], d=2),
    P("Work out the net financial benefit over 20 years.", 1, ["A1: $650 \\times 20 - 7200 = £5\\,800$"], d=2),
    P("Give one non-financial benefit and one risk the family should consider.", 2,
      ["B1: benefit, e.g. lower carbon emissions / less reliance on energy prices", "B1: risk, e.g. electricity prices or export rates could fall / panels may need repair / they may move house before payback"], d=2),
]))
add(Q("X-CB-2", "cost-benefit-risk", title="Reporting risk", intro=
      "A study finds that a medicine increases the risk of a side effect from 4 in 10 000 people to 6 in 10 000 people. A headline reads “Medicine raises risk by 50%”.", parts=[
    P("Show that the relative risk increase is 50%.", 1, ["B1: $\\frac{6 - 4}{4} \\times 100 = 50\\%$"], d=1),
    P("Work out the absolute increase in risk and explain why the headline may worry people unnecessarily.", 2,
      ["B1: absolute increase = 2 in 10 000 (0.02%)", "E1: the headline gives only the relative change; the side effect is still very rare, affecting 2 extra people in every 10 000"], d=2),
]))

# ---------------------------------------------------------------- C.1 graphs of functions
add(Q("X-GF-1", "graphs-functions", title="Population model", intro=
      "The number of bacteria in a sample is modelled by $N = 400 \\times 1.15^t$, where $t$ is the time in hours.", parts=[
    P("Interpret the numbers 400 and 1.15 in context.", 2,
      ["B1: 400 is the number of bacteria at the start ($t = 0$)", "B1: the number increases by 15% each hour"], d=2),
    P("Find the number of bacteria after 6 hours.", 2, ["M1: $400 \\times 1.15^6$", "A1: 925 (925.2…)"], d=2),
    P("Give one reason why this model will not be suitable for large values of $t$.", 1,
      ["E1: growth cannot continue forever – food / space will run out, so the population will level off"], d=2),
]))

# ---------------------------------------------------------------- C.2 gradients and rates
add(Q("X-GR-1", "gradients-rates", title="Filling a tank", intro=
      "Water flows into a tank. The volume after $t$ minutes is shown by these readings:\n\n"
      "$t$ = 0, 2, 4, 6, 8 minutes; volume = 0, 30, 80, 150, 240 litres.", parts=[
    P("Find the average rate of flow over the 8 minutes.", 2, ["M1: $\\frac{240 - 0}{8 - 0}$", "A1: 30 litres per minute"], d=1),
    P("A tangent drawn to the curve at $t = 4$ passes through (2, 40) and (6, 120). Estimate the rate of flow at $t = 4$ minutes.", 2,
      ["M1: $\\frac{120 - 40}{6 - 2}$", "A1: 20 litres per minute"], d=2),
    P("Explain what the shape of the graph tells you about the rate of flow.", 1,
      ["E1: the graph gets steeper, so the rate of flow is increasing over time"], d=2),
]))

# ---------------------------------------------------------------- C.3 area under a graph (thin topic: two questions)
add(Q("X-AU-1", "area-under-graph", title="Distance from a velocity–time graph", intro=
      "A cyclist accelerates uniformly from rest to 8 m/s in 10 seconds, travels at 8 m/s for 30 seconds, then slows uniformly to rest in 6 seconds.", parts=[
    P("Work out the total distance travelled.", 3,
      ["M1: area of one region correct, e.g. $\\frac{1}{2} \\times 10 \\times 8 = 40$", "M1: $40 + 8 \\times 30 + \\frac{1}{2} \\times 6 \\times 8$",
       "A1: $40 + 240 + 24 = 304$ m"], d=2),
    P("Work out the cyclist’s average speed for the whole journey.", 1, ["A1: $304 \\div 46 = 6.6$ m/s (6.608…)"], d=2),
]))
add(Q("X-AU-2", "area-under-graph", title="Trapezium rule for rainfall", intro=
      "The rate of rainfall, in mm per hour, was recorded every 2 hours during a storm:\n\n"
      "$t$ = 0, 2, 4, 6, 8 hours; rate = 0, 6, 9, 5, 2 mm per hour.", parts=[
    P("Use the trapezium rule with 4 strips to estimate the total rainfall.", 3,
      ["B1: $h = 2$", "M1: $\\frac{2}{2}[0 + 2(6 + 9 + 5) + 2]$", "A1: 42 mm"], d=3),
    P("Explain what the area under the graph represents and why your answer is only an estimate.", 2,
      ["E1: rate (mm per hour) × time (hours) = total rainfall in mm", "E1: the rate between readings is assumed to change in straight lines; the real curve may be above or below"], d=2),
]))
