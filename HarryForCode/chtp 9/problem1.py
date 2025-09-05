# quection 1

# f = open("hello.txt")
# data = f.read()
# f.close()
# if ("hii" in data):
#     print("hii is present on file.")
# else:
#     print("hii is not present on file.")

# quection 2
# high score store the ok.txt file 

# import random

# def game():
#     print("you are playing the game!..")
#     score = random.randint(1,50)
#     with open("ok.txt") as f:
#         hiscore = f.read()
#         if(hiscore!=""):
#             hiscore = int(hiscore)
#         else:
#             hiscore = 0
#     print(f"Your Score: {score}")
#     if(score>hiscore):
#         with open("ok.txt","w") as f:
#             f.write(str(score))

#     return score
# game()


# quection 3

# word = "don"
# with open("name.txt","r") as f:
#     content = f.read()

# new_content = content.replace(word ,"#####")

# with open("name.txt","w") as f:
#     f.write(new_content)


# quection 4


# words = ["man" ,"omkar", "wani", "ok","you","mahesh"]
# with open("name.txt","r") as f:
#     content = f.read()
# for word in words:
     
#     content= content.replace(word, "#" * len(word))
# with open("name.txt","w")as f:
#     f.write(content)

# quection 5

# with open("hello.txt") as f:
#     content1 = f.read()

# with open("ok.txt") as f:
#     content2 = f.read()
# if (content1 == content2):
#     print("yes two file under data are same.")
# else:
#     print("No data are different.")

# quection 6

with open("hello.txt") as f:
    content = f.read()

with open("ok.txt","w") as f:
    f.write(content)