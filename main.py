from src.student_operations import (
    add_student,
    deactivate_student,
    remove_student,
    view_student_by_username,
    view_students,
)

print('-' * 30, "Student Management System", '-' * 30)
while True:
    print('\n Select an option:')
    print('1. Add a student')
    print('2. Deactivate a student')
    print('3. Remove a student')
    print('4. View all students')
    print('5. View a student')
    print('0. Exit')

    choice = input('Enter your choice: ').strip().lower()

    if choice in ('0', 'exit', 'quit'):
        print('Exiting the program.')
        break
    
    if choice == '1':
        add_student()
    
    elif choice == '2':
        deactivate_student()
    
    elif choice == '3':
        remove_student()
        
    elif choice == '4':
        view_students()
    elif choice == '5':
        view_student_by_username()
    else: 
        print('Invalid choice. Please try again.')