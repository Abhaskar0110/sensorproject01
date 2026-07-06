!pip install pymongo
from pymongo.mongo_client import MongoClient
import pandas as pd
import json

#url
uri="mongodb+srv://abhishekbhaskar01_db_user:XPYBZjtmoLuhJ65w@cluster0.fjut700.mongodb.net/?appName=Cluster0"

#create a new clinet and connect to server
client=MongoClient(uri)

#create a database  name and collection name
DATABASE_NAME="Abhishekcloud"
COLLECTION_NAME="waferfault"

df=pd.read_csv(r"C:\Users\abhis\Downloads\wafer_23012020_041211.csv")
df.head()

json_record=list(json.loads(df.T.to_json()).values())

client[DATABASE_NAME][COLLECTION_NAME].insert_many(json_record)