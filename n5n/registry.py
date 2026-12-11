"""Every topic and skill on the site. A topic is (unit, name, [(skill name, generator)]).

Units follow the SQA National 5 Numeracy unit assessment (H225 75): Outcome 1 is money, time and measurement,
Outcome 2 is graphs and probability. Core Skills is the no-calculator Skill Gym.
"""
from . import core, data, money, tables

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
    (U1, "Reading Scales", [("Rulers and Scales", tables.read_ruler), ("Thermometers", tables.thermometer), ("Dials and Gauges", tables.read_dial), ("Measuring Jars", tables.read_jar),
                                  ("Two Readings: Tyres", tables.tyre_pressures), ("Two Readings: Fridge and Freezer", tables.fridge_freezer),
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

    (CORE, "Significant Figures", [("Round to Significant Figures", core.sig_figs)]),
    (CORE, "Unit Conversions", [("Mass, Volume and Length", core.convert_units), ("Hours and Minutes", core.time_units)]),
    (CORE, "24-Hour Time", [("Twelve-Hour to 24-Hour", core.clock24)]),
    (CORE, "Multipliers", [("Percentages as Multipliers", core.multipliers)]),
]

NC_SKILLS = []     # the unit assessment is a calculator unit: no "(non-calculator)" copies. The Skill Gym is always non-calculator.
