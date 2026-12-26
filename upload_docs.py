from elasticsearch import Elasticsearch
from cf_parser import parse_all

INDEX = "cf_documents"

MAPPINGS = {
    "properties": {
        "doc_id": {"type": "keyword"},
        "title": {"type": "text"},
        "text": {"type": "text"},
        "authors": {"type": "text"},
        "major_subjects": {"type": "text"},
        "minor_subjects": {"type": "text"},
    }
}

def to_document(paper):
    return {
        "doc_id": paper["RN"],
        "title": paper["TI"],
        "text": paper.get("AB", paper.get("EX")),
        "authors": paper.get("AU", ""), #because there are 30 papers without authors
        "major_subjects": paper.get("MJ", ""),
        "minor_subjects": paper.get("MN", ""),
    }

def main():
    es = Elasticsearch("http://localhost:9200")

    if not es.indices.exists(index=INDEX):
        es.indices.create(index=INDEX, mappings=MAPPINGS)

    papers = parse_all()
    for paper in papers.values():
        es.index(index=INDEX, id=paper["RN"], document=to_document(paper))

    es.indices.refresh(index=INDEX)
    print("documents stored: ", es.count(index=INDEX)['count'])

if __name__ == "__main__":
    main()
