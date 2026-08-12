import csv

filename = "sample_temperatures.csv"
monthly_data = {}

# Step 1: Read CSV and organize data
with open(filename, 'r', encoding='utf-8') as file:
    reader = csv.reader(file)
    next(reader)  # Skip header

    for row in reader:
        month = row[0]
        day = int(row[1])
        temp = float(row[2])

        if month not in monthly_data:
            monthly_data[month] = []

        monthly_data[month].append((day, temp))

# Step 2: Ask user for month or all
user_month = input(
    "Enter full month name (e.g., March) or press Enter for all: "
).strip()

# Step 3: Select months to show
if user_month:
    if user_month in monthly_data:
        months = [user_month]
    else:
        print("Month not found in data.")
        exit()
else:
    months = monthly_data.keys()
# Step 4: Print and write report

with open("monthly_report.txt", "w", encoding="utf-8") as file:
    for month in months:
        records = monthly_data[month]
        temps = [temp for _, temp in records]
        avg_temp = sum(temps) / len(temps)

        highest_day, highest_temp = max(records, key=lambda x: x[1])
        lowest_day, lowest_temp = min(records, key=lambda x: x[1])

        report = (
            f"\nWeather Report for {month}:\n"
            f"Average Temperature: {avg_temp:.2f}°C\n"
            f"Highest: {highest_temp}°C on Day {highest_day}\n"
            f"Lowest: {lowest_temp}°C on Day {lowest_day}\n"
        )

        print(report)
        file.write(report)

print("\nReport saved as 'monthly_report.txt'")    