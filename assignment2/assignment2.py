import csv
import os
import custom_module 
from datetime import datetime


# Task 2
def read_employees():
    dict_employee = {}
    lst = []
    header = True
    try:
        with open('../csv/employees.csv','r') as file:
            reader = csv.reader(file)
            for row in reader:
                if header:
                    dict_employee["fields"] = row
                    header = False
                else: 
                    lst.append(row)
            
            dict_employee["rows"] = lst
    
    except Exception as e:
        import traceback;
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
    
    return dict_employee

employees=read_employees()
print(employees)

# Task 3
def column_index(col):
    return (employees["fields"].index(col))

employee_id_column=column_index("employee_id")


# Task 4
def first_name(row_num):
    first_name_column = column_index("first_name")
    requested_row = employees["rows"][row_num][first_name_column]
    return requested_row

# Task 5

def employee_find(employee_id):

    def employee_match(row):
        return int(row[employee_id_column]) == employee_id

    matches=list(filter(employee_match, employees["rows"]))
    return matches 

# Task 6
def employee_find_2(employee_id):
    matches = list(filter(lambda row : int(row[employee_id_column]) == employee_id , employees["rows"]))
    return matches

# Task 7

def sort_by_last_name():
    employees["rows"].sort(key=lambda row: row[column_index("last_name")])
    return employees["rows"]

# Task 8

def employee_dict(row):
    
    new_dict = {}
    
    for i in range(len(employees["fields"])):
        if employees["fields"][i] != "employee_id":
            new_dict[employees["fields"][i]] = row[i]
    return new_dict

# Task 9

def all_employees_dict():
    all_emp_dict = {}
    for row in employees["rows"]:
        employee_id = row[employee_id_column]
        all_emp_dict[employee_id] = employee_dict(row)
    return all_emp_dict

print(all_employees_dict())

# Task 10

def get_this_value():
    return os.getenv("THISVALUE")

# Task 11
def set_that_secret(new_secret):
    custom_module.set_secret(new_secret)

set_that_secret("lizard")
print(custom_module.secret)

# Task 12
def read_minutes():
    minutes1={}
    minutes2={}
    try:
        with open('../csv/minutes1.csv','r') as f1, \
            open('../csv/minutes2.csv','r') as f2:
            reader1 = csv.reader(f1)
            reader2 = csv.reader(f2)

            def helper(reader):
                minutes = {}
                row_list = []
                header = True

                for row in reader:
                    if header:
                        minutes["fields"] = row
                        header = False
                    else: 
                        row_list.append(tuple(row))
                    
                minutes["rows"] = row_list
                return minutes
        
            minutes1= helper(reader1)
            minutes2= helper(reader2)

    
    except Exception as e:
        import traceback;
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")

    
    return minutes1, minutes2

minutes1, minutes2 = read_minutes()
print (minutes1)
print (minutes2)

# Task 13
def create_minutes_set():
    set1 = set(minutes1["rows"])
    set2 = set(minutes2["rows"])
    single_set = set1.union(set2)
    return single_set
    
minutes_set = create_minutes_set()


# Task 14
def create_minutes_list():
    minutes_list = []
    minutes_list = list(minutes_set)
    mapped_list = map(lambda x: (x[0], datetime.strptime(x[1], "%B %d, %Y")), minutes_list)
    return list(mapped_list)
    
minutes_list = create_minutes_list()
print(minutes_list)

#Task 15

def write_sorted_list():
    sorted_list = sorted(minutes_list, key=lambda x: x[1])
    mapped_sorted = map(lambda x: (x[0], datetime.strftime(x[1], "%B %d, %Y")), sorted_list)
    converted_list = list(mapped_sorted)
    try:
        with open('./minutes.csv','w', newline='') as file:
            writers = csv.writer(file)
            writers.writerow(minutes1["fields"]) 
            writers.writerows(converted_list)    
    except Exception as e:
        import traceback;
        trace_back = traceback.extract_tb(e.__traceback__)
        stack_trace = list()
        for trace in trace_back:
            stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
        print(f"Exception type: {type(e).__name__}")
        message = str(e)
        if message:
            print(f"Exception message: {message}")
        print(f"Stack trace: {stack_trace}")
    
    return converted_list
