#01
# p = open("Poem.txt")
# poem = p.read()
# if "twinkle" in poem:  
#     print("the word twinkle is present in the poem !")  
#     print(poem)
# else:
#         print("the word twinkle is not present in the poem !")  

# p.close()

#02

# import random
# def Game():
#     print("you are playing the Game...")
#     score = random.randint(1,20)
#     with open("High_score.txt") as f:
#         High_score = f.read()
#         if (High_score !=""):
#             High_score = int(High_score)
#         else:
#             High_score=0
#     print(f"Your score :{score} ")
#     if score>High_score:
#          #write this high score to file
#          with open("High_score.txt","w") as f:
#              f.write(str(score))
    
#     return score     

# Game()
    
    
    #03
    
def generateTable(n):
    table=""
    for i in range(1,11):
        table += f"{n} * {i} = {n*i}\n"
    with open(f"Tables/table_{n}.txt","w") as f:
           f.write(table)
    
    
    
for i in range(2,21):
    generateTable(i)