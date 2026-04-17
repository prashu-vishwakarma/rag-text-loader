from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('python_tutorial.pdf')

docs = loader.load()

print(len(docs))