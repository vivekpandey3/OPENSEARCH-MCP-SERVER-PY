from opensearchpy import OpenSearch

client = OpenSearch("http://localhost:9200")

# List indices
indices = client.indices.get("*")
print(indices)
