import json
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

with open("timetable_input.json", "r") as file:
    data = json.load(file)

days = data["workingDays"]
subjects = data["subjects"]
break_period = data["breakPeriod"]

# Create timetable
timetable = {}

for day in days:
    timetable[day] = [""] * 6

# Add break
for day in days:
    timetable[day][break_period - 1] = "BREAK"

# Create subject counts
remaining = {}

for subject in subjects:
    remaining[subject["subjectName"]] = subject["periodsPerWeek"]

# Schedule Lab first
for subject in subjects:

    if subject["isLab"]:

        lab_text = f"{subject['subjectName']}\n{subject['teacherName']}"

        timetable["Monday"][0] = lab_text
        timetable["Monday"][1] = lab_text

        remaining[subject["subjectName"]] -= 2

# Fill timetable
for day in days:

    subjects_today = set()

    for cell in timetable[day]:

        if cell != "" and cell != "BREAK":
            subjects_today.add(cell.split("\n")[0])

    for period in [0, 1, 2, 4, 5]:

        if timetable[day][period] != "":
            continue

        best_subject = None
        max_remaining = -1

        for subject in subjects:

            name = subject["subjectName"]

            if subject["isLab"]:
                continue

            if name in subjects_today:
                continue

            if remaining[name] > max_remaining:
                max_remaining = remaining[name]
                best_subject = subject

        if best_subject:

            timetable[day][period] = (
                f"{best_subject['subjectName']}\n"
                f"{best_subject['teacherName']}"
            )

            remaining[best_subject["subjectName"]] -= 1

            subjects_today.add(best_subject["subjectName"])

# Create Excel
wb = Workbook()
ws = wb.active

ws.title = data["className"]

headers = [
    "Day",
    "Period 1",
    "Period 2",
    "Period 3",
    "Period 4",
    "Period 5",
    "Period 6"
]

ws.append(headers)

for day in days:
    row = [day]
    row.extend(timetable[day])
    ws.append(row)

# Bold header
for cell in ws[1]:
    cell.font = Font(bold=True)

# Break color
yellow_fill = PatternFill(
    start_color="FFFF00",
    end_color="FFFF00",
    fill_type="solid"
)

for row in ws.iter_rows():
    for cell in row:
        if cell.value == "BREAK":
            cell.fill = yellow_fill

# Auto width
for column in ws.columns:
    max_length = 0

    for cell in column:
        if cell.value:
            max_length = max(
                max_length,
                len(str(cell.value))
            )

    ws.column_dimensions[column[0].column_letter].width = max_length + 5

wb.save("timetable.xlsx")

print("Timetable Generated Successfully")