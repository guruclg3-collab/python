class employee:
    def__init__(self,id,name,salary,mobile):
    self.id=id
    self.name=name
    self.salary=salary
    self.mobile=mobile

    print("enter details of 5 employees\n")
    employee = []
    for i in range(5):

        print("\nemployee {1+1}:")
        id=int(input("enter user id :"))
        name=input("enter uder name :")
        salary=int(input("enter user salary:"))
        mobile=int(input("enter user mobile: "))
        emp =employee(id,name,salary,mobile)
        employee.append(emp)
        print()
    print("\n all the employee details")

    
    for imp in employee:

       print("id:",emp.id)
       print("name:",emp.name)
       print("salary:",emp.salary)
       print("mobile:",emp.mobile)
       print("---------------")
       search_id=int(input("\nenter the id u have to search :"))
       found = False
       for emp in employee:
           if emp.id==search_id:
                print("id:",emp.id)
                print("name:",emp.name)
                print("salary:",emp.salary)
                print("mobile:",emp.mobile)
                print("---------------")
                found = True
                break
           if not found:
               print("\n invalid id ")

             