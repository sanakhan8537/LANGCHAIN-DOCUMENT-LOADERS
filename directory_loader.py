#lecture 3
#books folder me teen file h jaha click krne pe books open hoti to filhl hmne bs file bana kr chor diya h
#i want teeno book ko ek sath Langchain me load krenge
from langchain_community.document_loaders import DirectoryLoader,PyPDFLoader

loader=DirectoryLoader( #loader object banenege which is object of directoryL to isme hum pehle path bataenge
#second konsi file load krna h so here we will use glob which is parameter jaha pr aap pattern bata skte ho ki
#iss pattern ko satisfy krne wali jitni bhi pdf fileh wo sab load kr sako #lecture 28 in copy for this
#and third aapko aapk loader ka class batana h since all the files are pdf files so we will be using PyPDFLoader
    path='books',
    glob='*.pdf',
    loader_cls=PyPDFLoader
)
# docs=loader.load()

# print(len(docs)) #comes 1186 as teeno books ke pages total 1186 aaega 
# print(docs[0].page_content)#first pdf ka first page content will show up
# print(docs[0].metadata)#metadata of first page will show up like kb create hua ,kb last modify hua,source etc etc
# print(docs[325].page_content)#last page of 1st book ka content aaega as first book is total of 326 pages jo 0 se start ho ra to 325 p last page aaega 

#now the problem is ye thoda late me load hota h late run krta h 
#and ek sath sb kuch like teeno book memory me load ho ra so the solution is lazyloading 
#lecture 29 in copy

#applying lazy load 
docs=loader.lazy_load()

for document in docs: #document list k upar ek loop chala re 
    print(document.metadata)
#isse kya ho ra har bar memory me ek document aa ra hum uska metadata print kr rhe fir hata re fir agla wala
#aa ra hata sre and doing this 1186 bar 

#lecture 30 in copy 
#lecture 4 in webbase_loader.py