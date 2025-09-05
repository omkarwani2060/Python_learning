s = set() # empty set
print(type(s))

l1 = {"omkar", "mahesh", "amit", "jagu", "karan", "Digu"}
print(l1)

m = {1.2,82,4,18,2, 4,5,4} #did not repeat value
print(m)

m = {1.2,82,4,18,2, 4,5,4}
m.add(98)
m.remove(1.2)
print(m)

s1 = {145,8,67,43}
s2 = {353,763,8,43,67}
print(s1.union(s2))
print(s1.intersection(s2))
