# list topic
'''
numerals  sequence
          list
          tuple
          string

-> it is a sequence datatype.
-> it is a ordered data type.

-> here we insert multiple object (data) with a single reference (variable).

-> representation

-> zero base indexing (positive as well as negative)

------> 0,1,2,3,4
------> -1,-2,-3,-4,

-> it is a mutable datatype
-> list is slower then tuple

->slicing --> string, tuple , list


lis=[ 22,28,84,64,93] # lis in 5  element
student=["ankur", 23 , " science" , " 7 c kasturba nagar"] # 4 element

print(type(lis))
print(lis)
print(student)

print("student stream",student[3])#student[1],student[0]  add indexing

student[2]="maths"  #indexing change methord
print("student stream",student[-2] ,student[-3],student[-1])




#->slicing --> string, tuple , list

lis=[22,2,5,"RAM",3.2,84,"then",83,64.848]#n-1
print(lis[3:8])
print(lis[-6:-2])
print(lis[6:2:-1]) #revers indexing then -1
print(lis[-3:6:-1])# nagetive




lis=[22,2,5,"Apple",3.2,84,"banana",83,64.848]
sl1=lis[3:8]
print(sl1)

sl6=lis[1::3]  # 3 jump 
print(sl6)

a=lis[:4] # list can be concatenated
b=lis[7:]
c=a+b
print(c)

lis[3]="pineapple"
print(lis)



#---------------function()-------------------------
#    {append , extend(), index()}
 # append(value)


lis.append("end of list")
print(lis)
# print(a) #None

lis.extend([72,91,2,4,41,1244,124,216,])
lis.append([219,10948,1480,932,9238,])
print(lis)


#extend vs append
#extend ---> only iterable, each element get seperate index
#append --> oany value, only one extra index




# WAP to create a list  with n even alement

#n--> user defind 


n=int(input("enter range:"))
lis=[]
while n>0:
    num=int(input("enter a no:"))
    if num%2==0:
       lis.append(num)
       n=n-1
       
print(lis)'''

lis=[22,2,5,"RAM",3.2,84,"then",83,64.848]#n-1
print(lis[3:8])
print(lis[-6:-2])
print(lis[6:2:-1]) #revers indexing then -1
print(lis[-3:6:-1])# nagetive

        




























