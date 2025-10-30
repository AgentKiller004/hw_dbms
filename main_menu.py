from student_menu import *
from teach_menu import *
from login import *
from ad_menu import *
import csv

import os

def boot_files():
    files = {
'student.csv': ['student_id', 'student_pass', 'stu_name', 'class', 'list_comp'],
'teacher.csv': ['teach_id', 'teach_pass', 'teach_class', 'subject'],
'homework.csv': ['homework_topic', 'subject', 'class', 'teacher', 'due_date', 'no_of_comp']
    }

    for filename, header in files.items():
        if not os.path.exists(filename):
            with open(filename, 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(header)
   
            
def normalize_csv(file_name):
    with open(file_name, newline='') as f:
        reader = csv.reader(f)
        rows = list(reader)
    with open(file_name, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(rows)
        

def main_menu():
    boot_files()
    banner = r"""
 _    _   ____   __  __  ______ __          __  ____   _____   _  __     _    _  _    _  ____  
| |  | | / __ \ |  \/  ||  ____|\ \        / / / __ \ |  __ \ | |/ /    | |  | || |  | ||  _ \ 
| |__| || |  | || \  / || |__    \ \  /\  / / | |  | || |__) || ' /     | |__| || |  | || | | |
|  __  || |  | || |\/| ||  __|    \ \/  \/ /  | |  | ||  _  / |  <      |  __  || |  | || |< <
| |  | || |__| || |  | || |____    \  /\  /   | |__| || | \ \ | . \     | |  | || |__| || |_| |
|_|  |_| \____/ |_|  |_||______|    \/  \/     \____/ |_|  \_\|_|\_\    |_|  |_| \____/ |____/ 
"""
    print(banner)
    while True:
        print('\n\n\n-----------------Main Menu --------------------------')
        print("1. Admin login")
        print("2. Teacher login")
        print("3. Student login")
        print("4. Exit ")
        
        choice=input('Enter you choice (1-4):').strip()
        if choice == '1':
            ad_id=input('Enter Admin Id: ')
            ad_pass=input('Enter Admin password: ')
            if ad_id=='1413@@abc' and ad_pass=='1413@@abc':
                print("Logged in succesfully as an Admin")
                ad_menu()
            else : 
                print('Invalid ID or Password')
        
        
        elif choice == '2':
            teach_dat=login('teacher.csv')
            if teach_dat==1:
                pass
            else:
                print('You are succesfully logged in as a teacher ')
            
                teach_dat=[teach_dat[0],teach_dat[2].split(","),teach_dat[3]]
                print(teach_dat)
                teach_menu(teach_dat)
        
        
        elif choice == '3':
            stu_data_full = login('student.csv')
            if stu_data_full==1:
                continue
            else:
                print('You are succesfully logged in as a student')
            
            stu_data_imp=(stu_data_full[0],stu_data_full[2],stu_data_full[3],stu_data_full[4])
            flag , stu_data_imp = stu_menu(stu_data_imp)
            
            
            
            if flag!= 0 :
                with open('student.csv','r',newline='') as f :
                    read=csv.reader(f)
                    
                
                    q=stu_data_full.copy()
                    q.pop()
                    q.append(stu_data_imp[-1])
                    
                    #print(q)
                    students=[r for r in read ]
                    fl=0
                    for i in students:
                        if i[0]==stu_data_full[0]:
                            break
                        fl+=1
                    #print(fl)                   
                    students[fl]=q
                    
                    #print(students)
                with open('student.csv','w',newline='') as f :
                    writer=csv.writer(f,delimiter=',')
                    writer.writerows(students)
                    
        elif choice == '4':
            print('\n')
            print("Bye thank you for using HOMEWORK HUB ")
            break
        else:
            print("Invalid choice. Try again.")
        
        input("Please press enter to continue")
if __name__ == '__main__':
    main_menu()