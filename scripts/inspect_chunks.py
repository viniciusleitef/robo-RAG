import pickle

with open("vector_store/chunks.pkl", "rb") as f:
    chunks = pickle.load(f)

print(chunks[0])
