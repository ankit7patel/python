###### python to json convert   
## 4) type 1) dumps()---> python se json me convet
## 2)--> json data ko python me 
##3)-->dump(),load() file handing me use hota 

import json

python_data={                    #####python data ko json data me convert krta hai 
    'name':'anit patel',
    'city':'Bhopal'
}
json_data=json.dumps(python_data)
print(json_data)
print(type(json_data))
python_data=json.loads(json_data)
print(python_data)
print(type(python_data))




#### json data ko python data me convert krta hai multi line single code me likkhna pdta hai uske baad json me hota hai 
## json ko sinfle code me likhte hai '{ json data  }'

js_data='''{                 
    "name":"ankit",
    "quali":"MCA"
}'''
# print(type(js_data))
json_data=json.loads(js_data)
print(json_data)
print(type(json_data))




      
    
