from logic import get_today_report

records = get_today_report()

print()

print("TODAY'S ATTENDANCE")

print("----------------------")

for r in records:
    print(r["Name"])