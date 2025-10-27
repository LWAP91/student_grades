# THE WRITTING APPLICATION:

import csv

# Defining the writting function
def write_grades():

# Setting the file name where the students grade will be saved.
    filename = "grades.csv"
    
# Asking the instructor to enter how many students' grade will be recorded. 
    num_students = int(input("Enter the number of students: "))
    
# Openning the file in write mode and write header
    with open(filename, mode='w', newline='') as file:
        writer = csv.writer(file)
        
# Writting the header row to the CVS file.
        writer.writerow(["First Name", "Last Name", "Exam 1", "Exam 2", "Exam 3"])
        
# Using for ...in Loop to get student informations.
        for i in range(num_students):

# Printing the informations for each student.
            print(f"\nStudent {i + 1}:")
            first_name = input("Enter first name: ")
            last_name = input("Enter last name: ")
            exam1 = int(input("Enter Exam 1 grade: "))
            exam2 = int(input("Enter Exam 2 grade: "))
            exam3 = int(input("Enter Exam 3 grade: "))
            
# Writing the student record
            writer.writerow([first_name, last_name, exam1, exam2, exam3])
    
    print(f"\nGrades have been saved to {filename}.")

# Calling the writting function
write_grades()

# THE READING APPLICATION:

import csv

# Defining the reading function
def read_grades():

#Setting the filename we want to read and opening it in ready mode.
    filename = "grades.csv"
    
    with open(filename, mode='r', newline='') as file:
        reader = csv.reader(file)
        
# Reading the header row.
        header = next(reader)
        
# Printing the header row.
        print(f"{header[0]:<12} {header[1]:<12} {header[2]:<7} {header[3]:<7} {header[4]:<7}")
        print("-" * 50)
        
# Reading each student record
        for row in reader:
            first_name, last_name, exam1, exam2, exam3 = row
            print(f"{first_name:<12} {last_name:<12} {exam1:<7} {exam2:<7} {exam3:<7}")

# Calling the reading function
read_grades()
