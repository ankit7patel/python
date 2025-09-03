'''# function  1


#multiple function --  return

#function(),multiple value return

def create_list(lis,n):
    for i in range (n):
        num=int(input("enter no:"))
        lis.append(num)
    return lis,min(lis),max(lis),"finish"

l=[]
limit=int(input("enter no:"))
return_value=create_list(l,limit)
#print(create_list(l,limit))

print(return_value)



def create_list(a,n):
    for i in range (n):
        num=int(input("enter range:"))
        a.append(num)
    print(a)
l=[]
limit=int(input("enter no:"))
b=create_list(l,limit)
print(b)


#--------------------------->
#classfication onther basis usage/access
#build in f()
#classfication onther basis defination

#1) return + parameter
#2) return + No parameter
#3)  No return + parameter
#4)  No return +  No parameter

#WAP to find the average of n naumbers with the help of function add()
# return--> None

#add()-->  only addition


def add(n):
    sum=0
    for i in range(n):
        num=int(input("enter a no:"))
        sum=sum+num
    return sum
        

n=int(input("enter range:"))
a=add(n)
avg=a/n
print(avg



#multiple retrun value
#multiple retrun statement

def airthmetic(a,b):
    return a+b,a-b,a*b,a/b


#print(airthmetic(9,3))

a=airthmetic(9,3)
add,sub,multi,div=airthmetic(9,3) 
print(a)
print("add",a[0],add)
print("sub",a[1],sub)
print("multi",a[2],multi)
print("div",a[3],div)

'''
#WAP to find out highest number amoung 3 no:
 def great(a,b,c):
     if a>b and a>c
        return a
     elif b>c and b>a:
         return b
     else:
         return c
         print("done")


print("great(11,22,33)")
            
 



























#
