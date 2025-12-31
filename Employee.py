employees={}

while True:
    print('\n1 .Add Employee')
    print('2.View Employees')
    print('3. Calculate salary with Bonus')
    print('4.exit ')


    choice=int(input('Enter your choice: '))
    if choice==1:
        emp_id = input('Enter Employee ID: ')

        name=input('Enter Name: ')
        salary=float(input('Enter your salary: '))
        employees[emp_id]={'name': name, 'salary':salary,}
        print('Employee Added Successfully')
    elif choice==2:
        if not employees:
            print('No employee records found')
        else:
            for emp_id, details in employees.items():
                print(emp_id,details['name'],details['salary'])
    elif choice==3:
        emp_id=int(input('Enter Employee id: '))
        if emp_id in employees:
            bonus = employees[emp_id]['salary']*0.10 
            total_salary=employees[emp_id]['salary']+bonus
            print('Total salary with bonus',total_salary)
        else:
            print('employees not found')
    elif choice==4:
        print('Exiting program')
        break
    else:
        print('Invalid choice')

