"""Every topic and skill on the site. A topic is (unit, name, [(skill name, generator)]).

Units follow the SQA National 5 Numeracy unit assessment (H225 75): Outcome 1 is money, time and measurement,
Outcome 2 is graphs and probability. Core Skills is the no-calculator Skill Gym.
"""
from . import basics, core, data, money, tables

U1, U2, CORE = "Money, Time and Measurement", "Graphs and Probability", "Core Skills"

TOPICS = [
    (U1, "Appreciation and Depreciation", [("Percentage Multipliers", money.multiplier), ("Appreciation", money.appreciation), ("Depreciation", money.depreciation),
                                           ("Significant Figures (Appreciation and Depreciation)", money.compound_sf)]),
    (U1, "Weights, Volumes and Loads", [("Weight of a Full Bottle", money.full_bottle), ("Weight of an Order", money.tray_order), ("Can the Van Take It?", money.van_load),
                                        ("How Many Machines or Trips?", money.machines), ("Tonnes, Kilograms and Grams", money.units)]),
    (U1, "Currency", [("Pounds to Foreign Money", money.fx_out), ("Foreign Money to Pounds", money.fx_back), ("Money Left Over", money.money_left),
                      ("Multiples of 10", money.multiples10), ("Changing Back to Pounds", money.exchange_back)]),
    (U1, "Time and Time Zones", [("24-Hour Journeys", money.journey_24), ("Time Zones: Length of Journey", money.tz_length), ("Time Zones: Arrival Time", money.tz_arrival),
                                 ("Films and Shows", money.film_times)]),
    (U1, "Costs from Tables", [("Family Fares", tables.family_fares), ("Journey Time and Fares", tables.journey_and_fares), ("Holiday Costs", tables.hotel_total),
                               ("Cheapest Option", tables.hotel_cheapest), ("Is the Budget Enough?", tables.budget_decision)]),
    (U1, "Reading Scales", [("Two Readings: Tyres", tables.tyre_pressures), ("Two Readings: Fridge and Freezer", tables.fridge_freezer),
                            ("Two Readings: Health Check", tables.health_check)]),
    (U1, "Health Charts", [("Blood Pressure", tables.blood_pressure), ("Body Mass Index", tables.bmi), ("Resting Heart Rate Chart", tables.heart_rate), ("Mile Walk Fitness Chart", tables.mile_walk)]),
    (U1, "Fractions", [("Adding Fractions", tables.frac_add), ("What Fraction Is Left?", tables.frac_rest), ("How Many Is the Rest?", tables.frac_how_many)]),
    (U1, "Ratio", [("Prices from a Ratio", tables.ratio_prices), ("Total Takings", tables.ratio_takings), ("Prices and Takings (Exam Style)", tables.seats_exam),
                   ("Sharing in Three Parts", tables.ratio_share3)]),

    (U2, "Probability", [("Expected Number", data.expected), ("More or Less Than Expected?", data.more_or_less), ("Expected Number from Results", data.prob_results)]),
    (U2, "Stem and Leaf Diagrams", [("Reading a Stem and Leaf Diagram", data.sl_read), ("Mean from a Stem and Leaf Diagram", data.sl_mean), ("Back-to-Back Stem and Leaf", data.sl_compare)]),
    (U2, "Bar Charts", [("Side-by-Side Bar Charts", data.bar_grouped), ("Estimating from a Bar Chart", data.bar_estimate), ("Component Bar Charts", data.comp_read),
                        ("Component Bar Charts: Justify", data.comp_justify)]),
    (U2, "Pie Charts", [("Finding One Segment from Another", data.pie_other), ("Pie Chart from the Total", data.pie_total), ("Percentage from a Pie Chart", data.pie_percent)]),

    (CORE, "Basic Operations", [("Adding Whole Numbers", basics.add_whole), ("Subtracting Whole Numbers", basics.sub_whole), ("Multiplying Whole Numbers", basics.mult_whole),
                                ("Dividing Whole Numbers", basics.div_whole), ("Multiplying and Dividing by 10, 100 and 1000", basics.mult_div_10),
                                ("Adding and Subtracting Decimals", basics.add_sub_dec), ("Order of Operations", basics.order_ops)]),
    (CORE, "Fraction Skills", [("Equivalent Fractions", basics.equivalent), ("Simplifying Fractions", basics.simplify), ("Adding and Subtracting: Same Bottom", basics.frac_same),
                               ("Adding Fractions: Different Bottoms", basics.frac_unlike_add), ("Subtracting Fractions: Different Bottoms", basics.frac_unlike_sub),
                               ("Mixed Numbers and Improper Fractions", basics.mixed_convert), ("Adding and Subtracting Mixed Numbers", basics.mixed_add_sub),
                               ("Fraction of an Amount", basics.frac_of_amount), ("Fraction to Decimal", basics.frac_to_dec), ("Decimal to Fraction", basics.dec_to_frac),
                               ("Working Towards the Exam Question", basics.frac_towards_exam)]),
    (CORE, "Percentage Skills", [("Percentage to Decimal", basics.pct_to_dec), ("Decimal to Percentage", basics.dec_to_pct), ("Percentage to Fraction", basics.pct_to_frac),
                                 ("Fraction to Percentage", basics.frac_to_pct), ("One Number as a Percentage", basics.pct_amount_back), ("Percentage of an Amount (No Calculator)", basics.pct_nc)]),
    (CORE, "Scale Reading", [("Rulers and Scales", tables.read_ruler), ("Thermometers", tables.thermometer), ("Dials and Gauges", tables.read_dial), ("Measuring Jars", tables.read_jar)]),
    (CORE, "Rounding", [("Nearest 10, 100 and 1000", basics.round_tens), ("Decimal Places", basics.round_dp), ("Rounding Money", basics.round_money)]),
    (CORE, "Significant Figures", [("Round to Significant Figures", core.sig_figs)]),
    (CORE, "Unit Conversions", [("Mass, Volume and Length", core.convert_units), ("Hours and Minutes", core.time_units)]),
    (CORE, "24-Hour Time", [("Twelve-Hour to 24-Hour", core.clock24)]),
    (CORE, "Multipliers", [("Percentages as Multipliers", core.multipliers)]),
]

