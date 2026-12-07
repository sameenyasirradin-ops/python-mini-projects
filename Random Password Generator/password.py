import string
import random
import secrets

pool=string.ascii_letters+string.digits+string.punctuation

password = ""

for i in range (9):
    password=password+secrets.choice(pool)
    
print(password)