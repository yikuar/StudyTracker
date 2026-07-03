from logic import sign_attendance, get_today_report, get_my_progress

def menu():
    print("\n" + "=" * 40)
    print("🐍 PYTHON 14-DAY CHALLENGE")
    print("=" * 40)

    print("\n1. Sign Attendance")
    print("2. View Today's Attendance")
    print("3. View My Progress")
    print("4. Exit")

    return input("\nChoose option: ").strip()


while True:
    choice = menu()

    if choice == "1":
        name = input("Enter your name: ").strip()
        studied = input("Did you study today? (Yes/No): ").strip()
        hours = input("Hours studied: ").strip()
        topics = input("What did you learn today?: ").strip()
        project = input("What project did you build?: ").strip()

        success = sign_attendance(name, studied, hours, topics, project)

        if success:
            print("\n✅ Attendance recorded successfully!")
        else:
            print("\n⚠️ You already signed in today.")

    elif choice == "2":
        print("\nTODAY'S ATTENDANCE\n")

        records = get_today_report()

        for r in records:
            print("--------------------------------")
            print("Name:", r["Name"])
            print("Time:", r["Time"])
            print("Studied:", r["Studied"])
            print("Hours:", r["Hours"])
            print("Topics:", r["Topics"])
            print("Projects:", r["Project built"])

    elif choice == "3":
        name = input("Enter your name: ").strip()

        data = get_my_progress(name)

        print("\n======================")
        print("MY PROGRESS")
        print("======================")

        print("Name:", data["name"])
        print("Total Entries:", data["days"])
        print("Total Hours:", data["hours"])
        print("Topics:", ", ".join(data["topics"]))
        print("Projects:", ", ".join(data["projects"]))
        print("Current Streak:", data["streak"])

    elif choice == "4":
        print("Good luck on your 14-day challenge 🚀")
        break

    else:
        print("Invalid option. Try again.")