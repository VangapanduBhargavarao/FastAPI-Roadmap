import json

data=[
    {
    "name":"Raju",
    "phone":9653489,
    "Address":"Hyd"
     },
     {
    "name":"Ramu",
    "phone":9653489,    
    "Address":"Hyd"
      },
]
print(data)
### writing the dictionary data into file

with open("dict.txt","w+") as fp:
    json.dump(data,fp)


with open("employee.json","r+") as fp:
    data=json.load(fp)
    print(data)
    print(type(data))