import os
import msvcrt

# ---------------- ADMIN LOGIN SETUP ---------------- #

def createAdmin():
    if not os.path.exists("admin.txt"):
        f = open("admin.txt", "w")
        f.write("admin\tadmin123")
        f.close()

def adminLogin():
    os.system('cls')
    print("------ ADMIN LOGIN ------")
    u = input("Enter Username: ")
    p = input("Enter Password: ")

    f = open("admin.txt","r")
    user,pswd = f.read().split("\t")
    f.close()

    if u==user and p==pswd:
        print("Login Successful ✅")
        return True
    else:
        print("Invalid Admin ❌")
        return False

# ---------------- EMPLOYEE LOGIN ---------------- #

def empLogin():
    os.system('cls')
    print("------ EMPLOYEE LOGIN ------")
    eid = input("Enter Employee ID: ")
    ps = input("Enter Password: ")

    if not os.path.exists("login.xls"):
        print("No employees registered!")
        return None

    f = open("login.xls","r")
    for i in f.readlines():
        id,pwd = i.strip().split("\t")
        if eid==id and ps==pwd:
            print("Login Successful ✅")
            return eid
    print("Invalid Login ❌")
    return None

# ---------------- AUTO ID ---------------- #

def autoID():
    if not os.path.exists("autoID.xls"):
        return 1001
    f = open("autoID.xls","r")
    ids = [int(i.strip()) for i in f.readlines()]
    f.close()
    return max(ids)+1

# ---------------- ADD EMPLOYEE WITH PASSWORD ---------------- #

def AddEmployee():
    os.system('cls')
    eid = autoID()
    print("Employee ID:",eid)
    name = input("Name: ")
    dept = input("Dept: ")
    city = input("City: ")
    sal = input("Salary: ")
    pwd = input("Create Password: ")

    f = open("employee.xls","a+")
    f.write(f"{eid}\t{name}\t{dept}\t{city}\t{sal}\n")
    f.close()

    f = open("login.xls","a+")
    f.write(f"{eid}\t{pwd}\n")
    f.close()

    f = open("autoID.xls","a+")
    f.write(str(eid)+"\n")
    f.close()

    print("Employee Added Successfully ✅")

# ---------------- SALARY CALCULATION ---------------- #

def salaryCalc(eid):
    f = open("employee.xls","r")
    for i in f.readlines():
        id,name,dept,city,sal = i.strip().split("\t")
        if eid==id:
            sal = float(sal)
            bonus = sal * 0.10
            total = sal + bonus
            print("\nSalary Details")
            print("Base Salary:",sal)
            print("Bonus (10%):",bonus)
            print("Total Salary:",total)
    f.close()

# ---------------- ADMIN MENU ---------------- #

def adminPanel():
    while True:
        os.system('cls')
        print("------ ADMIN PANEL ------")
        print("1 Add Employee")
        print("2 Show Employees")
        print("3 Exit")
        ch = msvcrt.getch().decode()

        if ch=='1':
            AddEmployee()
        elif ch=='2':
            showEmployee()
        elif ch=='3':
            break
        input("\nPress Enter...")

# ---------------- EMPLOYEE PANEL ---------------- #

def employeePanel(eid):
    while True:
        os.system('cls')
        print("------ EMPLOYEE PANEL ------")
        print("1 View Salary")
        print("2 Logout")
        ch = msvcrt.getch().decode()

        if ch=='1':
            salaryCalc(eid)
        elif ch=='2':
            break
        input("\nPress Enter...")

def salaryCalc(eid):
    if not os.path.exists("employee.xls"):
        print("No Employee File Found")
        return

    f = open("employee.xls","r")
    for i in f.readlines():
        id,name,dept,city,sal = i.strip().split("\t")
        if eid == id:
            basic = float(sal)

            da  = basic * 0.12     # 12% DA
            hra = basic * 0.20     # 20% HRA

            gross = basic + da + hra

            print("\n------ Salary Slip ------")
            print("Employee ID :", id)
            print("Name        :", name)
            print("Department  :", dept)
            print("City        :", city)
            print("--------------------------")
            print("Basic Salary :", basic)
            print("DA (12%)     :", da)
            print("HRA (20%)    :", hra)
            print("--------------------------")
            print("Gross Salary :", gross)
    f.close()


# ---------------- SHOW EMPLOYEE (Your Original) ---------------- #

def showEmployee():
    os.system('cls')

    if not os.path.exists("employee.xls"):
        print("No Records Found!")
        return

    f = open("employee.xls", "r")
    data = []

    for line in f.readlines():
        eid, name, dept, city, sal = line.strip().split("\t")
        data.append([eid, name, dept, city, float(sal)])

    f.close()

    # Sort by Salary (Highest first)
    data.sort(key=lambda x: x[4], reverse=True)

    print("\n" + "-" * 78)
    print("{:<10} {:<20} {:<15} {:<15} {:>10}".format(
        "EmpID", "Name", "Dept", "City", "Salary"))
    print("-" * 78)

    total_salary = 0
    dept_summary = {}

    for row in data:
        eid, name, dept, city, sal = row
        total_salary += sal

        if dept not in dept_summary:
            dept_summary[dept] = sal
        else:
            dept_summary[dept] += sal

        print("{:<10} {:<20} {:<15} {:<15} {:>10}".format(
            eid, name, dept, city, int(sal)))

    print("-" * 78)
    print("Total Salary of All Employees :", int(total_salary))

    print("\nDepartment Wise Salary Summary")
    print("-" * 40)
    for d in dept_summary:
        print("{:<15} : {:>10}".format(d, int(dept_summary[d])))




# ---------------- MAIN MENU ---------------- #

createAdmin()

while True:
    os.system('cls')
    print("===== Employee System =====")
    print("1 Admin Login")
    print("2 Employee Login")
    print("3 Exit")

    ch = msvcrt.getch().decode()

    if ch=='1':
        if adminLogin():
            adminPanel()
        input("\nPress Enter...")
    elif ch=='2':
        eid = empLogin()
        if eid:
            employeePanel(eid)
        input("\nPress Enter...")
    elif ch=='3':
        break
