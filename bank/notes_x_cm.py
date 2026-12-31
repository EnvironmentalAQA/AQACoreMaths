"""Fuller exam-focused notes for every Core Maths topic: how to word answers for the marks, what examiners reward,
extra key terms, a worked example in mark-scheme layout and where marks are usually lost.

These extend the notes in notes_cm.py (build.py appends sections, keys, mistakes and examples to a topic's notes)."""
from gen.model import Note

N = Note
NOTES = [
    N("data-collection", [
        ("Wording answers for the marks", [
            r"‘Explain why the sample may be biased’: name the group that is over- or under-represented **and** say why (e.g. ‘only people at the gym at 7 am are asked, so shift workers are missed’). A bare ‘it is biased’ scores nothing.",
            r"‘Criticise the question’: one mark for the flaw (overlapping boxes, leading wording, no time frame, missing option) and one for its effect (‘a person who drinks 4 cups could tick two boxes’).",
            r"‘Describe how to take a random sample’: number every member of the sampling frame, generate random numbers on a calculator or spreadsheet, ignore repeats and numbers out of range, continue until the sample is complete.",
            r"For stratified samples show the method line: $\frac{\text{group}}{\text{population}} \times n$ for each group, then check the rounded numbers add up to $n$."]),
        ("What examiners look for", [
            r"Comments must be **in context**: refer to the survey in the question (members, households, students) rather than writing a general textbook point.",
            r"Distinguish the sample from the sampling frame: a perfect method applied to an incomplete list still gives a biased sample.",
            r"Primary data is collected by the person using it; secondary data was collected by someone else. Say what makes secondary data less reliable here (out of date, unknown method, different definitions)."])],
      keys=[(r"Sampling frame", r"The list of the population from which the sample is drawn"),
            (r"Bias", r"A systematic tendency for the sample to differ from the population, not just chance variation"),
            (r"Pilot survey", r"A small trial run to find unclear or badly designed questions before the main survey")],
      mistakes=[r"Describing systematic sampling without a random starting point.",
                r"Saying a larger sample ‘removes bias’ – it reduces random variation but a biased method stays biased.",
                r"Writing ‘random’ when the interviewer chooses people (quota or opportunity sampling)."],
      examples=[(r"A sports club has 120 juniors, 300 adults and 80 seniors. Choose a stratified sample of 50.",
                 [r"Total membership $= 500$.", r"Juniors: $\frac{120}{500} \times 50 = 12$ (M1 A1).", r"Adults: $\frac{300}{500} \times 50 = 30$; seniors: $\frac{80}{500} \times 50 = 8$.",
                  r"Check: $12 + 30 + 8 = 50$ (A1 for all correct with the right total)."])]),
    N("data-representation", [
        ("Wording answers for the marks", [
            r"‘Why is this graph misleading?’: point to the feature (vertical axis does not start at zero, unequal class widths drawn as equal bars, 3-D pie slices, no scale) and say what false impression it gives.",
            r"Reading from a cumulative frequency graph: draw the lines on the graph and state the value read. Examiners allow a small tolerance but only when the method is visible.",
            r"Comparing box plots: compare an average (median) **and** a spread (IQR or range), each with a sentence in context, e.g. ‘Town A’s median house price is higher, so houses are typically more expensive’."]),
        ("Choosing a representation", [
            r"Pie charts show proportions of a whole; bar charts compare frequencies; histograms are for continuous grouped data with possibly unequal widths.",
            r"Box plots are best for comparing distributions quickly; they hide the shape within each quarter and the sample size.",
            r"A scatter diagram is the only one of these that shows the relationship between two variables."])],
      keys=[(r"Frequency density", r"$\frac{\text{frequency}}{\text{class width}}$"),
            (r"Pie chart angle", r"$\frac{\text{frequency}}{\text{total}} \times 360^\circ$")],
      mistakes=[r"Plotting cumulative frequency at the midpoint instead of the upper class boundary.",
                r"Drawing histogram bar heights as frequencies when class widths are unequal.",
                r"Comparing two box plots using only the medians."],
      examples=[(r"A class from 20 to 35 minutes has frequency 18. Find the height of its histogram bar.",
                 [r"Class width $= 35 - 20 = 15$.", r"Frequency density $= 18 \div 15 = 1.2$ (M1 A1).",
                  r"So the bar is drawn to height 1.2 on the frequency density axis."])]),
    N("data-summary", [
        ("Wording answers for the marks", [
            r"Comparisons need two statements, each in context: ‘On average Team A scored more (higher mean)’ and ‘Team B was more consistent (lower standard deviation)’.",
            r"Say which average you would use and why: the median is not affected by outliers; the mean uses every value; the mode suits categorical data.",
            r"Estimated mean from a grouped table: use midpoints, show $\sum fx$ and $\sum f$, and call the answer an estimate because the exact values are unknown."]),
        ("Outliers", [
            r"Quartile rule: an outlier is below $Q_1 - 1.5 \times \text{IQR}$ or above $Q_3 + 1.5 \times \text{IQR}$. Show both fences.",
            r"Standard deviation rule: values more than 2 (or 3, if the question says so) standard deviations from the mean.",
            r"Do not remove an outlier without a reason – if it is a genuine value it should usually stay in the data."])],
      keys=[(r"Interquartile range", r"$Q_3 - Q_1$: the spread of the middle 50% of the data"),
            (r"Estimated mean", r"$\bar{x} = \frac{\sum fx}{\sum f}$ using class midpoints")],
      mistakes=[r"Dividing by the number of classes instead of the total frequency.",
                r"Using ‘range’ when the question asks for a measure not affected by extreme values.",
                r"Comparing spreads without saying what a smaller spread means in context (more consistent)."],
      examples=[(r"$Q_1 = 14$, $Q_3 = 26$. Is 47 an outlier?",
                 [r"IQR $= 26 - 14 = 12$ (B1).", r"Upper fence $= 26 + 1.5 \times 12 = 44$ (M1).",
                  r"$47 > 44$, so 47 is an outlier (A1 with comparison stated)."])]),
    N("percentages-interest", [
        ("Wording answers for the marks", [
            r"Write the multiplier: ‘increase by 3.5% → × 1.035’, ‘decrease by 12% → × 0.88’. Examiners award M1 for a correct multiplier even if later arithmetic slips.",
            r"Compound interest: $A = P \times (1 + \frac{r}{100})^n$. For monthly compounding use the monthly rate and the number of months.",
            r"When comparing accounts or loans, finish with a decision **and** the figures that support it (‘Account B, because £5 412.16 > £5 389.20’)."]),
        ("AER and APR", [
            r"AER is the annual rate that gives the same interest as the account’s actual compounding: $\text{AER} = (1 + \frac{i}{n})^n - 1$ for nominal rate $i$ paid $n$ times a year.",
            r"APR includes fees as well as interest, so it is the fair way to compare the cost of borrowing.",
            r"Reverse percentages: divide by the multiplier (a price of £84 after a 30% discount was $84 \div 0.7 = £120$)."])],
      keys=[(r"Compound interest", r"$A = P(1 + r)^n$"), (r"AER", r"$(1 + \frac{i}{n})^n - 1$"),
            (r"Depreciation", r"$V = V_0 (1 - r)^n$")],
      mistakes=[r"Using simple interest when interest is added to the balance each year.",
                r"Finding a reverse percentage by applying the percentage to the new value (84 × 1.3) instead of dividing by the multiplier.",
                r"Rounding the multiplier or intermediate balances to 2 d.p. before the end."],
      examples=[(r"£2 500 is invested at 4% compound interest for 3 years. Find the final value.",
                 [r"Multiplier $= 1.04$ (B1).", r"$2500 \times 1.04^3$ (M1).", r"$= £2\,812.16$ (A1)."])]),
    N("tax-income", [
        ("Wording answers for the marks", [
            r"Set out income tax in bands: taxable income = gross pay − personal allowance; then each band × its rate. Label each line so method marks can be given.",
            r"National Insurance is charged on earnings above a threshold (the question gives it); do not apply the income-tax personal allowance to NI.",
            r"Annual, monthly and weekly figures: convert at the start (÷ 12 or ÷ 52) and say which you are using."]),
        ("Budgets and tariffs", [
            r"Comparing tariffs: write a cost formula for each (standing charge × days + unit rate × units) and compare at the usage given, or find the break-even usage.",
            r"Budget questions want a conclusion: can the person afford it, and by how much do they have left over or fall short?",
            r"VAT at 20%: price including VAT = price × 1.2; price excluding VAT = price ÷ 1.2."])],
      keys=[(r"Net pay", r"Gross pay − income tax − National Insurance − pension − student loan"),
            (r"Taxable income", r"Gross income − personal allowance (and any tax-free pension contributions)")],
      mistakes=[r"Applying the higher rate to the whole income instead of only the part in that band.",
                r"Forgetting to convert pence per unit to pounds.",
                r"Finding VAT-exclusive prices by taking 20% off the inclusive price."],
      examples=[(r"Salary £38 000, personal allowance £12 570, basic rate 20% up to £50 270. Find the income tax.",
                 [r"Taxable income $= 38\,000 - 12\,570 = £25\,430$ (M1).", r"All in the basic band, so tax $= 0.2 \times 25\,430$ (M1).",
                  r"$= £5\,086$ (A1)."])]),
    N("inflation-exchange", [
        ("Wording answers for the marks", [
            r"Exchange rates: write the rate as a multiplier with units (£1 = €1.16) and say whether you multiply or divide before calculating.",
            r"With commission, take it off before converting (or as the question states) and show the amount left.",
            r"Index numbers: $\text{index} = \frac{\text{price}}{\text{base price}} \times 100$. A rise from 100 to 108 is an 8% increase; from 120 to 126 is 5%, not 6 points ‘per cent’."]),
        ("Real terms", [
            r"To compare money across years, adjust for inflation: real value = money value ÷ (price index ÷ 100), or multiply by the inflation factor.",
            r"A pay rise smaller than inflation is a real-terms pay cut – say so explicitly when asked to comment.",
            r"CPI and RPI measure the change in the price of a ‘basket’ of goods; they may not match an individual’s spending."])],
      keys=[(r"Index number", r"$\frac{\text{value}}{\text{base value}} \times 100$"),
            (r"Real-terms change", r"Compare % change in pay with % inflation over the same period")],
      mistakes=[r"Treating a change in index points as a percentage change when the base is not 100.",
                r"Converting the wrong way (dividing pounds by the euro rate).",
                r"Ignoring commission or the difference between buy and sell rates."],
      examples=[(r"£450 is changed to euros at £1 = €1.15 with 2% commission. How many euros?",
                 [r"Commission $= 0.02 \times 450 = £9$, leaving £441 (M1).", r"$441 \times 1.15$ (M1).", r"$= €507.15$ (A1)."])]),
    N("estimation", [
        ("Wording answers for the marks", [
            r"Fermi questions: list each assumption with a number (‘a lesson is 1 hour’, ‘30 students per class’), show the calculation chain and give a sensible final answer with units.",
            r"Examiners give marks for reasonable assumptions, a correct method linking them, and a final answer of the right order of magnitude – exact accuracy is not expected.",
            r"When asked to ‘comment on your answer’, say whether it is an over- or under-estimate and which assumption most affects it."]),
        ("Bounds and accuracy", [
            r"A value rounded to the nearest 10 lies within ±5: 340 → 335 ≤ x < 345.",
            r"Maximum of a sum: add upper bounds; maximum of a difference: upper − lower; maximum of a quotient: upper ÷ lower.",
            r"Percentage error $= \frac{\text{error}}{\text{true value}} \times 100$."])],
      keys=[(r"Fermi estimate", r"An order-of-magnitude answer built from stated assumptions"),
            (r"Upper bound", r"The largest value that would round to the given number")],
      mistakes=[r"Giving assumptions without numbers, so the calculation cannot be followed.",
                r"Over-precise answers (e.g. 2 734 912 piano tuners) to a rough estimate.",
                r"Using the upper bound of the divisor when finding the maximum quotient."],
      examples=[(r"Estimate how many litres of water a school of 1 200 uses for flushing toilets in a day.",
                 [r"Assume each person flushes 3 times a day at school (B1 assumption).", r"Assume 6 litres per flush (B1 assumption).",
                  r"$1\,200 \times 3 \times 6 = 21\,600$ litres (M1), so about 20 000 litres (A1 order of magnitude)."])]),
    N("critical-analysis", [
        ("Wording answers for the marks", [
            r"‘Is the claim justified?’: quote the figure in the article, do a calculation to test it, then conclude yes/no **with a reason**.",
            r"Criticising a conclusion: identify what the data does not show (sample size, who was asked, correlation not causation, missing comparison year).",
            r"Spreadsheet questions: write the formula exactly, starting with =, using cell references (e.g. =B4*1.2), and say which cells it is copied into."]),
        ("Using the preliminary material", [
            r"Read the article’s source, date and sample: questions often ask why these limit the conclusion.",
            r"Percentages need a base: ‘a 50% increase’ in a rare event may be a tiny change in absolute numbers.",
            r"Modelling: state the assumptions of the model and one way the real situation differs."])],
      keys=[(r"Validity", r"Whether a conclusion actually follows from the data used"),
            (r"Absolute vs relative change", r"Difference in amounts vs change as a percentage of the original")],
      mistakes=[r"Agreeing or disagreeing with a claim without any supporting calculation.",
                r"General criticisms (‘the data might be wrong’) with no link to the article.",
                r"Spreadsheet formulae without an = sign or with numbers typed in instead of cell references."],
      examples=[(r"An article claims ‘crime has doubled’: 30 offences in 2022 and 48 in 2023. Comment.",
                 [r"Increase $= 48 - 30 = 18$; $\frac{18}{30} \times 100 = 60\%$ (M1 A1).",
                  r"So crime rose by 60%, not 100% – the claim exaggerates (E1).", r"Also only two years are compared, so it may be a one-off change (E1)."])]),
    N("normal-distribution", [
        ("Wording answers for the marks", [
            r"Write the model: $X \sim N(\mu, \sigma^2)$ with numbers, then state the probability you want, e.g. $P(X > 182)$, before using the calculator.",
            r"For ‘is a normal model suitable?’ check symmetry (mean ≈ median ≈ mode), bell shape, and that about 95% of the data lies within 2 standard deviations.",
            r"Give probabilities to 3 significant figures unless told otherwise."]),
        ("Inverse normal and standardising", [
            r"$Z = \frac{X - \mu}{\sigma}$ converts to the standard normal $N(0, 1)$.",
            r"Inverse normal: give the area to the **left** of the value you need on most calculators; for ‘top 10%’ use 0.9.",
            r"The 68–95–99.7 rule gives quick checks: about 95% of values lie within $\mu \pm 2\sigma$."])],
      keys=[(r"Standardising", r"$Z = \frac{X - \mu}{\sigma}$"), (r"68–95–99.7 rule", r"Proportion within 1, 2, 3 standard deviations of the mean")],
      mistakes=[r"Entering the variance where the calculator asks for the standard deviation.",
                r"Using the right-hand tail area in an inverse normal calculation.",
                r"Giving a probability greater than 1 or a negative standard deviation without noticing."],
      examples=[(r"Heights $X \sim N(170, 8^2)$ cm. Find $P(X > 182)$.",
                 [r"$Z = \frac{182 - 170}{8} = 1.5$ (M1).", r"$P(Z > 1.5) = 1 - 0.9332$ (M1).", r"$= 0.0668$ (A1)."])]),
    N("confidence-intervals", [
        ("Wording answers for the marks", [
            r"Write the formula and substitute: $\bar{x} \pm z \times \frac{\sigma}{\sqrt{n}}$, with $z = 1.645, 1.96, 2.576$ for 90%, 95%, 99%.",
            r"Interpreting a 95% interval: ‘if many samples were taken and an interval found from each, about 95% of the intervals would contain the true mean’.",
            r"Testing a claim: if the claimed value lies outside the interval, there is evidence against it; inside means no evidence against – not proof that it is true."]),
        ("Width of an interval", [
            r"A larger sample gives a narrower interval because the standard error $\frac{\sigma}{\sqrt{n}}$ falls.",
            r"A higher confidence level gives a wider interval.",
            r"To halve the width you need four times the sample size."])],
      keys=[(r"Standard error", r"$\frac{\sigma}{\sqrt{n}}$"), (r"Confidence interval", r"$\bar{x} \pm z\frac{\sigma}{\sqrt{n}}$")],
      mistakes=[r"Using $\sigma$ instead of $\frac{\sigma}{\sqrt{n}}$.",
                r"Saying there is a 95% probability the true mean lies in this particular interval.",
                r"Concluding a claim is ‘proved’ because the value is inside the interval."],
      examples=[(r"$\bar{x} = 52.4$, $\sigma = 6$, $n = 36$. Find a 95% confidence interval.",
                 [r"Standard error $= 6 \div \sqrt{36} = 1$ (M1).", r"$52.4 \pm 1.96 \times 1$ (M1).", r"$(50.44, 54.36)$ (A1)."])]),
    N("correlation-regression", [
        ("Wording answers for the marks", [
            r"Describe correlation by direction **and** strength in context: ‘strong positive correlation – cars with bigger engines tend to use more fuel’.",
            r"Interpret the gradient with units: ‘each extra hour of revision is associated with about 4.2 more marks’. Interpret the intercept only if $x = 0$ makes sense.",
            r"Reliability of a prediction: interpolation (inside the data range) is more reliable; extrapolation is unreliable. Mention the strength of correlation too."]),
        ("Correlation and causation", [
            r"A strong correlation does not prove one variable causes the other; there may be a third factor (e.g. ice-cream sales and drownings both rise in hot weather).",
            r"Outliers can strongly change the PMCC and the regression line – say what removing one would do.",
            r"Use $y$ on $x$ regression to predict $y$ from $x$, not the other way round."])],
      keys=[(r"PMCC $r$", r"$-1 \le r \le 1$; near ±1 strong, near 0 weak or none"),
            (r"Regression line", r"$y = a + bx$; $b$ is the change in $y$ per unit increase in $x$")],
      mistakes=[r"Saying ‘positive correlation’ without describing the relationship in context.",
                r"Interpreting the intercept when $x = 0$ is impossible or far outside the data.",
                r"Claiming causation from correlation alone."],
      examples=[(r"Regression line $y = 12.5 + 4.2x$ ($x$ = hours revised, 2 to 10; $y$ = mark). Predict for 6 hours and comment.",
                 [r"$y = 12.5 + 4.2 \times 6 = 37.7$ marks (M1 A1).",
                  r"6 hours is within the data range (interpolation), so the prediction is reasonably reliable if correlation is strong (E1)."])]),
    N("critical-path", [
        ("Wording answers for the marks", [
            r"Forward pass: earliest start = largest earliest finish of the activities before it. Backward pass: latest finish = smallest latest start of the activities after it.",
            r"Critical activities have zero total float; list them in order and state the minimum completion time with units.",
            r"Float = latest finish − earliest start − duration. Show this subtraction for each activity asked about."]),
        ("Gantt charts and resources", [
            r"On a Gantt (cascade) chart draw critical activities first in a row, then non-critical activities with their float shown dotted.",
            r"Resource histograms: add the workers needed at each time; to level resources, delay activities within their float.",
            r"If an activity is delayed by more than its float, the project is delayed by the excess."])],
      keys=[(r"Total float", r"Latest finish − earliest start − duration"), (r"Critical path", r"The longest path through the network: activities with zero float")],
      mistakes=[r"Taking the smallest, not the largest, earliest finish on the forward pass.",
                r"Missing a precedence arrow or drawing precedence the wrong way round.",
                r"Saying any delay to a non-critical activity delays the project."],
      examples=[(r"Activity F: earliest start 7, latest finish 15, duration 5 days. Find its float.",
                 [r"Float $= 15 - 7 - 5$ (M1).", r"$= 3$ days (A1).", r"So F can be delayed by up to 3 days without delaying the project (E1)."])]),
    N("probability-expected", [
        ("Wording answers for the marks", [
            r"Tree diagrams: multiply along branches, add between outcomes. Write the probabilities on every branch so method marks can be given.",
            r"Expected value $= \sum (\text{value} \times \text{probability})$; give it in context (‘on average the player loses 15p per game’).",
            r"Decision trees: work backwards from the right, write the expected value at each chance node, and state the decision with its expected value."]),
        ("Screening tests", [
            r"Use a frequency tree or two-way table of, say, 10 000 people – it makes false positives easy to see.",
            r"$P(\text{has condition} \mid \text{positive}) = \frac{\text{true positives}}{\text{all positives}}$; for rare conditions this can be low even for an accurate test.",
            r"Independent events: $P(A \text{ and } B) = P(A) \times P(B)$; mutually exclusive: $P(A \text{ or } B) = P(A) + P(B)$."])],
      keys=[(r"Expected value", r"$E = \sum x \, P(x)$"), (r"Conditional probability", r"$P(A \mid B) = \frac{P(A \text{ and } B)}{P(B)}$")],
      mistakes=[r"Adding along branches instead of multiplying.",
                r"Forgetting the stake when working out expected gain.",
                r"Using $P(\text{positive} \mid \text{condition})$ when the question asks for $P(\text{condition} \mid \text{positive})$."],
      examples=[(r"A game costs £1. You win £5 with probability 0.1 and £2 with probability 0.2. Expected gain?",
                 [r"Expected winnings $= 5 \times 0.1 + 2 \times 0.2 = £0.90$ (M1 A1).",
                  r"Expected gain $= 0.90 - 1 = -£0.10$, so on average you lose 10p a game (A1 with interpretation)."])]),
    N("cost-benefit-risk", [
        ("Wording answers for the marks", [
            r"List costs and benefits separately, include non-financial ones (time, safety, environment), then compare totals or explain which outweighs the other.",
            r"Risk $=$ likelihood × impact. Rank risks using the product and say which should be dealt with first.",
            r"Absolute vs relative risk: ‘risk doubles’ from 1 in 10 000 to 2 in 10 000 is an absolute increase of only 1 in 10 000 – say both when commenting on a headline."]),
        ("Insurance and warranties", [
            r"Compare the price of the warranty with the expected cost of repairs (probability × cost).",
            r"People may still buy insurance with a negative expected value because it protects against a large loss they could not afford.",
            r"Give a recommendation with the numbers that support it."])],
      keys=[(r"Risk score", r"Likelihood × impact (from a risk matrix)"), (r"Net benefit", r"Total benefits − total costs")],
      mistakes=[r"Only considering financial costs when the question asks for a full cost–benefit analysis.",
                r"Quoting a relative risk without the baseline risk.",
                r"Recommending a decision without any figures."],
      examples=[(r"A £60 warranty covers repairs; repair probability 0.15 and average cost £320. Is it worth buying?",
                 [r"Expected repair cost $= 0.15 \times 320 = £48$ (M1 A1).",
                  r"£48 < £60, so on average the warranty costs more than it saves (E1); but it may suit someone who could not afford a £320 bill."])]),
    N("graphs-functions", [
        ("Wording answers for the marks", [
            r"Interpret parameters in context: in $y = 25 + 0.3x$ the 25 is a fixed charge and 0.3 is the cost per unit; in $N = 500 \times 1.04^t$, 500 is the starting amount and 1.04 a 4% growth per period.",
            r"Solving graphically: draw the line or read where the curves cross and give the $x$-value(s) to the accuracy the graph allows.",
            r"Commenting on a model: say whether it fits the data, and a limitation (e.g. exponential growth cannot continue forever)."]),
        ("Recognising graphs", [
            r"Linear $y = mx + c$: straight; quadratic: U or ∩ shape; cubic: S shape; reciprocal $y = \frac{k}{x}$: two branches with asymptotes; exponential $y = ab^x$: growth if $b > 1$, decay if $0 < b < 1$.",
            r"Half-life or doubling time: the time for the quantity to halve or double – read it from two points on the graph.",
            r"Plot points accurately to within half a square and join curves smoothly, not with straight segments."])],
      keys=[(r"Exponential model", r"$y = ab^x$: $a$ initial value, $b$ growth factor"), (r"Straight line", r"$y = mx + c$: $m$ gradient, $c$ intercept")],
      mistakes=[r"Joining plotted points of a curve with a ruler.",
                r"Confusing a growth factor of 1.04 with a growth of 104%.",
                r"Extending a model far beyond the data without comment."],
      examples=[(r"A car’s value is $V = 18\,000 \times 0.85^t$. Interpret 0.85 and find the value after 3 years.",
                 [r"0.85 means the car loses 15% of its value each year (B1).", r"$V = 18\,000 \times 0.85^3$ (M1).", r"$= £11\,054.25$ (A1)."])]),
    N("gradients-rates", [
        ("Wording answers for the marks", [
            r"Gradient $= \frac{\text{change in } y}{\text{change in } x}$ – show the two points used and give the units (e.g. m s$^{-1}$, litres per minute).",
            r"Gradient of a curve: draw a tangent at the point, choose two points far apart on the tangent, and calculate. Examiners accept a range of answers if the tangent is reasonable.",
            r"Interpret in context: ‘the gradient of 2.5 means the tank fills at 2.5 litres per minute’."]),
        ("Motion graphs", [
            r"Distance–time: gradient = speed; horizontal line = stationary.",
            r"Velocity–time: gradient = acceleration; area under = distance travelled.",
            r"Average rate of change between two points = gradient of the chord; instantaneous rate = gradient of the tangent."])],
      keys=[(r"Gradient", r"$\frac{y_2 - y_1}{x_2 - x_1}$"), (r"Average speed", r"Total distance ÷ total time")],
      mistakes=[r"Reading from tiny triangles on a tangent, giving inaccurate gradients.",
                r"Omitting units of a rate.",
                r"Using the chord when the question asks for the rate at a single instant."],
      examples=[(r"A tangent to a curve passes through (2, 5) and (8, 23). Find the rate of change.",
                 [r"Gradient $= \frac{23 - 5}{8 - 2}$ (M1).", r"$= 3$ (A1), in the units of $y$ per unit of $x$."])]),
    N("area-under-graph", [
        ("Wording answers for the marks", [
            r"Trapezium rule: $\frac{h}{2}[y_0 + 2(y_1 + \dots + y_{n-1}) + y_n]$. Write out the substitution so that method marks can be given.",
            r"Interpret the area with units: speed (m/s) × time (s) gives distance (m); rate (litres/min) × time (min) gives litres.",
            r"Over- or under-estimate: for a curve bending upwards (convex), trapezia lie above it, so the trapezium rule overestimates; for a curve bending downwards it underestimates."]),
        ("Counting and splitting", [
            r"Split straight-line graphs into rectangles, triangles and trapezia and add the areas.",
            r"Counting squares: count full squares and pair up part squares; multiply by the area each square represents.",
            r"More strips give a better estimate."])],
      keys=[(r"Trapezium rule", r"$\frac{h}{2}[y_0 + 2(y_1 + \dots + y_{n-1}) + y_n]$"), (r"Area meaning", r"Area under a velocity–time graph = distance travelled")],
      mistakes=[r"Using the number of ordinates instead of the strip width for $h$.",
                r"Doubling the first and last ordinates.",
                r"Saying whether the estimate is over or under without reference to the shape of the curve."],
      examples=[(r"Velocity readings at $t = 0, 10, 20$ s are 0, 8, 12 m/s. Estimate the distance travelled.",
                 [r"$h = 10$ (B1).", r"$\frac{10}{2}[0 + 2 \times 8 + 12]$ (M1).", r"$= 5 \times 28 = 140$ m (A1)."])]),
]
