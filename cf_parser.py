import re

with open("cfc/cf74") as file:
  data=file.read()


records = re.split(r"\nPN ", data)  
print(len(records))                  
print(records[0])          
