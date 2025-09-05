
# quection 1

# try:
#     with open("1.txt" , "r") as f:
#         print(f.read())
# except Exception as e:
#     print(e)

# try:
#     with open("ok.txt" , "r") as f:
#         print(f.read())
# except Exception as e:
#     print(e)

# try:
#     with open("3.txt" , "r") as f:
#         print(f.read())
# except Exception as e:
#     print(e)

# print("thank you!..")

# quection 2

# l = [1,2,3,4,5,6,7,8,9]
# for i , item in enumerate(l):
#     if i ==2 or i==4 or i==6:
#         print(item)

#quection 3

# n = int(input("Enter Number: "))

# table = [n*i for i in range(1,11)]
# print(table)


#quection 4

# try:
#     a = int(input("Enter No:"))
#     b = int(input("Enter No:"))
#     print(a/b)
# except ZeroDivisionError as e:
#     print(e)

# quection 5

n = int(input("Enter Number: "))

table = [n*i for i in range(1,11)]
with open("table.txt" ,"a") as f:
    f.write(f"table of {n}: {str(table)} \n")

    
