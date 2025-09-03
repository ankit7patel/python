n=int(input("enter a limit: "))
sum=0
for i in range(n):
    num=int(input("enter number: "))
    if num>=1 and num<=100:
        sum+=num
    else:
        break
print("sum of valid numbers",sum)