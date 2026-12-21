import os

from bson import ObjectId  # type: ignore[import-not-found]
from pymongo import AsyncMongoClient  # type: ignore[import-not-found]

DATABASE = "rachhann_mongodb"

# Inside Docker, use the compose service name "mongodb" and the internal port 27017.
MONGO_URL = os.getenv(
    "MONGO_URL",
    "mongodb://admin:Rachhann123@rachhann-mongodb:27017/rachhann_mongodb?authSource=admin",
)

client = AsyncMongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
db = client[DATABASE]


# create collection
async def create_collection(name: str):
    if name not in await db.list_collection_names():
        await db.create_collection(name)


# create collection
async def create_collection(name: str):
    if name not in await db.list_collection_names():
        await db.create_collection(name)


async def create_user(username: str, password: str):
    result = await db["users"].insert_one({"username": username, "password": password})
    print("created")
    return str(result.inserted_id)

async def read_user():
    result = []
    async for doc in db["users"].find():
        doc["_id"] = str(doc["_id"])  # ObjectId is not JSON serializable
        result.append(doc)
    print("readed")
    return result


async def update_user(id, username, password):
    await db["users"].update_one(
        {"_id": ObjectId(id)},
        {"$set": {"username": username, "password": password}},
    )
    print("updated")


async def delete_user(id):
    await db["users"].delete_one({"_id": ObjectId(id)})
    print("deleted")

# def sign_up(username, password):
#     try:
#         db["users"].insert_one({
#             "username": username, 
#             "password": hashlib.sha256(password.encode()).hexdigest()
#         }) 
#         print("Sign up")
#     except Exception as e:
#             print(e)

# def sign_in(username, passowrd):
#     result = db["users"].find_one({"username": username})

if __name__ == "__main__":
     import asyncio

     async def main():
         await create_collection("users")
         print(await db.list_collection_names())

    # asyncio.run(main())

    # import hashlib

    # password = "admin"
    # password_hash = hashlib.sha256(password.encode()).hexdigest()
    # print(password_hash)
