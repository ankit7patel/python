#object -oriented
#class---->user defined datatype ,bkue print of object...
#attribute-->datmember


#real entity-->create object

#class--> it is aa user difine data type, to solve real world proble
#we need to define a class according to our requirement
#class:Employee
#    data member/attribute-->name,eid,salary,dep,des...etc
#   function/behaviour--> salary(),promotion(),tranfer()

    

#object---> it is a class varible(object)


'''
WAP to create a class named employee having attribute
name,eid,salary,dep,des,promotion
behaviour:salary(),promotion(),display(),change_dep()

#behaviour can modify attribute.


class Employee:
     def __init__(self):
        self.name=input("enter name:")
        self.eid=int(input("enter eid:"))
        self.salary=int(input("enter salary:"))
        self.dep=input("enter dep:")
        self.working_days=int(input("enter working days:"))
    def display(self):
        print("name:",self.name)
        print("sal:",self.salary)
        print("dep:",sete.dep)
        print("eid:",self.eid)
        print("working days:",self.working_days)

e1=Employee()
e2=Employee()
e2.display()

class Employee:
    def __init__(self):  # constructor
        self.name = input("Enter name: ")
        self.eid = int(input("Enter eid: "))
        self.salary = int(input("Enter salary: "))
        self.dep = input("Enter dep: ")
        self.working_days = int(input("Enter working days: "))

    def display(self):  #self =e2
        print("Name:", self.name)
        print("Employee ID:", self.eid)
        print("Salary:", self.salary)
        print("Department:", self.dep)
        print("Working days:", self.working_days)

e1 = Employee()
e2 = Employee()
e1.display()  # You need to call the display method using parentheses

    
class Employee:
    def __init__(self,nm,eid,sal,dep,w):  # constructor
        self.name = nm
        self.eid = eid
        self.salary = sal
        self.dep = dep
        self.working_days = w

        
     def display(self):  #self =e2 
        print("Name:", self.name)
        print("Employee ID:", self.eid)
        print("Salary:", self.salary)
        print("Department:", self.dep)
        print("Working days:", self.working_days)
    

e1 = Employee("anku",101,74000,"HR",250)
e2 = Employee()
e1 = display()
'''


#WAP RETURMINT HIGHTEST AMONG 3 NUMBER USING CLASS HIGHTEST
# WAP TO SWAP SUNIG TO TO NUMBER SWAP PROGRAM

#ques-->1
'''
class highest:
    def __init__(self,n1,n2,n3):
        self.num1 = n1
        self.num2 = n2
        self.num3 = n3

        
        if n1 > n2 and n1 > n3:
            print("highest val:" , n1)

        elif n2 > n1 and n2 > n3:
            print("highest val:" , n2)
        else :
            print(" highest val:",n3)
h = highest(11,33,99)

#que---->1
class highest:
    def __init__(self,a,b,c):
        self.n1=a
        self.n2=b
        self.n3=c

    def high(self):
        if self.n1>self.n2 and self.n1>self.n3:
            print(self.n1,"highest")
        elif self.n2>self.n1 and self.n2>self.n3:
            print(self.n2,"highest")
        else:
            print(self.n3,"highest")
h = highest(98,97,34)
h.high()



class Swap:
    def __init__(self,a,b):
        self.n1=a
        self.n2=b
    def swap(self):
        self.n1,self.n2=self.n2,self.n1
    def display(self):
        print("n1-->",self.n1)
        print("n2-->",self.n2)
    
s=Swap(11,22)
s.display()
s=Swap()
s.display()
'''
class Swap:
    def __init__(self, a,b):
        self.n1 = a
        self.n2 = b
    
    def swap(self):
        self.n1,self.n2=self.n2,self.n1
    
    def display(self):
        print("n1-->", self.n1)
        print("n2-->", self.n2)

s=Swap(11, 22)
s.display()
s.swap()
s.display()


            
        
        






                                

    














