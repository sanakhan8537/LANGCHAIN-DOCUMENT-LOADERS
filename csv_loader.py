#lecture 5
#a csv file name Social_Network_Ads.csv jaha 5 column h aur 400 rows
#ye Loader har row k liye ek alag Document Object banata h 
from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(file_path='Social_Network_Ads.csv')

docs = loader.load()

print(len(docs))#comes 400 as for every row in your data u get one document object
print(docs[0])#printing single document object comes the 1st row jisk 5 columns h comes its content and metadata
#you can also use lazy loading i you have a large csv file 

#lecture 32 