NC_SKILLS = []     # the unit assessment is a calculator unit: no "(non-calculator)" copies. The Skill Gym is always non-calculator.


# Practice splits each topic into "Core skills" (the small steps) and "Exam-style questions" (the whole question).
# KIND/GROUP are keyed by (topic, skill); a skill not listed is an exam-style question. A group is a sub-heading inside its section.
# CORE_OF: Skill Gym topics whose skills are also shown as the core skills of an exam topic.
CORE_OF = {"Reading Scales": ["Scale Reading"], "Fractions": ["Fraction Skills"], "Appreciation and Depreciation": ["Percentage Skills"]}
KIND = {
    ("Appreciation and Depreciation", "Percentage Multipliers"): "core", ("Weights, Volumes and Loads", "Tonnes, Kilograms and Grams"): "core",
    ("Currency", "Pounds to Foreign Money"): "core", ("Currency", "Foreign Money to Pounds"): "core", ("Currency", "Multiples of 10"): "core",
 ("Reading Scales", "Thermometers"): "core", ("Reading Scales", "Dials and Gauges"): "core", ("Reading Scales", "Measuring Jars"): "core",
    ("Fractions", "Adding Fractions"): "core", ("Ratio", "Prices from a Ratio"): "core", ("Ratio", "Total Takings"): "core",
}
GROUP = {
    ("Appreciation and Depreciation", "Percentage Multipliers"): "Multipliers", ("Appreciation and Depreciation", "Appreciation"): "Working out the new value",
    ("Appreciation and Depreciation", "Depreciation"): "Working out the new value", ("Appreciation and Depreciation", "Significant Figures (Appreciation and Depreciation)"): "Rounding the answer",
    ("Weights, Volumes and Loads", "Tonnes, Kilograms and Grams"): "Units", ("Weights, Volumes and Loads", "Weight of a Full Bottle"): "Weights",
    ("Weights, Volumes and Loads", "Weight of an Order"): "Weights", ("Weights, Volumes and Loads", "Can the Van Take It?"): "Loads and trips",
    ("Weights, Volumes and Loads", "How Many Machines or Trips?"): "Loads and trips",
    ("Currency", "Pounds to Foreign Money"): "Changing money", ("Currency", "Foreign Money to Pounds"): "Changing money", ("Currency", "Multiples of 10"): "Rounding down",
    ("Currency", "Money Left Over"): "Money left and changing back", ("Currency", "Changing Back to Pounds"): "Money left and changing back",
    ("Costs from Tables", "Family Fares"): "Fares", ("Costs from Tables", "Journey Time and Fares"): "Fares",
    ("Costs from Tables", "Holiday Costs"): "Holidays and budgets", ("Costs from Tables", "Cheapest Option"): "Holidays and budgets", ("Costs from Tables", "Is the Budget Enough?"): "Holidays and budgets",
    ("Scale Reading", "Rulers and Scales"): "Reading one scale", ("Scale Reading", "Thermometers"): "Reading one scale", ("Scale Reading", "Dials and Gauges"): "Reading one scale",
    ("Scale Reading", "Measuring Jars"): "Reading one scale", ("Reading Scales", "Two Readings: Tyres"): "Two readings and a decision",
    ("Reading Scales", "Two Readings: Fridge and Freezer"): "Two readings and a decision", ("Reading Scales", "Two Readings: Health Check"): "Two readings and a decision",
    ("Fractions", "Adding Fractions"): "Adding fractions in a story", ("Fractions", "What Fraction Is Left?"): "The rest", ("Fractions", "How Many Is the Rest?"): "The rest",
    ("Ratio", "Prices from a Ratio"): "Parts of the exam question", ("Ratio", "Total Takings"): "Parts of the exam question",
    ("Ratio", "Prices and Takings (Exam Style)"): "Prices and takings", ("Ratio", "Sharing in Three Parts"): "Sharing",
    # Skill Gym topics
    **{("Basic Operations", k): g for k, g in [("Adding Whole Numbers", "Add and subtract"), ("Subtracting Whole Numbers", "Add and subtract"), ("Adding and Subtracting Decimals", "Add and subtract"),
                                               ("Multiplying Whole Numbers", "Multiply and divide"), ("Dividing Whole Numbers", "Multiply and divide"),
                                               ("Multiplying and Dividing by 10, 100 and 1000", "Multiply and divide"), ("Order of Operations", "Order of operations")]},
    **{("Fraction Skills", k): g for k, g in [("Equivalent Fractions", "Equivalent and simplest form"), ("Simplifying Fractions", "Equivalent and simplest form"),
                                              ("Adding and Subtracting: Same Bottom", "Adding and subtracting"), ("Adding Fractions: Different Bottoms", "Adding and subtracting"),
                                              ("Subtracting Fractions: Different Bottoms", "Adding and subtracting"), ("Mixed Numbers and Improper Fractions", "Mixed numbers"),
                                              ("Adding and Subtracting Mixed Numbers", "Mixed numbers"), ("Fraction of an Amount", "Fractions of amounts and decimals"),
                                              ("Fraction to Decimal", "Fractions of amounts and decimals"), ("Decimal to Fraction", "Fractions of amounts and decimals"),
                                              ("Working Towards the Exam Question", "Towards the exam question")]},
    **{("Percentage Skills", k): g for k, g in [("Percentage to Decimal", "Percentages, decimals and fractions"), ("Decimal to Percentage", "Percentages, decimals and fractions"),
                                                ("Percentage to Fraction", "Percentages, decimals and fractions"), ("Fraction to Percentage", "Percentages, decimals and fractions"),
                                                ("One Number as a Percentage", "Finding percentages"), ("Percentage of an Amount (No Calculator)", "Finding percentages")]},
}


