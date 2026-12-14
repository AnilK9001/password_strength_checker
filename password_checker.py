

import string
import re
import random

def password_checker(password):
     if len(password)<8:
        print("Your password is weak, make a strong password.")
        strong_password()
     elif not re.search(r"[A-Z]", password):
        print("Add some upper case letters in password to make strong.")
        strong_password()
     elif not re.search(r"[a-z]" , password):
        print("Add some lower case character in password to make strong password.")
        strong_password()
     elif not re.search(r"[0-9]", password):
        print("Add some digites in password to make strong password.")
        strong_password()
     elif not re.search(r"[!@#$%^&*]", password):
        print("add some symbols in password.")
        strong_password()
     else :
        print("password is strong")




def strong_password():
  characters = string.ascii_letters + string.digits + "!@#$%"
  password = ''.join(random.choice(characters) for i in range(10))
  print("Generated password:", password)




password= input("Enter the password :: ")
password_checker(password)


