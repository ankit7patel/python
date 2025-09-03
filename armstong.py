# All armstrong number between range 100-9000

# for every iterationof outer loop , inner loop
# get completely executed


'''
for i in range(3):
    print("outer loop-->",i)
    for j in range(5):
        print("inner loop-->",j)
        
# armstong range ---->
for i in range(100,9001):
    num=i
    length=len(str(num))
    sum=0
    while num>0:
        last=num%10
        sum=sum+last**length
        num=num//10
    if sum==i:
        print (i)
'''




