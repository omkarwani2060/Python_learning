# try:
#     a = int(input('Enter Number: '))
#     print(a)

# except Exception as e:
#     print(e)

# print("Program Done")


# raise exception 

# a = int(input("Enter Number: "))
# b = int(input("Enter Number: "))
# if (b == 0):
#     raise ZeroDivisionError("Hey our program is not divide by Zero..")
# else:
#     print(f"this division a/b is {a/b}")

# try else exception

# try:
#     a = int(input("Enter number: "))
#     print(a)

# except Exception as e:
#     print(a)
# else:
#     print("I am inside else!..")


# finally exception

def main():
    try:
        a = int(input("Enter Number: "))
        print(a)
        return
    except Exception as e:
        print(e)
        return
    finally:
        print(" i am inside in finally")

main()
    


        