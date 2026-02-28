import json
#commands list
command = ["help", "version", "greething", "exit", "add", "stats", "all", "delete"]

#all function
def save_data_employees():
    with open("database.json", "w", encoding="utf-8") as files:
        json.dump(employees, files, indent=4, ensure_ascii=False)
    print('-- System "Jimini": Saved to database.json')
def load_data_employees():
    global employees
    try:
        with open("database.json", "r", encoding="utf-8") as files:
            employees = json.load(files)
            print('-- System "Jimini": Database loaded succesfully')
    except FileNotFoundError:
        print('-- System "Jimini": Database mot found')
    except json.JSONDecodeError:
        print('-- System "Jimini": Error reading file')
def add_employee(name, salary:float = 0):
    name_capitalize = name.capitalize()
    local_enployee = {"name": name_capitalize, "salary": salary}
    employees.append(local_enployee)
    return local_enployee
def get_stats(employees_list: list):
    number_employee = 0
    for item in employees_list:
        if item["name"]:
            number_employee += 1
    total_salary = sum(item["salary"] for item in employees_list)
    average_salary = total_salary/number_employee
    return f"Number of employees: {number_employee},Total salary: {total_salary} and Average salary: {average_salary}"
def say_hello():
    print('===Welcom in System "Jimini"===')
    print('The "Kasper corp" welcomes you in system "Jimini"')
    print('Type "help" if you want see all list commands')
    print("")
def remove_employee(name_to_delete: str):
    global employees
    employees = [emp for emp in employees if emp["name"].lower() != name_to_delete.lower()]
    save_data_employees()
    print(f'-- System "Jimini": Employee {name_to_delete.capitalize()} removed')

#all employees
employees = []
load_data_employees()

say_hello()

while True:#infinite loop
    #input user
    user_employees = input("[user:]")

    if user_employees in command:
        if user_employees == "help":#help command
            print("List commands:")
            print("greething - starter greething")
            print("version - system version")
            print("add - add employee")
            print("stats - every stats all employees")
            print("all - all employees")
            print("delete - delete employee")
            print("exit - exit from system")

        if user_employees == "version":#version System + local update
            print("Version: 0.1")
            print("Bug fixes")
            print("Add Save data")

        if user_employees == "greething":#greething in loop
            say_hello()

        if user_employees == "add":#add in list emloyees
                #add element user
                user_add_name = input("(user_add)Type name employees: ")
                while True:
                    try:
                        user_add_salary = float(input("(user_add)Type salary employees: "))
                        break
                    except ValueError:
                        print("-- Error: please enter a number/float")
                
                #add element in function
                add_name_and_salary = add_employee(name=user_add_name, salary=user_add_salary)
                #print addes element
                print(f"New Employee: {employees[-1]}")
                save_data_employees()    
        if user_employees == "stats":#average salary, total salary and all number employees
            print(get_stats(employees_list=employees))

        if user_employees == "all":#print list
                print(employees)
        
        if user_employees == "delete":#Delete employee
            while True:
                user_delete = input("(user_delete)Type name employee: ")
                found_employees = False

                for emp in employees:
                    if emp["name"].lower() == user_delete.lower():
                        print(f"Employee:{user_delete} was delete")
                        remove_employee(user_delete)
                        found_employees = True
                        break
                
                if not found_employees:
                    print('-- System "Jimini": Employee not found')
                else:
                    break
            
        if user_employees == "exit":#exit and system
            break
    else:#If user inputs unkown command
       print("Operation: -- Not Found")
       print("Pleas enter the corrext query")
       print('Or type "help" if your confused')
       print("")

print("")
print("")
print('-- End work: System "Jimini"')
user_end = input()