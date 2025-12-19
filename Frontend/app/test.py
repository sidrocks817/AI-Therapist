from pymongo import MongoClient

uri = "mongodb+srv://siddharth_817_new:2VrJ1ESzZCZPl8IL@cluster0.xenpaeg.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
client = MongoClient(uri, serverSelectionTimeoutMS=5000)

try:
    print(client.server_info())  # Should return server details
except Exception as e:
    print("Connection failed:", e)
