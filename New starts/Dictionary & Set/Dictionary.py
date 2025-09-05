# Syntax of Dictionary
dict = {
    "name" : "Omkar",
    "age" : 20,
    "lang" : ["python","c","java"],
    "topic" :("set","dictionary","List","Tuple"),
    "marks" : 90 
}
print("dictionary:",dict)

# perticular value access
print(dict["topic"])
print(dict["age"])
print(dict["lang"])
print(dict["marks"])
print(dict["name"])

# change the value
(dict["marks"])= 80
print(dict["marks"])

# new value add
dict["movie"]="PK"
print(dict["movie"])

null_dict = {}
print(null_dict)
# add the value in null_dict
null_dict["NO 1"] = "omkar"
null_dict[2] = "mahesh"
null_dict[3] = "ajay"
null_dict[4] = "karan"
print(null_dict)


ok = {}
ok[True]="you are right"
print(ok)


# nested Dictionary

student = {"name": "omkar",
                "subject":{
                    "marathi": 90,
                    "math": 88,
                    "python":95
                }
}
print(student["subject"])       # access the subject value
print(student)                  # access the student 
print(student["subject"]["math"])       # access the math


#2
worker = {"post":{
    "head" : "omkar",
    "junior" :"hhsa",
    "senior" : "qwert"
  }
} 
print(worker["post"]["junior"])


# dictionary methods()

mydict = {1:"omkar",
    2:"mahesh",
    3:"karan",
    4:"jaggu",
    5:"ajay",
    6:"amit",
    7:"digu"
}
print(mydict)
print(mydict.keys())            # return all keys
print(mydict.values())          # return all values
print(mydict.items())           # return all(keys,values)pair in tuple form
print(mydict.get(1))            # return key according to value
print(mydict.update({8:"shambhu"}))   # add & update the dict 
print(mydict)
new_dict = {8:"maharaj"}            # change the value on kay 
mydict.update(new_dict)
print(mydict)


hello = {
    "id" : "omkar",
    "subject":{
       "sub1":"python",
       "sub2":"c",
       "sub3":"java",
       "sub4":"html"
    } 
}
print(hello)
hello.update({"class":"computer"})
print(hello)

