#q--6>
'''
num = int(input("Enter a Fibonacci series: "))
n1 = 0
n2 = 1
print(n1, n2, end=" ")
a = n1
b = n2

for i in range(num - 2):
    c = b
    b = a + b
    a = c
    print(a, end=" ")
    

#q--3>

s="apple is good for health"
s1="banana is very good for digestion"
s2="and"
s3="are"

print(s[:5],s2[:3],s1[:6],s3[:3],s1[10:19],s1[19:23],s[18:28],s2[0:3],s1[21:34])



#Q--2>
list =['abc','xyz', 'ee' , 'aba' ,'1221']

lis1=[]
for i in lis1 :

    if len(i)>2:
        if 3==i[-1::-1]:
            lis1.append(i)
print(lis1)

my_list = ['abc', 'xyz', 'ee', 'aba', '1221']

lis1 = []
for i in my_list:
    if len(i) > 2 and i == i[::-1]:
        lis1.append(i)

print(lis1)
'''
num = int(input("Enter a Fibonacci series: "))
n1=0
n2=1
print(n1 , n2 , end=" ")
a=n1
b=n2
for i in range(num-2):
    c=b
    b=a+b
    a=c
    print(b,end=" ")





    

