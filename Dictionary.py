#-------------- Dictionary -------------------

#mutable data type
#it is a mapping data type here data is stored as key- value- pair
#in place of indexing we use key

#key should be unique


#Dict--> representation {key:value,key1:value1}


#code---->

d={1:"mon",2:"tue"}
d1={}
d2=dict()
print(type(d))
print(type(d1))
print(type(d2))

d={1:"mon",2:"tue",1:"jan",1:"feb" ,4:"mon"}

#key should be unique. in case if key get duplicated--
#new key-value pair overwrite old key-value pair.
#value can be duplicated .

print(d)
print(d[2])

d1={"month":{1:"jan",2:"feb",3:"mar",4:"april" ,5:"may"},
     "days": {1:"mon",2:"tue",1:"jan",1:"feb" ,4:"mon"}}#nested Dict

d1[7]="june"  # add on key-value-pair 
d1[6]="july"
d1[1]="month"  # chnge key-value-pair

print(d1["month"])
print(d1["month"][2])
print(d1["days"][4])
print(d1)

d1["days"][5]="fri"
d1["days"][6]="sat"
print(d1)


#mutable:  list, set, dict

#---------------------key---------------------->

#key =immutable data type
# tuple, int ,float , string

#value = any data type

d={1.2:"aaaa",1.4:"bbbbb", (1,3,4,6,8):(7,5,3,2,4)}

print(d)




























