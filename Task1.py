
import re

with open("emails.txt", "r") as file:
    text = file.read()

emails = re.findall(r'\S+@\S+', text)

print("Email Addresses:")
for email in emails:
    print(email)

    
