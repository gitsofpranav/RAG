from langchain_community.document_loaders import TextLoader
from pathlib import Path


file_path = Path(__file__).with_name("notes.txt")
docs = TextLoader(file_path).load()
print(docs)