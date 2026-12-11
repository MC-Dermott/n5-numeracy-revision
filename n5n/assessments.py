"""Practice unit assessments (made up for this site, in the style of the SQA National 5 Numeracy unit assessment H225 75).

Each paper has 11 questions in the SQA pattern, drawn from the generators with a fixed seed so every pupil sees the same paper.
An item is (topic, skill). The marks follow the SQA marking instructions for H225 75: each generator used here carries a list of marks
(`marks`) with their assessment standards. Each paper adds up to 29 + 3 marks for Outcome 1 and 9 for Outcome 2, with the SQA thresholds
(20 out of 32 and 6 out of 9). Calculator allowed.
"""
PAPER_A = [
    ("Appreciation and Depreciation", "Significant Figures (Appreciation and Depreciation)"), ("Weights, Volumes and Loads", "Can the Van Take It?"),
    ("Currency", "Changing Back to Pounds"), ("Costs from Tables", "Journey Time and Fares"), ("Health Charts", "Blood Pressure"),
    ("Fractions", "What Fraction Is Left?"), ("Ratio", "Prices and Takings (Exam Style)"), ("Probability", "More or Less Than Expected?"),
    ("Stem and Leaf Diagrams", "Back-to-Back Stem and Leaf"), ("Bar Charts", "Component Bar Charts"), ("Pie Charts", "Finding One Segment from Another"),
]
# B and C keep the same mark structure (the SQA thresholds depend on it) but change some of the questions
PAPER_B = [("Appreciation and Depreciation", "Depreciation") if k == 0 else ("Fractions", "How Many Is the Rest?") if k == 5 else ("Pie Charts", "Pie Chart from the Total") if k == 10 else it
           for k, it in enumerate(PAPER_A)]
PAPER_B[4] = ("Reading Scales", "Two Readings: Fridge and Freezer")
PAPER_C = list(PAPER_A)
PAPER_C[4] = ("Reading Scales", "Two Readings: Health Check")

UNIT = "National 5 Numeracy"
NOTE = "A calculator is allowed. Show your working on paper. Where the question asks you to justify, choose Yes/No (or More/Less) and check your working in the answer."
# (id, title, version, unit, items, minutes, calculator allowed, note)
PAPERS = [
    ("practice", "Practice Unit Assessment", "A", UNIT, PAPER_A, 60, True, NOTE),
    ("practice", "Practice Unit Assessment", "B", UNIT, PAPER_B, 60, True, NOTE),
    ("practice", "Practice Unit Assessment", "C", UNIT, PAPER_C, 60, True, NOTE),
]
# SQA thresholds: Outcome 1 = 29 marks + 3 marks for notation (money, time, measurement, counted once each); Outcome 2 = 9 marks
SQA = {"o1": 20, "o1max": 32, "o2": 6, "o2max": 9}
