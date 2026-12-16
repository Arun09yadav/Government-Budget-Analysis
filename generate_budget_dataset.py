import pandas as pd
import random as rd
import datetime as dt
import numpy as np

states = [
    "Delhi",
    "Haryana",
    "Punjab",
    "Maharashtra",
    "Assam",
    "Gujarat",
    "jammu & Kashmir",
    "Goa",
    "Karnataka",
    "Uttar Pradesh",
    "Bihar"
]
department_category = {

    "Health": [
        "Healthcare Infrastructure",
        "Medical Equipment",
        "Hospital Development",
        "Emergency Medical Services",
        "Disease Control"
    ],

    "Education": [
        "School Construction",
        "College Development",
        "Digital Education",
        "Library Development",
        "Skill Development"
    ],

    "Road Transport": [
        "Road Construction",
        "Bridge Construction",
        "Highway Development",
        "Traffic Management"
    ],

    "Railways": [
        "Railway Development",
        "Railway Station Modernization",
        "Metro Rail Project"
    ],

    "Power & Energy": [
        "Power Plant",
        "Solar Energy",
        "Wind Energy",
        "Electric Grid Modernization"
    ],

    "Agriculture": [
        "Irrigation Project",
        "Crop Development",
        "Farmer Welfare",
        "Cold Storage Infrastructure"
    ],

    "Information Technology": [
        "Digital Infrastructure",
        "Broadband Expansion",
        "Cyber Security",
        "Smart City Technology"
    ],

    "Environment": [
        "Forest Conservation",
        "River Cleaning",
        "Waste Management",
        "Air Pollution Control"
    ],

    "Housing": [
        "Affordable Housing",
        "Urban Development",
        "Rural Housing"
    ],

    "Tourism": [
        "Tourism Development",
        "Heritage Conservation",
        "Eco Tourism"
    ],

    "Water Resources": [
        "Water Supply",
        "Dam Construction",
        "River Linking",
        "Water Conservation"
    ],

    "Home Affairs": [
        "Police Infrastructure",
        "Fire Services",
        "Disaster Management",
        "Public Safety"
    ]
}
department_budget = {
    "Health": (500000000, 1500000000),
    "Education": (300000000, 1200000000),
    "Road Transport": (1000000000, 5000000000),
    "Railways": (2000000000, 8000000000),
    "Power & Energy": (1500000000, 7000000000),
    "Agriculture": (300000000, 2000000000),
    "Information Technology": (200000000, 1000000000),
    "Environment": (100000000, 800000000),
    "Housing": (500000000, 3000000000),
    "Tourism": (50000000, 500000000),
    "Water Resources": (800000000, 4000000000),
    "Home Affairs": (500000000, 2500000000)
}
project_status = [
    "Planned",
    "Ongoing",
    "Completed",
    "Delayed"
]

projects = []

for val in range(9000):
    random_state = rd.choice(states)
    random_department = rd.choice(list(department_category.keys()))
    random_category = rd.choice(department_category[random_department])
    min_budget, max_budget = department_budget[random_department]
    budget_allocated = rd.randint(min_budget, max_budget)
    random_status = rd.choice(project_status)

    start_date = dt.date(
        rd.randint(2020, 2025),
        rd.randint(1, 12),
        rd.randint(1, 28)
    )

    expected_end_date = start_date + dt.timedelta(days= rd.randint(365, 365*5))

    if random_status == "Completed":
        actual_end_date = expected_end_date
    else:
        actual_end_date = np.nan

    percentage = 0
    if random_status == "Planned":
        percentage = 0
    elif random_status == "Ongoing":
        percentage = rd.uniform(0.20, 0.80)
    elif random_status == "Completed":
        percentage = rd.uniform(0.95,1.00)
    else:
        percentage = rd.uniform(0.40, 0.90)
        
    expenditure = int(budget_allocated * percentage)
    

    project = {
        "Project ID" : "P" + str(val + 1).zfill(3),
        "State" : random_state,
        "Department" : random_department,
        "Category" : random_category,
        "Budget Allocated": budget_allocated,
        "Project Status" : random_status,
        "Start Date" : start_date,
        "Expected Completion Date" : expected_end_date,
        "Actual Completion Date" : actual_end_date,
        "Expenditure" : expenditure
    }
    projects.append(project)

df = pd.DataFrame(projects)

df.to_csv("government_budget_dataset.csv", index=False)