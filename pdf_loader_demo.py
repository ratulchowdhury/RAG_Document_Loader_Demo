from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("sample.pdf")
doc = loader.load()

print("Content:", doc[29].page_content)
print("Metadata:", doc[29].metadata)
print("Total pages loaded:", len(doc))