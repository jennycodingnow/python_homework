#Task 3
import csv

def read_employees():
    name_lst = []
    name_with_e = []


    with open('../csv/employees.csv','r') as file:
        reader = csv.reader(file)
        next (reader)  #This skip the header row
        name_lst = [row[1]+" "+row[2] for row in reader]
        # print (name_lst)

        name_with_e = [name for name in name_lst if "e" in name]
        print(name_with_e)


    return name_with_e
employees=read_employees()
print(employees)