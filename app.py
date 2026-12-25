#number guessing game
import random
lowest_num =1
highest_num=200
answer = random.randint(lowest_num,highest_num)
guesses =0
is_running=True
print("python number guessing")
print(f"select num form{lowest_num}to {highest_num}")
while  True:
  guess=input("enter your guess")
  if guess.isdigit():
     guess=int(guess)
     guesses +=1
     if guess <lowest_num or guess >highest_num:
      print("warning: out of range")
      print(f"select num form{lowest_num}to {highest_num}")
  
  else:
     print("invalid")  
     print(f"select num form{lowest_num}to {highest_num}")
