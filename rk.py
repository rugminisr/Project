print("Let's play a game...")
while True:
 choice=input("Please enter your choice(rock/paper/scissors)")
 import random
 choices=["rock","paper","scissors"]
 random=random.choice(choices)
 print(f'Your choice is {choice} and computer choice is {random}')
 if choice==random:
   print("IT'S A TIE")
 elif choice=="paper":
   if random=="rock":
     print("YOU WIN")
   else:
      print("YOU LOSE")
 elif choice=="rock":
   if random=="paper":
     print("YOU LOSE")
   else:
       print("YOU WIN")
 elif choice=="scissors":
   if random=="paper":
     print("YOU WIN")
   else:
       print("YOU LOSE")
 again=input("Do you want to play again?(yes/no)")
 if again!="yes":
  break
print("Thank you for playing")