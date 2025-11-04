from pymongo import MongoClient
from bson import ObjectId

client = MongoClient("mongodb+srv://youtubepy:youtubepy@test.xojwnuw.mongodb.net/ytmanager", tlsAllowInvalidCertificates=True)
# Not a good idea to include id and password in code files
#  tlsAllowInvalidCertificates=True - Not a good way to handle ssl

print(client)
db = client["ytmanager"]
video_collection = db["videos"]

# print(video_collection)

def add_video(name, time):
    video_collection.insert_one({"name": name, "time": time})

def list_videos():
    videos = video_collection.find()
    if video_collection.count_documents({}) == 0:
        print("No videos found in the database.")
        return
    
    for video in videos:
        # Use .get() method to safely access fields with default values
        video_id = video.get('_id', 'N/A')
        video_name = video.get('name', 'Unknown')
        video_time = video.get('time', 'Unknown')
        print(f"ID: {video_id}, Name: {video_name} and Time: {video_time}")

def update_video(video_id, new_name, new_time):
    result = video_collection.update_one(
        {'_id': ObjectId(video_id)}, 
        {"$set": {"name": new_name, "time": new_time}}
    )
    if result.matched_count > 0:
        print("Video updated successfully!")
    else:
        print("Video not found!")

def delete_video(video_id):
    result = video_collection.delete_one({"_id": ObjectId(video_id)})
    if result.deleted_count > 0:
        print("Video deleted successfully!")
    else:
        print("Video not found!")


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
            print("Video added successfully!")
        elif choice == '3':
            video_id = input("Enter the video id to update: ")
            name = input("Enter the updated video name: ")
            time = input("Enter the updated video time: ")
            update_video(video_id, name, time)
        elif choice == '4':
            video_id = input("Enter the video id to delete: ")
            delete_video(video_id)
        elif choice == '5':
            print("Exiting the app. Goodbye!")
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()