from langchain_community.document_loaders import PyPDFLoader,DirectoryLoader

loader = DirectoryLoader(
        path = "C:/Users/Dell/Documents/Books",
        glob = "*.pdf",
        loader_cls = PyPDFLoader
    )

# #### load #######
# doc = loader.load()
# print("Content:", doc[29].page_content)
# print("Metadata:", doc[29].metadata)
# print("Total pages loaded:", len(doc))

##### lazy_load ######

doc = loader.lazy_load()

for docs in doc : 
    print("Content:", docs.page_content)
    print("Metadata:", docs.metadata)


