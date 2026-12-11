'''
Create a dictionary where:
• Keys = student names
• Values = marks (integer)
Write a menu-based program where user presses a key (ʼAʼ, ‘Bʼ, ‘Cʼ, ‘Dʼ) depending on
the operation they want to perform on the dictionary:
1. A - Add a student
2. B - Update marks
3. C - Search for a student
4. D - Display all students and marks
'''

# '0': {
#         "name": 'Demo',
#         "marks" : {
#             'Math':50,
#             'English':40,
#             'Computer':30,
#             'Science':50
#         },
#         "average":42.5
#     }


student = {}
roll_Number=0
def add():
    name = input("Enter the Student Name : ")
    mark1 = int(input("Enter the marks of Maths : "))
    mark2 = int(input("Enter the marks of English : "))
    mark3 = int(input("Enter the marks of Computer : "))
    mark4 = int(input("Enter the marks of Science : "))

    roll_no = roll_Number+1

    data = {
        "name": name,
        "marks": {
            'Math': mark1,
            'English': mark2,
            'Computer': mark3,
            'Science': mark4
        },
        "average": round((mark1 + mark2 + mark3 + mark4) / 4, 2)
    }

    student.setdefault(roll_no, data)
    print(f"\nStudent {roll_no} added successfully:")
    print(student[roll_no])

def roll_fetch():
     roll= int(input("Enter the Student's Roll No : "))
     if roll not in student:
            print("Roll number NOT Exist!")
            return None
     return roll 

def update():
    roll=roll_fetch()
    if roll==None:
        return

    subjects = {
        '1': 'Math',
        '2': 'English',
        '3': 'Computer',
        '4': 'Science'
    }

    while True:
        print("\nPress 1 for update marks of Math")
        print("Press 2 for update marks of English")
        print("Press 3 for update marks of Computer")
        print("Press 4 for update marks of Science")
        print("Press 5 for Exit and Save Marks")
        
        x = input("Press key : ").strip()

        if x == '5':
            all_marks = student[roll]['marks'].values()
            student[roll]['average'] = round(sum(all_marks) / len(all_marks), 2)
            print("Marks aur Average Save Successfully :", student[roll])
            break

        elif x in subjects:
            sub_name = subjects[x]
            old_marks = student[roll]['marks'][sub_name]
            markupdate = int(input(f"Enter Update Marks for {sub_name} (before {old_marks}): "))
            
            student[roll]['marks'][sub_name] = markupdate
            print(f"{sub_name} Marks Update Successfully!")

        else:
            print("Enter Number is INVALID Choose Correct Number.")

def delete():
    roll = roll_fetch()
    if roll is None:
        return

    if roll in student:
        removed_student = student.pop(roll)
        print(f"Roll No {roll} ({removed_student['name']}) delete ho gaya!")
    else:
        print("Roll number nahi mila!")

def search():
    roll = roll_fetch()
    if roll is None:
     return
    student_roll=roll
    student_name=student[roll]['name']
    student_mark=student[roll]['marks']
    print("\n=====================================") 
    print("Student Name :  ",student_name)
    print("Student Roll No. :  ",student_roll)
    print("Student Marks :  \n",student_mark)

def all():
    if not student:
        print("No Student Found!")
        return

    print("-" * 80)
    print(f"{'Roll':<8} {'Name':<25}  {'Math':<8} {'Eng':<8} {'Comp':<8} {'Sci':<8} {'Avg':<8}")
    print("-" * 80)

    for roll, info in student.items():
        m = info['marks']
        print(f"{roll:<8} {info['name']:<25}  {m['Math']:<8} {m['English']:<8} {m['Computer']:<8} {m['Science']:<8} {info['average']:<8}")

    print("-" * 80)

while True:
    print("\nPress 1 for Add a Student")
    print("Press 2 for Update Marks of Student")
    print("Press 3 for Search a Student")
    print("Press 4 for Delete a Student")
    print("Press 5 for Show Student's Record")
    print("Press 6 for Exit")
    x=int(input("\nPress a Number : "))

    match x:
        case 1:
            add()
        case 2:
            update()
        case 3:
            search()
        case 4:    
            delete()
        case 5:
            all()
        case 6:
            print("\nThankyou for Visit this program")
            break
        case _:
            print('\n INVALID Choice\nPlease choose Below a Number')            