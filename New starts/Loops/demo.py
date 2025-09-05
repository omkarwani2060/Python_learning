# n = int(input("enter value:"))                                              # while loop
# sum = 0
# x = 1
# while x <= n:
#     sum += x
#     x+=1
# print("sum" ,sum)

# count are how many positive number.
# number = [1,-2,3,-4,-5,-6,-7,8,9]
# pcn =0
# for num in number:
#     if num > 0:
#         pcn+=1
# print(pcn)


# number = [1,-2,3,-4,-5,-6,-7,8,9]
# pcn = 0
# index = 0
# while index < len(number):
#     if number[index] >0:
#         pcn +=1
#     index+=1
# print(pcn)

# sum of even number
# list = []
# sum = 0
# n = int(input("enter value:"))
# for i in range(n):
#     i = int(input())
#     list.append(i)
# for i in list:
#     if i%2==0:
#         sum+=i
# print("Total sum:",sum)

# table of 5
# number  = 5
# for i in range(1,11):
#     if (i==5):
#         continue
#     else:  
#         a =i*number 
#         print(a)
    

#string reverse
# str = "hello"
# a = ""
# for i in str:
#     a = i+a
# print(a)

  
# find the first non-repeated character.
# str = "helelihoo"
# for char in str:
#     # print(char)
#     if str.count(char)== 1:      
#         print(f"non-repeated char: {char}")
#         break

# factorial calculate

# n = 5
# fact = 1
# for i in range(1,n+1):
#     fact *=i

# fact = 1
# n = 1
# while n<=10:
#     fact*=n
#     n+=1
# print(f"{n} factorial is {fact}")


# validate input
# while True:
#     num = int(input("enter num:"))
#     if 1 <= num <= 10:
#         print("excepted")
#         break
#     else:
#         print("invalid number")
    
# check prime number

# num = 96
# val = True
# if num>1:
#     for i in range(2,num):
#         if num%i == 0:
#             print(False)
#             break
#         else:    print(True) 
#         break

# num = 17
# prime = True
# for i in range(2,num):
#         if num%i == 0:
#                 prime = False
#                 break
# print(prime)
                
# check are duplicate found in print.
# name = ["omkar","mahesh","danesh","vijay","mahesh","nagesh","vijay"]
# unique = set()
# for i in name:
#         if i in unique:
#                 print("Duplicate",i,)
#                 continue
#         unique.add(i)
# print(unique)
   
                                                        #  implemenation backoff stratargy wait 

# import time
# attempt = 0
# max_attempt = 5
# wait_time = 1
# while attempt < max_attempt:
#         print("attempt",attempt+1,"wait time",wait_time)
#         time.sleep(wait_time)
#         wait_time *= 2
#         attempt += 1


                                        # 1 to 5 print
# for i in range(1,6):
#         print(i,end=" ")
                                        #1 to 5 number square
# n = 5
# for i in range(1,n+1):
#         a = i*i
        # print(i**2)
#         print(a,end=" ")

                                        # print even number 1 to 10
# for i in range(1,11):
#         if i%2 == 0:
#                 print(i,end=" ")

                                        # calculate the sum of 1 to 10 number
# n = 10
# sum = 0
# for i in range(1,n+1):
#         sum +=i
# print("SUM:",sum)

                                        # reverse of the word
# word = "babhubali"
# reverse = " "
# for i in word:                        #1
#         reverse= i+reverse
# print(reverse)
                                        #2
# for i in range(len(word)-1,-1,-1):
#         print(word[i],end=" ")

                                        #print the vowels in string
# sentence = "education"                #1
# vowel = "aeiou"
# count = 0
# for i in sentence:
#         if i in vowel:
#                 count+=1
# print(f'Total vowels in {sentence} is {count}.')

# word = "merothonkijayyuo"                           #2
# vowel ="aeiou"
# add1 = 0
# for i in word:
#         if i in vowel:
#                 add1+=1
# print(f"this word {word} is vowels are {add1}.")

                                                        #fibonacchi sequence of 10 numbers
# a = 0
# b = 1
# print(a,b,end=" ")
# for i in range(10):
#         next_para= a+b
#         print(next_para,end=" ")
#         a,b= b,next_para
       
                                                        # factorial of 5
# n = 10                                                  #1
# fact = 1
# for i in range(1,n+1):
#         fact *= i
# print(f"factorial of 5 is {fact}.")

# fact = 1                                                 #2
# for i in range(1,n+1):
#         i+=1
#         fact *= i
# print(f"factorial of 5 is {fact}.")

                                                        # check the number are prime or not.
# number = 17
# prime = True
# for i in range(2,number):
#         if number%i==0:
#                 prime=False
#                 break
# print(f"numebr {number} is prime: {prime}.")
                                                        # count character on string
# word = "programing"
# insert ={}
# for i in word:
#     if i in insert:
#         insert[i] +=1
#     else:
#         insert[i] = 1
# for i,count in insert.items():
#     print(i+":",count)
                                                        # square of a star
# n = int(input("enter value:"))
# for i in range(n):
#         for j in range(n):
#                 print("*",end=" ")
#         print()
                                                        # incresing triangle star               
# n = int(input("enter value:"))
# for i in range(n):
#         for j in range(i+1):
#                 print("*",end=" ")
#         print()
                                                        # decresing triangle star
# n = int(input("enter value:"))
# for i in range(n,-1):
#         for j in range(i,n):
#                 print("$",end=" ")
#         print()

#                                                         # right side triangle
# n =   int(input("enter value:"))
# for i in range(n):
#         for j in range(i,n):
#                 print(" ",end=" ")
#         for j in range(i+1):
#                 print("*",end=" ")
#         print()                                                     

# n = int(input("enter value:"))                          # right side triangle decresing
# for i in range(n):
#         for j in range(i+1):
#                 print(" ",end=" ")
#         for j in range(i,n):
#                 print("*",end=" ")
#         print()

                                                        # hill pattern increasing
# n = 5
# for i in range(n):
#         for j in range(i,n):
#                 print("",end=" ")
#         for j in range(i+1):
#                 print("*",end=" ")
#         print()                                                        
                                                         # hill pattern decreasing
# n = 5
# for i in range(n):
#         for j in range(i+1):
#                 print("",end=" ")
#         for j in range(i,n):
#                 print("*",end=" ")
#         print()                                                     
                                                                        #dimaind pattern
n = 5
for i in range(n):
        for j in range(i,n):
                print("",end=" ")
        for j in range(i+1):
                print("*",end=" ")
        print()                                             
for i in range(n):
        for j in range(i+1):
                print("",end=" ")
        for j in range(i,n):
                print("*",end=" ")
        print()  