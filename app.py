from logic import (
    sign_attendance,
    get_today_report,
    get_my_progress
)


def menu():
    print("\n" + "=" * 45)
    print("📚 STUDYTRACKER")
    print("=" * 45)

    print("\n1. Sign Attendance")
    print("2. View Today's Attendance")
    print("3. View My Progress")
    print("4. Exit")

    return input("\nChoose an option: ").strip()


while True:
    choice = menu()

    # ---------------------------------------
    # SIGN ATTENDANCE
    # ---------------------------------------
    if choice == "1":
        name = input("Enter your name: ").strip()
        studied = input("Did you study today? (Yes/No): ").strip()
        hours = input("Hours studied: ").strip()
        topics = input("What did you learn today?: ").strip()
        project = input("What project did you build?: ").strip()

        success = sign_attendance(
            name,
            studied,
            hours,
            topics,
            project
        )

        if success:
            print("\n✅ Attendance recorded successfully!")
        else:
            print("\n⚠️ You have already signed in today.")

    # ---------------------------------------
    # TODAY'S ATTENDANCE
    # ---------------------------------------
    elif choice == "2":
        print("\n" + "=" * 45)
        print("📋 TODAY'S ATTENDANCE")
        print("=" * 45)

        records = get_today_report()

        if not records:
            print("\nNo attendance records found for today.\n")
            continue

        for record in records:
            print("\n----------------------------------------")
            print(f"👤 Name     : {record.get('Name', '')}")
            print(f"🕒 Time     : {record.get('Time', '')}")
            print(f"📚 Studied  : {record.get('Studied', '')}")
            print(f"⏱ Hours    : {record.get('Hours', '')}")
            print(f"📝 Topics   : {record.get('Topics', '')}")

            project = (
                record.get("Project built")
                or record.get("Project")
                or ""
            )

            print(f"💻 Projects : {project}")

        print("----------------------------------------")

    # ---------------------------------------
    # MY PROGRESS
    # ---------------------------------------
    elif choice == "3":
        name = input("Enter your name: ").strip()

        data = get_my_progress(name)

        print("\n" + "=" * 45)
        print("📊 MY PROGRESS")
        print("=" * 45)

        print(f"👤 Name           : {data['name']}")
        print(f"📅 Study Days     : {data['days']}")
        print(f"⏱ Total Hours    : {data['hours']}")
        print(f"🔥 Current Streak : {data['streak']}")

        print("\n📚 Topics Learned:")
        if data["topics"]:
            for topic in data["topics"]:
                print(f"   • {topic}")
        else:
            print("   None")

        print("\n💻 Projects Built:")
        if data["projects"]:
            for project in data["projects"]:
                print(f"   • {project}")
        else:
            print("   None")

    # ---------------------------------------
    # EXIT
    # ---------------------------------------
    elif choice == "4":
        print("\n👋 Thank you for using StudyTracker.")
        print("Keep learning. Keep building. 🚀")
        break

    # ---------------------------------------
    # INVALID OPTION
    # ---------------------------------------
    else:
        print("\n❌ Invalid option. Please try again.")