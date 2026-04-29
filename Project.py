#Lists and Dictionaries

participants = []
while True:
    try:
        #1 & 3. Variable types and data capture and validation
        Participant_name = input("Enter the participant's name: ")
        if Participant_name.strip() == "" or not Participant_name.isalpha():
            print("Participant name cannot be empty and should be alphabets only. Please enter a valid name.")
            continue
        Programme_name = input("Enter the name of the programme: ")
        if Programme_name.strip() == "":
            print("Programme name cannot be empty. Please enter a valid name.")
            continue
        Attendance_status = input("Attendance status (present/absent): ")
        if Attendance_status.strip() == "":
            print("Attendance status cannot be empty. Please enter 'present' or 'absent'.")
            continue
        elif Attendance_status.lower() != "present" and Attendance_status.lower() != "absent":
            print("Invalid attendance status. Please enter 'present' or 'absent'.")
            continue
        Date_of_attendance = input("Enter the date of attendance (YYYY-MM-DD): ")
        if Date_of_attendance.strip() == "":
            print("Date of attendance cannot be empty. Please enter a valid date.")
            continue
        Resource_used = input("Enter the resource used during the programme:(eg book name, video link, etc):")
        if Resource_used.strip() == "":
            print("Resource used cannot be empty. Please enter a valid resource.")
            continue 
        
        #2. Lists and Dictionaries, Store captured data using lists and dictionaries.
        participant = {
            "Name": Participant_name,
            "Programme": Programme_name,
            "Attendance": Attendance_status,
            "Date": Date_of_attendance,
            "Resource": Resource_used
        }
        participants.append(participant)

        #3. Decision making
        if Attendance_status.lower() == "present":
            print(f"{Participant_name} attended the {Programme_name} programme on the {Date_of_attendance}.")
        else:
            print(f"{Participant_name} did not attend the {Programme_name} programme on the {Date_of_attendance}.")
        # Ask to add another participant
        add_more = input("Do you want to add another participant? (yes/no): ")
        if add_more.lower() != "yes":
            break
    except KeyboardInterrupt:
        print("\nProgram interrupted by user.")
        break
    except Exception as e:
        print(f"An error occurred: {e}. Please try again.")
        continue

#4. loops 
# Count resource usage frequency
resource_counts = {}
for p in participants:
    resource = p['Resource'].strip()
    if resource:
        resource_counts[resource] = resource_counts.get(resource, 0) + 1

# Count attendance per programme
programme_attendance = {}
for p in participants:
    prog = p['Programme'].strip()
    status = p['Attendance'].strip().lower()
    if prog not in programme_attendance:
        programme_attendance[prog] = {'present': 0, 'absent': 0}
    if status == 'present':
        programme_attendance[prog]['present'] += 1
    elif status == 'absent':
        programme_attendance[prog]['absent'] += 1

print("__________Resource usage frequency:____________")
for resource, count in sorted(resource_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"  {resource}: {count}")

print("\n__________Attendance per programme:____________")
for prog, stats in programme_attendance.items():
    total = stats['present'] + stats['absent']
    print(f"  {prog}: Present={stats['present']}, Absent={stats['absent']}, Total={total}")

#5 basic arithmetic and logical operations
print("__________Participants Statistics_____________")
present_count = sum(1 for p in participants if p['Attendance'].strip().lower() == 'present')
absent_count = sum(1 for p in participants if p['Attendance'].strip().lower() == 'absent')

total_participants = len(participants)
ATTENDANCE_THRESHOLD = 50.0  # threshold in percent
if total_participants > 0:
    attendance_rate = (present_count / total_participants) * 100
    print(f"Attendance rate: {attendance_rate:.2f}%")

    # Compare against threshold
    if attendance_rate < ATTENDANCE_THRESHOLD:
        print(f"Alert: attendance ({attendance_rate:.2f}%) is below threshold ({ATTENDANCE_THRESHOLD:.0f}%).")
    else:
        print(f"Attendance meets or exceeds threshold ({ATTENDANCE_THRESHOLD:.0f}%).")
else:
    attendance_rate = 0
    print("No participants to calculate attendance rate.")

print(f"Total participants: {total_participants}")
print(f"total present: {present_count} \nTotal absent: {absent_count}")

#6. display all participants
print("__________Participants List and Details____________")
for participant in participants:
    print(f"Participant Name: {participant['Name']}")
    print(f"Programme Name: {participant['Programme']}")
    print(f"Attendance Status: {participant['Attendance']}")
    print(f"Date: {participant['Date']}")
    print(f"Resource Used: {participant['Resource']}")
    print("______________________________________")