# Calculator mode of each skill, from where the question type sits in the National 5 Numeracy exam.
#   "calc"   always on the calculator paper (compound change, BMI, means)
#   "nocalc" always on the non-calculator paper (fractions, reading scales); these get scaffold buttons
#   "either" can appear on both: the site offers a calculator and a non-calculator version (easy numbers), with scaffold buttons on the second
# (default for a topic, {skill: mode}). Skill Gym topics are always "nocalc".
CALC = {
    "Appreciation and Depreciation": ("calc", {"Percentage Multipliers": "nocalc"}),
    "Weights, Volumes and Loads": ("either", {"Tonnes, Kilograms and Grams": "nocalc"}),
    "Currency": ("either", {"Multiples of 10": "nocalc"}),
    "Time and Time Zones": ("either", {}),
    "Costs from Tables": ("either", {}),
    "Reading Scales": ("nocalc", {}),
    "Health Charts": ("either", {"Body Mass Index": "calc"}),
    "Fractions": ("nocalc", {}),
    "Ratio": ("either", {}),
    "Probability": ("either", {}),
    "Stem and Leaf Diagrams": ("either", {"Reading a Stem and Leaf Diagram": "nocalc", "Mean from a Stem and Leaf Diagram": "calc"}),
    "Bar Charts": ("either", {}),
    "Pie Charts": ("either", {}),
}


def calc_mode(unit, topic, skill):
    if unit == CORE:
        return "nocalc"
    default, over = CALC.get(topic, ("either", {}))
    return over.get(skill, default)
