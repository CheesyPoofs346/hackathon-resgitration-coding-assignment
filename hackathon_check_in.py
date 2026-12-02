workshops = ("Game Design", "AI Chatbots", "Robotics")

registrations = {
    "bob": "Game Design",
    "frank": "AI Chatbots",
    "tyler": "Robotics",
    "sam": "Game Design",
    "dan": "AI Chatbots"
}

checked_in = set()

# show numbered workshop list
def display_workshops(workshops):
    for index, workshop in enumerate(workshops):
        print(f"{index + 1}. {workshop}")

# get valid student name
def get_student_name():
    while True:
        name_input = input("Enter student name: ")
        cleaned_name = name_input.strip().lower()
        if cleaned_name == "":
            print("Error: Name cannot be empty. Please try again.")
        else:
            return cleaned_name

# choose a workshop by number
def select_workshop(workshops):
    display_workshops(workshops)
    while True:
        choice_input = input("Enter workshop number: ")
        if choice_input.isdigit():
            choice_num = int(choice_input)
            if 1 <= choice_num <= len(workshops):
                return workshops[choice_num - 1]
        print("Invalid choice. Please enter a valid workshop number.")

# find students missing check in
def get_missing_students(registrations, checked_in):
    reg_set = set(registrations.keys())
    missing = reg_set.difference(checked_in)
    return missing

# view registration for student
def lookup_registration(registrations):
    name = get_student_name()
    if name in registrations:
        print(f"Workshop: {registrations[name]}")
    else:
        print("Student not found.")

# check in registered student
def check_in_student(registrations, checked_in):
    name = get_student_name()
    if name not in registrations:
        print("Student not found.")
    elif name in checked_in:
        print("This student is already checked in.")
    else:
        checked_in.add(name)
        print(f"{name.capitalize()} is now checked in.")

# show attendance report
def view_attendance_report(registrations, checked_in, workshops):
    print("\n========== ATTENDANCE REPORT ==========")
    reg_count = len(registrations)
    check_count = len(checked_in)
    missing = get_missing_students(registrations, checked_in)
    miss_count = len(missing)
    
    print(f"Registered students: {reg_count}")
    print(f"Checked in: {check_count}")
    print(f"Still waiting for: {miss_count}")
    
    if miss_count == 0:
        print("Everyone is checked in!")
    else:
        sorted_missing = sorted(list(missing))
        for person in sorted_missing:
            print(f"- {person.capitalize()}")
            
    print("\n========== ATTENDANCE BY WORKSHOP ==========")
    for workshop in workshops:
        ws_reg_count = 0
        ws_check_count = 0
        for person, assigned in registrations.items():
            if assigned == workshop:
                ws_reg_count += 1
                if person in checked_in:
                    ws_check_count += 1
        print(f"{workshop} - {ws_reg_count} registered, {ws_check_count} checked in")

# remove one random check in
def remove_one_check_in(checked_in):
    if len(checked_in) == 0:
        print("There are no check-ins to remove.")
    else:
        removed_name = checked_in.pop()
        print(f"Removed check-in for {removed_name.capitalize()}.")

# clear all check ins with confirmation
def clear_all_check_ins(checked_in):
    while True:
        confirm = input("Are you sure you want to clear all check-ins? (yes/no): ").strip().lower()
        if confirm == "yes":
            checked_in.clear()
            print("All check-ins have been cleared.")
            break
        elif confirm == "no":
            print("Reset canceled.")
            break
        else:
            print("Invalid response. Please enter yes or no.")

# register a brand new student
def register_new_student(registrations, workshops):
    name = get_student_name()
    if name in registrations:
        print("This student is already registered.")
    else:
        chosen_workshop = select_workshop(workshops)
        registrations[name] = chosen_workshop
        print(f"{name.capitalize()} is registered for {chosen_workshop}.")

# change student workshop assignment
def change_student_workshop(registrations, workshops):
    name = get_student_name()
    if name not in registrations:
        print("Student not found.")
    else:
        print(f"Current workshop: {registrations[name]}")
        new_workshop = select_workshop(workshops)
        registrations[name] = new_workshop
        print(f"{name.capitalize()} is now registered for {new_workshop}.")

# view check ins for single workshop
def view_workshop_check_ins(registrations, checked_in, workshops):
    chosen_workshop = select_workshop(workshops)
    workshop_students = set()
    for person, assigned in registrations.items():
        if assigned == chosen_workshop:
            workshop_students.add(person)
            
    workshop_checked = workshop_students.intersection(checked_in)
    
    print(f"\n========== {chosen_workshop.upper()} CHECK-INS ==========")
    print(f"Checked in: {len(workshop_checked)}")
    if len(workshop_checked) == 0:
        print("No students checked in for this workshop yet.")
    else:
        for person in sorted(list(workshop_checked)):
            print(f"- {person.capitalize()}")

# run main hackathon program loop
def main():
    while True:
        print("\n========== HACKATHON CHECK-IN ==========")
        print("1. View Workshops")
        print("2. Look Up a Registration")
        print("3. Check In a Student")
        print("4. View Attendance Report")
        print("5. Remove One Check-In")
        print("6. Clear All Check-Ins")
        print("7. Register a New Student")
        print("8. Change a Student's Workshop")
        print("9. View Check-Ins for One Workshop")
        print("10. Exit")
        
        choice = input("Enter your choice: ").strip()
        
        if choice == "1":
            display_workshops(workshops)
        elif choice == "2":
            lookup_registration(registrations)
        elif choice == "3":
            check_in_student(registrations, checked_in)
        elif choice == "4":
            view_attendance_report(registrations, checked_in, workshops)
        elif choice == "5":
            remove_one_check_in(checked_in)
        elif choice == "6":
            clear_all_check_ins(checked_in)
        elif choice == "7":
            register_new_student(registrations, workshops)
        elif choice == "8":
            change_student_workshop(registrations, workshops)
        elif choice == "9":
            view_workshop_check_ins(registrations, checked_in, workshops)
        elif choice == "10":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 10.")

main()

# reflection answers
# 1. A tuple is good for workshop names because the options never change and stay fixed. Lists work better when we need to add or delete workshops while the program runs.
# 2. Registering a new student adds a new key-value pair to the dictionary. Moving an existing student updates the existing value for that specific name key.
# 3. Set difference helps the attendance report find registered students minus checked in students. Set intersection helps workshop check-ins find students registered for that workshop who are also checked in.
# 4. Pop returns the specific element that was removed from the set. We check if the set is empty first to avoid errors when trying to pop from an empty set.
# 5. Using clear removes all items from the check-in set so count becomes zero. Registrations stay untouched so every student goes back to missing status.
