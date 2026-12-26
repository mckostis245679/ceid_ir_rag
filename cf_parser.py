import re


def parse_cf_file(f,cf_dict):
    with open("cfc/"+f) as file:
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

            #print(record_dict)
            cf_dict[record_dict["RN"]]=record_dict


files=["cf74","cf75","cf76","cf77","cf78","cf79"]

def parse_all():
    cf_dict={}
    for f in files:
        parse_cf_file(f,cf_dict)
    return cf_dict

if __name__ == "__main__":
    print(len(parse_all()), "papers parsed.")
