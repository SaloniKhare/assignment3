#NAME-Saloni Khare
#ENROLLMENT -0103AL231177

import random
import os
from datetime import datetime

users_file="users.txt"
admins_file="admins.txt"
questions_file="questions.txt"
scores_file="scores.txt"

def ensure_file_exists(filename):
    if not os.path.exists(filename):
        with open(filename,"w") as f:
            pass 

def load_users():
    users={}
    ensure_file_exists(users_file)
    with open(users_file,"r") as f:
        for line in f:
            username,password,name,enrollment,email,branch,year,contact=line.strip().split("|")
            users[username]={
                    "password":password,
                    "name":name,
                    "enrollment":enrollment,
                    "email":email,
                    "branch":branch,
                    "year":year,
                    "contact":contact
                }
    return users

def save_users(users):
    with open(users_file,"w") as f:
        for username,info in users.items():
            f.write(f"{username}|{info['password']}|{info['name']}|{info['enrollment']}|"
                    f"{info['email']}|{info['branch']}|{info['year']}|{info['contact']}\n")

def load_admins():
    admins={}
    ensure_file_exists(admins_file)
    with open(admins_file,"r") as f:
        for line in f:
            username,password,name=line.strip().split("|")
            admins[username]={"password": password,"name":name}
    return admins

def save_admins(admins):
    with open(admins_file,"w") as f:
        for username,info in admins.items():
            f.write(f"{username}|{info['password']}|{info['name']}\n")


def register_user():
    users=load_users()
    username=input("Enter username: ")
    if username in users:
        print("Username already exists!")
        return
    password=input("Enter password: ")
    name =input("Enter your full name: ")
    enrollment=input("Enter enrollment number: ")
    email=input("Enter email: ")
    branch=input("Enter branch: ")
    year=input("Enter current year: ")
    contact=input("Enter contact number: ")
    users[username] = {
        "password": password,
        "name": name,
        "enrollment": enrollment,
        "email": email,
        "branch": branch,
        "year": year,
        "contact": contact
    }
    save_users(users)
    print("Registration successful!\n")


def register_admin():
    admins=load_admins()
    username=input("Enter admin username: ")
    if username in admins:
        print("Admin username already exists!")
        return
    password=input("Enter admin password: ")
    name=input("Enter admin name: ")
    admins[username]={"password": password, "name": name}
    save_admins(admins)
    print("Admin registered successfully!\n")


def login():
    print("\n#### LOGIN ####")
    username=input("Enter username: ")
    password=input("Enter password: ")
    admins=load_admins()
    if username in admins and admins[username]["password"]==password:
        print(f"Welcome Admin {admins[username]['name']}!\n")
        admin_menu(username)
        return None
    users=load_users()
    if username in users and users[username]["password"]==password:
        print(f"Welcome {users[username]['name']}!\n")
        return username
    else:
        print("Invalid credentials!\n")
        return None

def admin_menu(admin_name):
    while True:
        print("\n#### ADMIN MENU ####")
        print("1. Add Question")
        print("2. View Questions")
        print("3. Delete Question")
        print("4. Logout (Admin)")
        choice=input("Enter your choice: ")
        if choice=="1":
            add_question()
        elif choice=="2":
            view_questions()
        elif choice=="3":
            delete_question()
        elif choice=="4":
            print(f"Admin {admin_name} logged out.\n")
            break
        else:
            print("Invalid choice!")

def add_question():
    print("\n#### ADD QUESTION ####")
    category=input("Enter category (DSA/DBMS/PYTHON): ")
    question=input("Enter question: ")
    opt1=input("Option 1: ")
    opt2=input("Option 2: ")
    opt3=input("Option 3: ")
    answer=input("Enter correct answer (must match one of the options): ")
    with open(questions_file,"a") as f:
        f.write(f"{category}|{question}|{opt1}|{opt2}|{opt3}|{answer}\n")
    print("Question added successfully!\n")

def view_questions():
    if not os.path.exists(questions_file):
        print("No questions found!")
        return
    print("\n#### ALL QUESTIONS ####")
    with open(questions_file,"r") as f:
        for i, line in enumerate(f, start=1):
            print(f"{i}. {line.strip()}")
    print("\n")

