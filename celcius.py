print(" Enter 1 for connvert temp given in fahernhiet\
to celcius")
print(" Enter 2 for connvert temp given in celcius\
to fahernhiet")
ch=int(input("enter your choice:"))
if ch==1:
    f=float(input("enter temp in feh:"))
    c=(f+32)/1.8
    print("temp in celcius:",c)
    print("temp in celcius:{:.2f})".format(c))
elif ch==2:
    c=float(input("enter temp in cel:"))
    f=(1.8*c)/+32
    print("temp in fehnreniet:",f)
    print("temp in  fehnreniet:{:.2f})".format(f))
else:
    print("invalid choice")




