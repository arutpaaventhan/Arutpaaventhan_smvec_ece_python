name = input("Enter name: ")
emp_id = int(input("Enter employee ID: "))
sal = float(input("Enter salary: "))
employee = (name,emp_id,sal)
name,emp_id,sal = employee
up_sal = sal*0.1
u = up_sal+sal
new_emp = (name,emp_id,u)
print(new_emp)