def delete_question():
    if not os.path.exists(questions_file):
        print("No questions found!")
        return
    view_questions()
    lines=open(questions_file).readlines()
    q_no=input("Enter question number to delete: ")

    if not q_no.isdigit() or int(q_no) < 1 or int(q_no) > len(lines):
        print("Invalid question number!")
        return
    del lines[int(q_no)-1]
    with open(questions_file,"w") as f:
        f.writelines(lines)
    print("Question deleted successfully!\n")

def load_questions(category):
    questions=[]
    if not os.path.exists(questions_file):
        print("No questions found!")
        return questions
    with open(questions_file,"r") as f:
        for line in f:
            parts=line.strip().split("|")
            if len(parts)==6:
                q_category,q_text, opt1,opt2,opt3, ans = parts
                if q_category.lower()==category.lower():
                    questions.append({
                        "question":q_text,
                        "options": [opt1, opt2, opt3],
                        "answer":ans
                    })
    return questions

def attempt_quiz(username):
    print("\nSelect category:")
    print("1. DSA\n2. DBMS\n3. PYTHON")
    choice =input("Enter choice: ")
    category_map={"1": "DSA", "2": "DBMS", "3": "PYTHON"}
    category=category_map.get(choice)
    if not category:
        print("Invalid category!")
        return
    questions = load_questions(category)
    if not questions:
        print("No questions available for this category.")
        return
    random.shuffle(questions)
    selected_questions=questions[:min(len(questions), 10)]  
    score=0
    for i,q in enumerate(selected_questions,start=1):
        print(f"\nQ{i}. {q['question']}")
        options=q['options'][:]
        random.shuffle(options)
        for j, opt in enumerate(options,start=1):
            print(f"{j}. {opt}")
        ans=input("Your answer (1/2/3): ")
        if ans.isdigit() and 1 <= int(ans) <= len(options):
            if options[int(ans)-1].lower()==q['answer'].lower():
                score+=1
    print(f"\n You scored {score}/{len(selected_questions)}")

    with open(scores_file, "a") as f:
        f.write(f"{username}|{category}|{score}/{len(selected_questions)}|{datetime.now()}\n")

def view_profile(username):
    users=load_users()
    info=users.get(username)
    if info:
        print("\n#### PROFILE ####")
        print(f"Name:{info['name']}")
        print(f"Username: {username}")
        print(f"Enrollment:{info['enrollment']}")
        print(f"Email:{info['email']}")
        print(f"Branch:{info['branch']}")
        print(f"Year:{info['year']}")
        print(f"Contact: {info['contact']}")
        print("\n")

def update_profile(username):
    users=load_users()
    if username not in users:
        print("User not found!")
        return
    name=input("Enter new name: ")
    contact=input("Enter new contact: ")
    users[username]["name"]=name
    users[username]["contact"]=contact
    save_users(users)
    print("Profile updated successfully!\n")

def view_scores(username):
    print("\n#### YOUR SCORES ####")
    if not os.path.exists(scores_file):
        print("No scores yet!")
        return
    with open(scores_file, "r") as f:
        for line in f:
            uname,category,marks, dt = line.strip().split("|")
            if uname==username:
                print(f"{category}: {marks} ({dt})")
    print("\n")

def main():
    while True:
        print("\n##### QUIZ APP #####")
        print("1. Register User")
        print("2. Register Admin")
        print("3. Login")
        print("4. Exit")
        choice=input("Enter your choice: ")
        if choice =="1":
            register_user()
        elif choice=="2":
            register_admin()
        elif choice=="3":
            username=login()
            if username:
                while True:
                    print("\n#### USER MENU ####")
                    print("1. Attempt Quiz")
                    print("2. View Scores")
                    print("3. Update Profile")
                    print("4. View Profile")
                    print("5. Logout")
                    sub= input("Enter choice: ")
                    if sub=="1":
                        attempt_quiz(username)
                    elif sub=="2":
                        view_scores(username)
                    elif sub=="3":
                        update_profile(username)
                    elif sub=="4":
                        view_profile(username)
                    elif sub =="5":
                        print("Logged out!\n")
                        break
                    else:
                        print("Invalid choice!")
        elif choice=="4":
            print("Goodbye!")
            break
        else:
            print("Invalid input!")
if __name__=="__main__":
    main()
3