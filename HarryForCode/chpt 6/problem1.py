# a1 = int(input("enter number a1: "))
# a2 = int(input("enter number a2: "))
# a3 = int(input("enter number a3: "))
# a4 = int(input("enter number a4: "))

# if (a1>a2 and a1>a3 and a1>a4):
#     print("a1 is big")
# elif (a2>a3 and a2>a1 and a2>a4):
#     print("a2 is big")
# elif (a3>a4 and a3>a1 and a3>a2):
#     print("a3 is big")
# else :
#     print("a4 is big")


 # question 2

# marks1 = int(input("enter marks: "))
# marks2 = int(input("enter marks: "))
# marks3 = int(input("enter marks: "))

# persontage = (100 * (marks1 + marks2 + marks3))/300
# if (persontage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
#     print("you are pass", persontage)
# else:
#     print("you are fail", persontage)

# question 3

# p1 = "make a money"
# p2 = "join telegram"
# p3 = "contect me"
# p4 = "join me"
# msg = input("enter message: ")
# if ((p1 in msg) or( p2 in msg) or (p3 in msg) or (p4 in msg)):
#     print("spam people")
# else:
#     print("ok message")


# question 4

# username = input("enter message: ")
# if (len(username)<10):
#     print("this message length is less than 10 character")
# else:
#     print("this message length normal ")

# quection 5

# l = ["omkar", "mahesh", "amit", "digu", "karan"]
# name = input("Enter name: ")
# if (name in l ):
#     print("your name is in the listed")
# else: 
#     print("your name is not listed")

# quection 6

marks = int(input("Enter marks: "))

if (marks<= 100 and marks>= 90):
    print("execelent")
elif(marks<=90 and marks>=80):
    print("Grade A")
elif(marks<=80 and marks>=70):
    print("Grade B")
elif(marks<=70 and marks>= 50):
    print("grade C")
else:
    print("FAIL")
