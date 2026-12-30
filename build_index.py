import math
from collections import Counter
from elasticsearch import Elasticsearch, helpers
from tokenizer import tokenize

DOCS_INDEX = "cf_documents"
TERMS_INDEX = "cf_terms"
STATS_INDEX = "cf_doc_stats"

TERMS_MAPPINGS = {
    "properties": {
        "term": {"type": "keyword"},
        "df": {"type": "integer"},
        "postings": {"type": "object", "enabled": False},
    }
}

STATS_MAPPINGS = {
    "properties": {
        "doc_id": {"type": "keyword"},
        "length": {"type": "integer"},
        "max_tf": {"type": "integer"},
        "vector_len": {"type": "double"},
    }
}

def build_index(papers):
    postings = {}
    stats = {}

    for paper in papers:
        doc_id = paper["doc_id"]
        tokens = tokenize(paper['title'] + " " + paper['text'])
        counts = Counter(tokens) #counts repeats of each token

        for term, tf in counts.items():
            if term not in postings:
                postings[term] = []
            postings[term].append({"doc_id": doc_id, "tf": tf})

        stats[doc_id] = {
            "doc_id": doc_id,
            "length": len(tokens),
            "max_tf": max(counts.values()),
        }

    return postings, stats

def add_vector_lengths(postings, stats):
    N = len(stats)
    sums = {doc_id: 0 for doc_id in stats}

    for term, plist in postings.items():
        idf = math.log(N / len(plist))
        for p in plist:
            weight = p['tf'] / stats[p['doc_id']]['max_tf'] * idf
            sums[p['doc_id']] += weight ** 2

    for doc_id in stats:
        stats[doc_id]['vector_len'] = math.sqrt(sums[doc_id])

def create(es, index, mappings):
    if es.indices.exists(index=index):
        es.indices.delete(index=index)
    es.indices.create(index=index, mappings=mappings)

def main():
    es = Elasticsearch("http://localhost:9200")

    papers = []
    for hit in helpers.scan(es, index=DOCS_INDEX):
        papers.append(hit['_source'])
    papers.sort(key=lambda paper: paper['doc_id'])
    print(len(papers), "papers read.")

    postings, stats = build_index(papers)
    add_vector_lengths(postings, stats)

    create(es, TERMS_INDEX, TERMS_MAPPINGS)
    for term, plist in postings.items():
        es.index(index=TERMS_INDEX, id=term, document={"term": term, "df": len(plist), "postings": plist})

    create(es, STATS_INDEX, STATS_MAPPINGS)
    for doc_id, doc_stats in stats.items():
        es.index(index=STATS_INDEX, id=doc_id, document=doc_stats)

    es.indices.refresh(index=TERMS_INDEX)
    es.indices.refresh(index=STATS_INDEX)
    print("terms stored:", es.count(index=TERMS_INDEX)["count"])
    print("papers stored:", es.count(index=STATS_INDEX)["count"])
    print("calcium df:", es.get(index=TERMS_INDEX, id="calcium")["_source"]["df"])
    print("paper 00139:", es.get(index=STATS_INDEX, id="00139")["_source"])


if __name__ == "__main__":
    main()
