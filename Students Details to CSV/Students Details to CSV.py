import csv
import re
import os

CSV_FILE = 'students.csv'
FIELDNAMES = ['Name', 'Email', 'Phone', 'Course']


def is_valid_email(email):
   
    return '@' in email

def is_valid_phone(phone):
    
    return phone.isdigit() and len(phone) == 10


def get_valid_input(prompt, validator, error_message):
    
    while True:
        user_input = input(prompt).strip()
        if validator(user_input):
            return user_input
        else:
            
            print(error_message)

def get_student_details():
   
    name = input("Enter student name: ").strip()
  
    email = get_valid_input(
        prompt="Enter student email: ",
        validator=is_valid_email,
        error_message="Invalid email. Please try again.\n" 
    )

    phone = get_valid_input(
        prompt="Enter student phone number: ",
        validator=is_valid_phone,
        error_message="Invalid phone number. Please try again.\n"
    )

    course = input("Enter student course name: ").strip()
    
    return {
        'Name': name,
        'Email': email,
        'Phone': phone,
        'Course': course
    }

def save_to_csv(student_data):
  
    file_exists = os.path.exists(CSV_FILE)
    
    try:
        
        with open(CSV_FILE, mode='a', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        
            if not file_exists:
                writer.writeheader() 
         
            writer.writerow(student_data)
            
        print("Student details saved successfully!")
    
    except IOError as e:
        print(f"An error occurred while writing to the CSV file: {e}")


def main():
    
    while True:
        student_details = get_student_details()
        
        save_to_csv(student_details)
        
        while True:
            repeat = input("\n Do you want to add another student? (y/n): \n").strip().lower()
            if repeat in ('y', 'n'):
                break
            else:
                print("Invalid choice. Please enter 'y' for yes or 'n' for no.")
                
        if repeat == 'n':
            print("Exiting program. All data saved in students.csv")
            break

if __name__ == "__main__":
  main()