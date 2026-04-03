#lecture 1
#install pip install langchain langchain-community
from langchain_community.document_loaders import TextLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4')

prompt=PromptTemplate(
    template='Write a summary fir the following poem - \n {poem}',
    input_variables=['poem']
)

parser=StrOutputParser()

loader = TextLoader('cricket.txt',encoding='utf-8')#loader object banana hota h whihc is a documentloader object aur ye textloader class ka object h 
#aap andar text file ka path de re aur sath he encoding format me de diya becoz ko kuch special character that's why encoding provide krna ho ra 

#code in cricket.txt file 

docs=loader.load()#ab iss DL object k pss ek function hota h jiska naam hota h load so simply call load aur ye load
#aapk txt file ko as a document load kr dega memory m aur docs naam k variable me store krdenge 

print(docs)

print(type(docs))#comes list becoz docs is a kind of python list

print(len(docs))#come 1 as ek he list h which is of docs

print(docs[0])#coms pehle docs ki list as ism ek he docs h to ussi ki list aaegi 
#also isme hamara content,metadata aaega as in Documentloader k document me ye dono hona chahiye (discussed in copy)
print(docs[0].page_content)#isse sirf page content extract kr skte ho
print(docs[0].metadata)#isse sirf metadata extract kr skte ho 

print(type(docs[0]))#comes <class 'langchain_core.documents.base.Document'>

#i can also form a chain 
chain=prompt|model|parser

print(chain.invoke({'poem':docs[0].page_content}))

#koe bhi DL jab document ko load krta h to usko as list of document load krta h 

#lecture 26 in copy

#lecture 2 in pdf_loader.py