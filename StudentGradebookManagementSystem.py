def add_student(records):
    while True:
        name = input("Student's Name: ")
        if all(x.isalpha() or x.isspace() for x in name):
            break
        else:
            print("Enter a valid name")
    while True:
        try:
            roll_no = int(input("Roll No: "))
            break
        except ValueError:
            print("Enter numbers only")
    if roll_no in records:
        print("Roll no already exists. Try Again!")
        return
    marks = []
    subjects = ["English", "Urdu", "Maths"]

    for subject in subjects:
        while True:
            try:
                m = int(input(f"{subject} marks(0-100): "))
                if 0 <= m <= 100:
                    marks.append(m)
                    break
                else:
                    print("Marks must be between 0-100. Try again!")
            except ValueError:
                print("Invalid input! Try again")
    records[roll_no] = {"name": name, "marks": marks}
    print("Student added successfully \n")


def view_gradebook(records):
    if not records:
        print("No students yet \n")
        return
    print("\n ---- Gradebook ----")
    for roll_no, data in records.items():
        avg = sum(data["marks"])/len(data["marks"])
        grade = (
            "A" if avg >= 80 else
            "B" if avg >= 70 else
            "C" if avg >= 60 else
            "F"
        )
        print(f"Roll no : {roll_no}")
        print(f"name: {data["name"]}")
        print(f"average: {avg:.1f}")
        print(f"grade: {grade}")

        print("......................................")
        print()


def main():
    records = {}
    print("pakistan students record book\n")
    while True:
        print("1. Add Student")
        print("2. View Gradebook")
        print("3. exit")
        ch = input("choose an option: ")
        if ch == "1":
            add_student(records)
        elif ch == "2":
            view_gradebook(records)
        elif ch == "3":
            print("Allah Hafiz")
            break
        else:
            print("Invalid option try asgain!\n")


if __name__ == "__main__":
    main()
