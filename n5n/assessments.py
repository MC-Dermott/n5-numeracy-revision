"""Practice unit assessments (made up for this site, in the style of the SQA National 5 Numeracy unit assessment H225 75).

Each paper has 11 questions in the SQA pattern, drawn from the generators with a fixed seed so every pupil sees the same paper.
An item is (topic, skill, outcome). Outcome 1 = money, time and measurement (questions 1 to 7).
Outcome 2 = graphs and probability (questions 8 to 11). Every part is worth one mark in the app.
The pass guide is about two-thirds of the marks in each outcome. Calculator allowed.
"""
O1, O2 = 1, 2
PAPER_A = [
    ("Appreciation and Depreciation", "Significant Figures (Appreciation and Depreciation)", O1), ("Weights, Volumes and Loads", "Can the Van Take It?", O1),
    ("Currency", "Changing Back to Pounds", O1), ("Costs from Tables", "Journey Time and Fares", O1), ("Health Charts", "Blood Pressure", O1),
    ("Fractions", "What Fraction Is Left?", O1), ("Ratio", "Prices and Takings (Exam Style)", O1), ("Probability", "More or Less Than Expected?", O2),
    ("Stem and Leaf Diagrams", "Back-to-Back Stem and Leaf", O2), ("Bar Charts", "Component Bar Charts", O2), ("Pie Charts", "Finding One Segment from Another", O2),
]
PAPER_B = [
    ("Appreciation and Depreciation", "Depreciation", O1), ("Weights, Volumes and Loads", "Can the Van Take It?", O1),
    ("Currency", "Changing Back to Pounds", O1), ("Costs from Tables", "Family Fares", O1), ("Health Charts", "Body Mass Index", O1),
    ("Fractions", "How Many Is the Rest?", O1), ("Ratio", "Prices and Takings (Exam Style)", O1), ("Probability", "More or Less Than Expected?", O2),
    ("Stem and Leaf Diagrams", "Back-to-Back Stem and Leaf", O2), ("Bar Charts", "Component Bar Charts: Justify", O2), ("Pie Charts", "Pie Chart from the Total", O2),
]
PAPER_C = [
    ("Appreciation and Depreciation", "Significant Figures (Appreciation and Depreciation)", O1), ("Weights, Volumes and Loads", "Can the Van Take It?", O1),
    ("Currency", "Changing Back to Pounds", O1), ("Costs from Tables", "Journey Time and Fares", O1), ("Health Charts", "Blood Pressure", O1),
    ("Fractions", "What Fraction Is Left?", O1), ("Ratio", "Prices and Takings (Exam Style)", O1), ("Probability", "More or Less Than Expected?", O2),
    ("Stem and Leaf Diagrams", "Back-to-Back Stem and Leaf", O2), ("Bar Charts", "Component Bar Charts", O2), ("Pie Charts", "Finding One Segment from Another", O2),
]

UNIT = "National 5 Numeracy"
NOTE = "A calculator is allowed. Show your working on paper. Where the question asks you to justify, choose Yes/No (or More/Less) and check your working in the answer."
# (id, title, version, unit, items, minutes, calculator allowed, note)
PAPERS = [
    ("practice", "Practice Unit Assessment", "A", UNIT, PAPER_A, 60, True, NOTE),
    ("practice", "Practice Unit Assessment", "B", UNIT, PAPER_B, 60, True, NOTE),
    ("practice", "Practice Unit Assessment", "C", UNIT, PAPER_C, 60, True, NOTE),
]
PASS = 2 / 3
