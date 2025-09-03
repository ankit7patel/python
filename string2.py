#(Q-1)WAP to manipulate the string s as

s="india is great"
#split() +join()
#output: "aidia.si.taerg"

rev=s[::-1]
print(s)

l=[]
s=s.split(" ")  #['india', 'is', 'great']
print(s)
for i in s:  #i= "india"
    a=i[::-1]  #rev
    l.append(a)
print(l)
b=".".join(l)
print(b)

#(Q-2==1)

s="development"
#output:: d$v$lopm$nt
a=s.split("e")
print(s)
b="$".join(a)
print(b)



#(Q-2==2)
e=""
for i in s:
    if i=='e':
        e=e+'$'
    else:
        e=e+i
print(e)

#replace()
#format()
#caseswap()

name="ankitt"
addres="sainkheda"
print("my name  is {}, i am from {}".format(name,addres))






























