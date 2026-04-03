#lecture 4
#install=pip install beautifulsoup4
from langchain_community.document_loaders import WebBaseLoader
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

model=ChatOpenAI(model='gpt-4')

#to ask question on the web page(url)
prompt=PromptTemplate(
    template='Answer the following question \n {question} from the following text -\n {text}',
    input_variables=['question','text']
)

parser=StrOutputParser()

url='https://www.flipkart.com/apple-macbook-air-m2-16-gb-256-gb-ssd-macos-sequoia-mc7x4hn-a/p/itmdc5308fa78421'
loader=WebBaseLoader(url) #loader object of WBL class ka isk andar wahi flipkart k page ka url denge

docs=loader.load()

#4.1
chain = prompt|model|parser
print(chain.invoke({'question':'What is the product that we are talking about?','text':docs[0].page_content}))

# print(len(docs))#1 as url ek page ka h 
# print(docs[0].page_content)#content ka jaega ussi page ka
#also you can list of urls bhi pss kr skte h like u want to load 4/5 web pages ka document load krna h 
#but we are not doing this here 
#now as prompt de diya h upar to ab chain bnanenge #4.1

#lecture 31 in copy
#lecture 5 in csv_loader.py