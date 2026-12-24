# Information Retrieval 2026-2027

## 1. Elasticsearch (Docker)

Elasticsearch is the shared data store of the project: the document collection and the index are stored there, and all models and the RAG system read from it. We run it in Docker so nothing has to be installed on the machine itself.

Set up & run container:

```bash
sudo docker run -d --name elasticsearch -p 9200:9200 \
  -m 6g \
  -e "discovery.type=single-node" \
  -e "xpack.security.enabled=false" \
  elasticsearch:9.6.0
```

Run container:

```bash
sudo docker start elasticsearch
```

Check :

```bash
curl http://localhost:9200
```

## 2. Python and the Elasticsearch library

The project code is written in Python and talks to Elasticsearch through the `elasticsearch` library. We install it in a virtual environment (`.venv`)

First time:

```bash
sudo apt install python3-pip python3-venv
python3 -m venv .venv
source .venv/bin/activate
pip install "elasticsearch>=9,<10"
```

Check with container active:

```bash
source .venv/bin/activate
python3 test.py
```
