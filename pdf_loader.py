#lecture 2
#install=pip install PyPDF
#we have a pdf file of 23 pages so we will loading this particular pdf file w.t.help of PyPDFLoader

from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('dl-curriculum.pdf')#pdfloader ka object jaha hum apna file path de denge
#dl-curriculum.pdf is a file jaha click krne pe pdf open hoga 

docs=loader.load()#calling loader.load function jisse hume hamare set of document object miljaenge 

print(docs)#list of document object mil jaenge 
print(len(docs))#comes 23 as 23 pages h aur har page ek Document object m convert hota h
print(docs[0].page_content)#only content of the first will show up
print(docs[1].metadat)#metadata will show up only 

#lecture 27 in copy
#lecture 3 in directory_loader.py