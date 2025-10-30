import csv

import csv

def add_user(file_name):
    print(f"\nAdding new user")

    user_id = int(input("Enter ID (admission/employment no.): "))
    

    # Load existing users to check duplicate ID
    with open(file_name, newline='') as file:
        reader = csv.reader(file)
        data = list(reader)

    rows = data[1:]

    # check if ID already exists
    if [row  for row in rows if row and row[0]==user_id]:
        print("That ID already exists. Cannot add duplicate.")
        return
    password = input("Enter password: ").strip()
    name = input("Enter full name: ").strip().title()
    if file_name == 'student.csv':
        class_info = input("Enter Class-Sec (like 11-A): ").strip().upper()
        row = [user_id, password, name, class_info, '']  # empty string for completions

    elif file_name == 'teacher.csv':
        classes = input("Enter classes you teach (comma-separated, e.g., 9-A,10-B): ").strip()
        subject = input("Enter subject: ").strip().title()
        row = [user_id, password, classes, subject]

    
    # Append the new user
    with open(file_name, 'a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(row)

    print("User added successfully.")
def change_pass(file_name,user_id=None):
    if not user_id:
        user_id = input("Enter your ID: ").strip()
    current_pass = input("Enter current password: ").strip()

    with open(file_name, newline='') as file:
        reader = csv.reader(file)
        data = list(reader)

    if not data:
        print("File is empty or malformed.")
        return

    header = data[0]
    rows = data[1:]

    updated = False
    # update with list comprehension style: rebuild rows, replacing password on match
    new_rows = []
    for row in rows:
        if row and row[0] == user_id and row[1] == current_pass:
            while True:
                new_pass = input("Enter new password: ").strip()
                new_pass1= input("Confirm password: ").strip()
                if new_pass==new_pass1 :
                    row[1] = new_pass
                    updated = True
                    break
                else:
                    print('Confirmatory password does not match original password')
        new_rows.append(row)

    if updated:
        with open(file_name, 'w', newline='') as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(new_rows)
        print("Password changed successfully.")
    else:
        print("Incorrect ID or password.")

def ad_menu():
    while True:
        print("\n-----------------Admin Menu --------------------------")
        print("1. Add Student")
        print("2. Add Teacher")
        print("3. Change Student Password")
        print("4. Change Teacher Password")
        print("5. Logout ")

        choice = input("Enter your choice (1–5): ").strip()

        if choice == '1':
            add_user('student.csv')
        elif choice == '2':
            add_user('teacher.csv')
        elif choice == '3':
            change_pass('student.csv')
        elif choice == '4':
            change_pass('teacher.csv')
        
        elif choice == '5':
            print("Logging out  admin menu.")
            break
        else:
            print("Invalid choice. Try again.")
        input('Please press enter to continue')
