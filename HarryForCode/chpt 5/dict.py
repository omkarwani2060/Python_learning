dict1 = {
    "omkar": 100, 
    "amit": 87,
    "jagu": 80,
    "ajay": 75,
    "mahesh":90
}
print(dict1, type(dict1))


dict1 = {
    "omkar": 100, 
    "amit": 87,
    "jagu": 80,
    "ajay": 75,
    "mahesh":90,
    9:"karan"
}
# print(dict1.keys())
# print(dict1.values())
# print(dict1.items())
# dict1.update({"omkar":98 , "guru":94})
# print(dict1)

print(dict1.get("amit")) # but not value that output none 
print(dict1["amit"])  # but not value that output error

f = {}  # empty dictionary
