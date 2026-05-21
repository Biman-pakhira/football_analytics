from pymongo import MongoClient

MONGO_URI = "mongodb+srv://Guddu:YaOcpRhFgzEtxSXU@guddu.pjthp5x.mongodb.net/"

client = MongoClient(MONGO_URI)

db = client["football_analytics"]