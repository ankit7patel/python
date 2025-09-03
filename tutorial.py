'''
lights=input("lights:")
if(lights=="red"):
    print("stop")
elif(lights=='green'):
    print('go')
elif(lights=='yellow'):
    print('look')
else:
    print('light id broken')


food= input("food: ")
made="yes" if  food =="cake" else "no"
print(made)


age=int(input("age:"))
adilt=int(input("adilt:"))
vote=("yes","no") [age<20] [adilt<14]
print(vote)


p=float(input("p:"))
r=float(input("r:"))
t=float(input("t:"))
si=p*r*t/100*12 #years in time
print(si)


a=float(input("a:"))
b=float(input("b:"))
sum=a+b
print(sum)


num=float(input("num:"))
num=num+20
print("numtotal:",num)


#type conversion
a=10
b=4.43
sum=a+b
print("normal:",sum)

a=int("10")
b=15.22
sum=a+b
print("int type:",sum)


a=45
a=str(a)
print("str:",type(a))

str1="hello"
str2="world"
finalstr=str1+str2
print( "sum:",len(finalstr))
print(finalstr)

str="for more information"
print(str[4:9])33

print(str[:])
print(str[-13:-1])
print(str[1:12:-1])
print(str[ : :-1])
print(str[ :3:-1])
print(len(str))


str="for more information"
print(str.endswith("on"))
print(str.capitalize())
print(str.replace("for","first"))
print(str.count("m"))
print(str.find("12
i"))
print("length of your str:",len(str))

str="f$r m$re inf$rmati$n"
print(str.count("$"))
print(str.find("i"))
'''
marks=float(input("enter student number:"))

if(marks>=90 and marks<=100):
    grade="A"
elif(marks>=80 and marks<=89):
    grade="B"
elif(marks>=70 and marks<=79):
    grade="c"
elif(marks>=1 and marks<=33):
    grade="fail"
else:
    grade="D"
print(" grade of the student:",grade)

 








































































