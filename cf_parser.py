import re

with open("cfc/cf74") as file:
  data=file.read()


records = re.split(r"\n(?=PN )" , data)  
# print(len(records))                  
# print(records[0])          

for record in records:
    fields_values = re.split(r"\n([A-Z]{2}) ", "\n"+record)
    #print(fields_values)
    record_dict = {}
    for i in range(1, len(fields_values), 2):
        record_dict[fields_values[i]] = " ".join(fields_values[i + 1].split())

    print(record_dict)

    