from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path = "sample.csv", encoding="utf-8")
doc = loader.load()

print("length:", len(doc))
print("Content:", doc[0].page_content)  
print("Metadata:", doc[0].metadata)