 # simple if condition 

var = 10 
if(var==10):    # condition is true 
    print("this value is 10")
print("thank you!")

var = 100
if(var <=10): # condition is false
    print("this value is 100")
print("thank you")

# IF_ ELSE condition 

x = 20
y = 30
if x<y:
    print("y is greater")  #condition true 
else:
    print("x is greater ")



x = 50
y =20
if x<y:
    print("y is greater")
else:
    print("x is greater") # condition true 



x = int(input("enter value:"))
y = int(input("enter value: "))
if x<y:
    print("y is greater ")
else:
    print("x is greater ")
print("thank you")

# IF_ELSE LADDER condotion

m = int(input("enter your mark:  "))
if m >= 90:
    print("O grade")
elif m >= 70 and m<90:
    print("A grade")
elif m >= 60 and m<70:
    print("B grade")
elif m >= 45 and m<60:
    print("C grade")
else:
    print("FIAL")


y = int(input("enter speed limit: "))
if y >= 100:
    print("car speed")
elif y>= 70 and y<100:
    print("riksha speed")
elif y>= 50 and y<70:
    print("bike speed")
elif y>= 30 and y<50:
    print("cycle speed")
else:
    print(" running")


# nested if condition 

age = int(input("enter the age:  "))
if age >= 18:
    weg = int(input("enter the weight:  "))
    if weg >= 50:
        print("donate blood")
    else:
        print("under weight")
else:
    print("under age ")


x = int(input("enter 10th mark: "))
if x >= 70:
    y = int(input("enter 12th mark: "))
    if y >= 55:
        print("fill on exam form")
    else:
        print("low marks 12th")
else:
    print("low marks 10th")
