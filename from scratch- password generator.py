#today i will be building a password generator from scratch in python.
#  I will be using the random module to generate random passwords. 
# The password will be a combination of letters, numbers, and special characters.
#  The user will be able to specify the length of the password they want to generate.

import random

alpha=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
num=['1','2','3','4','5','6','7','8','9','0']
special=['!','@','#','$','%','^','&','*','(',')','-','+']       

user_alpha=int(input("how many alphabets do you want in your password?\n"))
user_num=int(input("how many numbers you want in your password?\n"))
user_special=int(input("how many special characters you want in your password?\n"))

password=[]

for i in range(user_alpha):
    password.append(random.choice(alpha))

for j in range(user_num):
    password.append(random.choice(num))

for k in range(user_special):
    password.append(random.choice(special))

#to give a shuffel to our password
random.shuffle(password)
#note:- if we print this password we will get our output in form of list like- ['#', 'n', '9', '1', 'K', '(']
#but this is very wired for password so using '' we are combaining all items of list into string

final_pass= ''.join(password)
print(f"your final password is:-\n{final_pass}")

'''see how simply we have created this easy password generator using random choice, gave importance to users demand 
used various join and append nad  mainly for loop 
this password is too good and random to use now, no hacker can crack this :)'''