
import string 
import re
import random

def password_checker(password):
    if len(password)<8:
       print("Enter password is weak")
    else:
       print("enter password is strong")



password = input("enter the password: ")
password_checker(password)
print(f"enter password is {password}") 
