


#sedault(), pop(),popitem()

d={1:"mon",2:"tue",3:"wed"}
value=d.setdefault(2,"abc")
#d.popitem() #last item
d.pop(2) #pop(key)
print(d)

print("value:", value)


#ques-->1

week={1:"mon",2:"tue",3:"wed",6:"sat",7:"sun"}

d={4:"thus",5:"fri"}

a={}

for i in week:
    a[i]=week[i]
    if 1==3:
        a.update(d)

print(a)

#ques------>

{23:"ajay", 32:"vijay" , -1:"sagar"}
{-1:"sagar", 23:"ajay", 32:"vijay"}
{23:"ajay",-1:"sagar", 32:"vijay"}

d={23:"ajay", 32:"vijay" , -1:"sagar"}
r=sorted(d.value())
print(r)




 







