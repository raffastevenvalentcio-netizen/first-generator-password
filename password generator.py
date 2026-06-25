#password generator
import random
 
user_input = int(input("enter the length password: "))
small_latter = "abcdefghijklmnopqrstuvwxys"
big_latter = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
number = "0123456789"

password = ""
characters = small_latter + big_latter + number

for i in range (user_input):
    result = random.choice(characters)
    password = password + result
    
print("resault password: ", password) 