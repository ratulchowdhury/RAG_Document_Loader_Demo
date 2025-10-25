from langchain_community.document_loaders import TextLoader

loader = TextLoader("sample.txt.txt", encoding = "utf-8")

doc = loader.load()

print("Content:", doc[0].page_content)
print("Metadata:", doc[0].metadata)
