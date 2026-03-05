from llama_index.core import SimpleDirectoryReader

# Path jahan textbooks rakhi hain
data_path = "data/books"

# Load all PDFs from folder
documents = SimpleDirectoryReader(data_path).load_data()

# Check kitni files load hui
print(f"Total documents loaded: {len(documents)}")

# First document preview
print(documents[0])