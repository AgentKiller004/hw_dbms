import csv 
from datetime import datetime
from ad_menu import change_pass
def teach_menu(teach_data):
    while True:
        print("\n-----------------Teacher Menu --------------------------")
        print("1. Assign Homework")
        print("2. View Assigned Homework")
        print("3. Edit Homework Due Date")
        print("4. Delete a Homework")
        print("5. Search Homework")
        print("6. Students with complete HW ")
        print("7. Students with incomplete HW ")
        print("8. Change Passord")
        print("9. Logout ")

        choice = input("Enter choice (1-9): ").strip()

        if choice == '1':
            assign_homework(teach_data)
        elif choice == '2':
            view_homeworks(teach_data)
        elif choice == '3':
            edit_homework_due_date(teach_data)
        elif choice == '4':
            delete_homework(teach_data)
        elif choice == '5':
            search_homework(teach_data)
        elif choice == '6':
            view_stu_w_comp_hw(teach_data)
        elif choice == '7':
            view_stu_w_incomp_hw(teach_data)
        elif choice == '8':
            change_pass('teacher.csv',teach_data[0])
        elif choice == '9':
            print("Logging out ")
            return
        else:
            print("Invalid choice. Try again.")
        
        input("Please press enter to continue")



def assign_homework(teach_data):
    teach_id,teach_classes,teach_sub=teach_data
    #print(type(teach_classes))
    
    print("\nSelect a class to assign homework to:")
    for i, cls in enumerate(teach_classes):
        print(f"{i+1}. {cls}")
    # Ask for class until it's valid
    while True:
        cl_choice = int(input("Enter serial number of class: "))
        
        try:
            target_class = teach_classes[cl_choice - 1]
            break
        except:
            print("Invalid choice. Try Again.")
        
    while True:
    # Ask for due date until it's valid
        while True:
            due_date = input("Enter due date (YYYY-MM-DD): ").strip()
            try:
                datetime.strptime(due_date, "%Y-%m-%d")
                break
            except:
                print("Invalid format. Please enter in YYYY-MM-DD format.")
    
        with open('homework.csv', newline='') as file:
            reader = csv.reader(file)
            homeworks = list(reader)
    
        # Check for date clash
        clash = [hw for hw in homeworks if any(hw) and hw[2] == target_class 
                 and hw[4] == due_date]
        if len(clash) != 0:
            print("A homework already exists for this class on that date.")
        else: break
            

    topic = input("Enter homework topic: ").strip().title()
    new_hw = [topic, teach_sub, target_class, teach_id, due_date, 0]
    homeworks.append(new_hw)

    with open('homework.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(homeworks)

    print("Homework assigned successfully.")



def view_homeworks(teach_data):
    while True:       
        teach_id,teach_classes,teac_sub=teach_data
        print("\n-------------- Teacher SubMenu- Viewing Hw ----------------")
        print("1. All homework for one of my classes (by any teacher)")
        print("2. All homework I’ve ever assigned")
        print("3. Homework I assigned to a specific class")
        print("4. Return to Teacher menu ")
        choice = input("Enter option (1-4): ").strip()
    
        # Load homework.csv
        with open('homework.csv', newline='') as file:
            reader = csv.reader(file)
            homeworks = list(reader)
    
        results = []
        if choice == '4':
            return
        elif choice == '1':
            # View by class (any teacher)
            
            
            while True:
                print("\nSelect from your classes:")
                for i, cls in enumerate(teach_classes):
                    print(f"{i+1}. {cls}")
    
                try:
                    cls_choice = int(input("Enter class number: "))
                    target_class = teach_classes[cls_choice - 1]
                    break
                    
                except (ValueError, IndexError):
                    print("Invalid input. Enter a number from the list.")
    
    
            results = [hw for hw in homeworks if any(hw) and hw[2] == target_class]
    
        elif choice == '2':
            # View all assigned by me
            results = [hw for hw in homeworks if any(hw) and hw[3] == teach_id]
    
        elif choice == '3':
            # View assigned by me to a class
            
            while True:
                print("\nSelect from your classes:")
                for i, cls in enumerate(teach_classes, start=1):
                    print(f"{i}. {cls}")
    
                try:
                    cls_choice = int(input("Enter class number: "))
                    target_class = teach_classes[cls_choice - 1]
                    break
                except (ValueError, IndexError):
                    print("Invalid input. Enter a number from the list .")
    
            results = [hw for hw in homeworks if any(hw) and hw[2] == target_class and hw[3] == teach_id]
    
        else:
            print("Invalid option.")
            
    
        # Show results
        if not results:
            print("No homework found.")
            continue
    
        print("\nHomework List:")
        j=1
        for hw in homeworks:
            if hw in results:
                print(f"Serial no.: {j} | Topic: {hw[0]} | Subject: {hw[1]} | Class: {hw[2]} | Due: {hw[4]} | By: {hw[3]}")
                j+=1
        input('Please press enter to continue')
        
        
        
def edit_homework_due_date(teacher_data):
    teach_id,teach_classes,teac_sub=teacher_data  
    # assuming this is a comma-separated list in CSV

    # Load all homework
    with open('homework.csv', newline='') as file:
        reader = csv.reader(file)
        homeworks = list(reader)

    
    data = homeworks[1:]

    # Filter homeworks assigned by this teacher
    my_homeworks = [[i] + hw for i, hw in enumerate(data,start=1) 
                    if any(hw) and hw[3] == teach_id]

    if not my_homeworks:
        print("You haven't assigned any homework yet.")
        return

    print("\n Your Assigned Homework:")
    for i,row in enumerate(my_homeworks):
        print(f"Serial no.: {i+1} | Topic: {row[1]} | Subject: {row[2]} | Class: {row[3]} | Due: {row[5]}")

    # Loop until valid Serial no.
    while True:
        try:
            srno = int(input("\nEnter Sr. No of homework to edit: "))
            valid_srnos = [i+1 for i in range(len(my_homeworks))]
            if srno in valid_srnos:
                break
            else:
                print("Sr. no. doesn't match your homework. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")

    while True:
    # Ask for due date until it's valid
        while True:
            new_due = input("Enter due date (YYYY-MM-DD): ").strip()
            try:
                datetime.strptime(new_due, "%Y-%m-%d")
                break
            except:
                print("Invalid format. Please enter in YYYY-MM-DD format.")
    
        with open('homework.csv', newline='') as file:
            reader = csv.reader(file)
            homeworks = list(reader)
    
        # Check for date clash
        clash = [hw for hw in homeworks if any(hw) and  
                 hw[2] == my_homeworks[srno-1][3] and hw[4] == new_due]
        
        if len(clash) != 0:
            print("A homework already exists for this class on that date.")
        else: break
    # Update and write back
    row_no=my_homeworks[srno-1][0]
    homeworks[row_no][4] = new_due  
    with open('homework.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(homeworks)

    print("Homework due date updated successfully.")



def delete_homework(teacher_data):
    teach_id,teach_classes,teac_sub=teacher_data  
    # assuming this is a comma-separated list in CSV

    # Load all homework
    with open('homework.csv', newline='') as file:
        reader = csv.reader(file)
        homeworks = list(reader)

    
    data = homeworks[1:]

    # Filter homeworks assigned by this teacher
    my_homeworks = [[i] + hw for i, hw in enumerate(data,start=1) 
                    if any(hw) and hw[3] == teach_id]

    if not my_homeworks:
        print("You haven't assigned any homework yet.")
        return

    print("\nYour Assigned Homework:")
    for i,row in enumerate(my_homeworks,1):
        print(f"Serial no.: {i} | Topic: {row[1]} | Subject: {row[2]} | Class: {row[3]} | Due: {row[5]}")

    # Loop until valid Serial no.
    while True:
        try:
            Srno = int(input("\nEnter Serial no. of homework to delete: "))
            valid_srnos = [row[0] for i,row in enumerate(my_homeworks,1)
                           if i==Srno]
            if valid_srnos:
                srno=valid_srnos[0]
                break
            else:
                print("Serial no. doesn't match your homework. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
            
    homeworks[srno]=["" for _ in homeworks[srno]]
    with open('homework.csv', 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(homeworks)

    print("Homework deleted successfully.")



def search_homework(teach_data):
    teach_id,teach_classes,teac_sub=teach_data
    while True:
        print("\n------------- Teacher SubMenu - Searching Hw ---------------")
        print("1. Search by Class")
        print("2. Search by Subject")
        print("3. Search by Class & Subject")
        print("4. Return to Teacher Menu")

        choice = input("Enter choice (1-4): ").strip()

        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice. Try again.")
            continue

        if choice == '4':
            return  # Go back to teacher menu

        with open('homework.csv', newline='') as file:
            reader = csv.reader(file)
            homeworks = list(reader)

        data = homeworks[1:]
        if choice == '1':
            target_class=input('Class you want to search for: ')
            results=[hw for hw in data if any(hw) and hw[2]==target_class ]

        elif choice == '2':
            subject_filter = input("Enter subject to search for: ").strip().title()
            results = [ hw for hw in data if any(hw) and hw[1] == subject_filter]
        elif choice == '3':
            target_class = input("Enter class to search for: ").strip()
            subject_filter = input("Enter subject to search for: ").strip().title()
            results = [hw for hw in data if any(hw) and hw[2] == target_class 
                       and (hw[1] == subject_filter)]

        if not results:
            print("No homework found matching your criteria.")
        else:
            print("\nMatching Homework:")
            for hw in results:
                print(f"Topic: {hw[0]} | Subject: {hw[1]} | Class: {hw[2]} | Teacher: {hw[3]} | Due: {hw[4]} | Done: {hw[5]}")

        input("Please press enter to continue")

def view_stu_w_comp_hw(teacher_data):
    teach_id,teach_classes,teac_sub=teacher_data  
    # assuming this is a comma-separated list in CSV

    # Load all homework
    with open('homework.csv', newline='') as file:
        reader = csv.reader(file)
        homeworks = list(reader)

    
    data = homeworks[1:]

    # Filter homeworks assigned by this teacher
    my_homeworks = [[i] + hw for i, hw in enumerate(data,start=1) 
                    if any(hw) and hw[3] == teach_id]

    if not my_homeworks:
        print("You haven't assigned any homework yet.")
        return

    print("\n Your Assigned Homework:")
    for i,row in enumerate(my_homeworks,1):
        print(f"Serial no.: {i} | Topic: {row[1]} | Subject: {row[2]} | Class: {row[3]} | Due: {row[5]}")

    # Loop until valid Serial no.
    while True:
        try:
            Srno = int(input("\nEnter Serial no. of homework to view: "))-1
           
            if 0<=Srno<=len(my_homeworks):
                hw=my_homeworks[Srno]
                
                break
            else:
                print("Serial no. doesn't match your homework. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
            
    with open('student.csv','r',newline='') as f:
        reader = csv.reader(f)
        students = list(reader)
    
    
    data=students[1:]
    comp_stu=[row for row in data if str(hw[0])+',' in row[-1]]
    if not comp_stu:
        print(f"No students have completed {hw[1]}")
        return
    print(f'Students who have completed {hw[1]}:')
    for i,row in enumerate(comp_stu):
            print(f'Sr. no.: {i+1} | Student Name: {row[2]} | Student Class: {row[3]} |')
    
    
def view_stu_w_incomp_hw(teacher_data):
    teach_id,teach_classes,teac_sub=teacher_data  
    # assuming this is a comma-separated list in CSV

    # Load all homework
    with open('homework.csv', newline='') as file:
        reader = csv.reader(file)
        homeworks = list(reader)

    
    data = homeworks[1:]

    # Filter homeworks assigned by this teacher
    my_homeworks = [[i] + hw for i, hw in enumerate(data,start=1) 
                    if any(hw) and hw[3] == teach_id]

    if not my_homeworks:
        print("You haven't assigned any homework yet.")
        return

    print("\n Your Assigned Homework:")
    for i,row in enumerate(my_homeworks,1):
        print(f"Serial no.: {i} | Topic: {row[1]} | Subject: {row[2]} | Class: {row[3]} | Due: {row[5]}")

    # Loop until valid Serial no.
    while True:
        try:
            Srno = int(input("\nEnter Serial no. of homework to view: "))-1
           
            if 0<=Srno<=len(my_homeworks):
                hw=my_homeworks[Srno]
                
                break
            else:
                print("Serial no. doesn't match your homework. Try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
    
    with open('student.csv','r',newline='') as f:
        reader = csv.reader(f)
        students = list(reader)
    target_class=hw[3]
    
    data=students[1:]
    comp_stu=[row for row in data if str(hw[0])+',' not in row[-1] 
              and row[3]==target_class]
    if not comp_stu:
        print(f"All students have completed {hw[1]} hw ")
        return
    print(f'Students who have incomplete {hw[1]}:')
    for i,row in enumerate(comp_stu):
            print(f'Sr. no.: {i+1} | Student Name: {row[2]} | Student Class: {row[3]} |')
