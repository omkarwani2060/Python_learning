# format quection 1

# a = (input("Enter Name: "))
# b = int(input("Enter  Marks: "))
# c = int(input("Enter Phone No: "))

# s = "the name of the student is {}, his marks of {} and Phone no is {}.".format(a,b,c)
# print(s)


# multiplication table  quection 3

# table = [str(7*i) for i in range(1,11)]
# s = "\n".join(table)
# print(s)

# quection 4   filter

# def division5(n):
#     if (n%5 == 0):
#         return True
#     return False
# a = [ 90,43,45,672,51,87,50,55,872,65]
# f = list(filter(division5 , a))
# print(f)

# quection 5
                    # reduce method


# from functools import reduce

# l = [ 12,98,67,2772,87,654,987,754,212,99]
# def greater(a,b):
#     if (a>b):
#         return a
#     return b
# print(reduce(greater,l))

# def lower(a,b):
#     if (a<b):
#         return a
#     return b
# print(reduce(lower,l))

# quection 6

from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello_world():
    return "<h1>Hello, Python!</h1>"


app.run()

    
