
import csv
from datetime import datetime
from ad_menu import change_pass
def stu_menu(st_data):
    """
    Displays the menu for the student and handles their choices.
    The 'st_data' variable is passed directly from the login system.
    """
    flag=0
    while True:
        print("\n-----------------Student Menu --------------------------")
        print(f"Logged in as: {st_data[0]} | Class: {st_data[2]}")
        print("1. View My Homeworks")
        print("2. Mark a Homework as Done")
        print("3. Change your password ")
        print("4. Logout")

        choice = input("Enter your choice (1-3): ").strip()

        if choice == '1':
            # We pass the st_data tuple directly to the function
            view_all_hw(st_data)
        elif choice == '2':
            # We pass the st_data tuple directly to the function
            flag,st_data=mark_done(st_data)
        elif choice=='3':
            change_pass('student.csv',st_data[0])
        elif choice == '4':
            print("\nLogging out...")
            return flag,st_data
        # This exits the student_menu and goes back to the main login screen
        else:
            print("Invalid choice. Please try again.")

        input('Pls print enter to continue')


def view_all_hw(stu_dat):
    st_id,st_name,st_cl,st_comp=stu_dat
    while True:
        print('--------------- Student SubMenu - Viewing Hw -----------------')
        print('1. View all HW ')
        print('2. View completed HW ')
        print('3. View incomplete HW')
        print("4. View overdue HW")
        print('5. Return to the student menu')
        
        ch=input('Enter your choice(1-5):')
        print()
        with open('homework.csv','r',newline='') as f:
            reader = csv.reader(f)
            hws= list(reader)    
        
        if ch=='1':
            
            
            lis=[[i]+hw for i,hw in enumerate(hws) if any(hw) and st_cl==hw[2]]
            for j,i in enumerate(lis):
               
                
                if str(i[0]) in st_comp : 
                    pend='Completed'
                elif datetime.strptime(i[5],'%Y-%m-%d') <= datetime.now()  :
                    pend='OverDue'
                else: pend='Time remaining'
                print(f"""Sr no. : {j+1} | Topic : {i[1]} | Subject : {i[2]} | Teacher : {i[4]} | Due date : {i[5]} | {pend} |\n""")        
        elif ch=="2":
            
           
            lis=[[i]+hw for i,hw in enumerate(hws) if any(hw) 
                 and st_cl==hw[2] and str(i)+',' in st_comp]
            
            for j,i in enumerate(lis):
                print(f"""Sr no. : {j+1} | Topic : {i[1]} | Subject : {i[2]} | Teacher : {i[4]} | Due date : {i[5]} |\n""")   
        elif ch=='3':
            
            lis=[[i]+hw for i,hw in enumerate(hws) if any(hw) 
                 and st_cl==hw[2] and str(i)+',' not in st_comp]
            for j,i in enumerate(lis):
                if datetime.strptime(i[5],'%Y-%m-%d') <= datetime.now() :
                    pend='OverDue '
                else: pend='Time remaining'
                
                print(f"""Sr no. : {j+1} | Topic : {i[1]} | Subject : {i[2]} | Teacher : {i[4]} | Due date : {i[5]} | {pend} |\n""")
        elif ch=='4':
            lis=[hw+['OverDue'] for i,hw in enumerate(hws) if any(hw) 
                 and st_cl==hw[2] and str(i)+',' not in st_comp 
                 and  datetime.strptime(hw[4],'%Y-%m-%d') <= datetime.now()]
            pend='OverDue'
            for j,i in enumerate(lis,1):
                
                print(f"""Sr no. : {j} | Topic : {i[0]} | Subject : {i[1]} | Teacher : {i[3]} | Due date : {i[4]} | {pend} |\n""")
                
                
        elif ch=='5':
            print("Returning to student menu")
            break
        else:
            print("Invalid input")
        if not lis:
            print("There is no home work")
        input('Please print enter to continue')
  
          
def mark_done(stu_dat):
    st_id,st_name,st_cl,st_comp=stu_dat
    with open('homework.csv','r',newline='') as f:
        reader = csv.reader(f)
        hws= list(reader)
            
    lis=[[i]+hw for i,hw in enumerate(hws) if any(hw) and st_cl==hw[2] 
         and str(i)+',' not in st_comp]
    if len(lis)==0 :
        print('No pending hw. Yay!')
        return 0,stu_dat 
    for j,i in enumerate(lis):
        if datetime.strptime(i[5],'%Y-%m-%d') <= datetime.now() :
            pend='OverDue '
        else: pend='Time remaining'
                
        print(f"""Sr no. : {j+1} | Topic : {i[1]} | Subject : {i[2]} | Teacher : {i[4]} | Due date : {i[5]} | {pend} |\n""")
    while True:
        try:
            ch= int(input('Enter which hw to make complete  '))
            if 0<ch<=len(lis)+1:
                break
            else:
                print("Entered value is greater than no. of hws pending")
        except ValueError:
            print('Invalid input. Entered value is not a nunmber')
    srno = lis[ch-1][0]
    st_comp+=str(srno)+','
    return 1,(st_id,st_name,st_cl,st_comp)



