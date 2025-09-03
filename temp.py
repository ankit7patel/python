print("Enter among the followineeg options")
print("bhopal, Jaipur, Mumbai, Hyderabad")
ch=input("Enter your choice: ")
ch.strip() #used to skip null character and spaces
if ch.lower()=="bhopal":
    print("tajul masjid")
elif ch.lower()=="jaipur":
    print("hawa mahal")
elif ch.lower()=="mumbai":
    print("gateway of india")
elif ch.lower()=="hyderabad":
    print("char minar")
else:
    print("invalid choice")

