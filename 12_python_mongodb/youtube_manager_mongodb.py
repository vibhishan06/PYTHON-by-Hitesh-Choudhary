import os
from pymongo import MongoClient
from bson import ObjectId, errors
from dotenv import load_dotenv

load_dotenv() # take environment variables from .env.

MONGO_URI = os.getenv("mongodb+srv://youtubepy:youtubepy@test.xojwnuw.mongodb.net/ytmanager")
if not MONGO_URI:
    raise Exception("MONGO_URI not found in environment variables")

# It's better to handle SSL properly than disabling certificate checks
# For development, you might need to disable SSL verification, but avoid this in production.
# client = MongoClient(MONGO_URI, tlsAllowInvalidCertificates=True) 
client = MongoClient(MONGO_URI) 

print(client)
db = client["ytmanager"]
video_collection = db["videos"]

# print(video_collection)

def add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})

def list_videos():
    for video in video_collection.find():
        print(f"ID: {video['_id']}, Name: {video['name']} and Time: {video['time']}")

def update_video(video_id, new_name, new_time):
    try:
        result = video_collection.update_one({'_id': ObjectId(video_id)}, {"$set": {"name": new_name, "time": new_time}})
        print(f"Updated {result.modified_count} document.")
    except errors.InvalidId:
        print("Invalid video ID format.")

def delete_video(video_id):
    try:
        result = video_collection.delete_one({"_id": ObjectId(video_id)})
        print(f"Deleted {result.deleted_count} document.")
    except errors.InvalidId:
        print("Invalid video ID format.")


def main():
    while True:
        print("\n Youtube manager App")
        print("1. List all videos")
        print("2. Add a new videos")
        print("3. Update a videos")
        print("4. Delete a videos")
        print("5. Exit the app")
        choice = input("Enter your choice: ")

        if choice == '1':
            list_videos()
        elif choice == '2':
            name = input("Enter the video name: ")
            time = input("Enter the video time: ")
            add_video(name, time)
        elif choice == '3':
            video_id = input("Enter the video id to update: ")
            name = input("Enter the updated video name: ")
            time = input("Enter the updated video time: ")
            update_video(video_id, name, time)
        elif choice == '4':
            video_id = input("Enter the video id to delete: ")
            delete_video(video_id)
        elif choice == '5':
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()