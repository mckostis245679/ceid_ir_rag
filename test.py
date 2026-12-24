from elasticsearch import Elasticsearch


test = Elasticsearch("http://localhost:9200")
print(test.info())  