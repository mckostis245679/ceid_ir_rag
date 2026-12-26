import re

def parse_query_file(f, query_dict):

    with open("cfc/"+f) as file:
        data = file.read()

        records = re.split(r"\n(?=QN )", data)

        for record in records:
            fields_values = re.split(r"\n([A-Z]{2}) ", "\n" + record)

            record_dict = {}
            for i in range(1, len(fields_values), 2):
                record_dict[fields_values[i]] = " ".join(fields_values[i+1].split())

            #split RD into pairs with their scores
            pairs = record_dict["RD"].split()
            relevant = {}
            for i in range(0, len(pairs), 2):
                doc_id = pairs[i].zfill(5) #to match the id of each paper from cf files
                scores = [int(digit) for digit in pairs[i+1]] #go through the score string, char at a time and make each an int
                relevant[doc_id] = scores # pairs each relevant paper along with the list of its scores

            if len(relevant) != int(record_dict["NR"]):
                print("Wrong number of papers in query", record_dict["QN"], record_dict["QU"])

            query_dict[record_dict["QN"]] = {
                "text": record_dict["QU"],
                "relevant": relevant,
            }

def parse_queries():
    query_dict = {}
    parse_query_file("cfquery", query_dict)
    return query_dict

if __name__ == "__main__":
    queries = parse_queries()
    print(len(queries), "queries parsed.")
    print(sum(len(q["relevant"]) for q in queries.values()), "relevant papers in total.")
    print(queries["00001"]["text"])
    print(queries["00001"]["relevant"]["00139"])
