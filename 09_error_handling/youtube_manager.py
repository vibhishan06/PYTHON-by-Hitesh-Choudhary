import json

def load_data():
    try:
        with open('youtube.txt', 'r') as file:
            test = json.load(file)
            # print(type(test))
            return test
    except FileNotFoundError:
        return []
    
def save_data_helper(videos):
    with open('youtube.txt', 'w') as file:
        json.dump(videos, file)    

def list_all_videos(videos):
    print("\n")
    print("*" * 70)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']}, Duration: {video['time']} ")
    print("\n")
    print("*" * 70)

def add_video(videos):
    name = input("Enter the name of the Video: ")
    time = input("Enter the duration of the Video: ")
    videos.append({'name': name, 'time': time})
    save_data_helper(videos)


def update_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the video number to update "))
    if 1 <= index <= len(videos):
        name = input("Enter the new Video name ")
        time = input("Enter the new Video duration ")
        videos[index-1] = {'name' : name, 'time' : time}
        save_data_helper(videos)
    else:
        print("Invalid Index Selected")

def delete_video(videos):
    list_all_videos(videos)
    index = int(input("Enter the Video number you want to delete "))
    if 1<= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
    else:
        print("Invalid Video Index Selected")


def main():
    videos = load_data()
    while True:
        print("\n PYTHON PROJECT by Vinamra Kumar Shukla")
        print("\n Youtube Manager | Choose an Option- ")
        print("1. List all Youtube Videos ")
        print("2. Add a Youtube Video ")
        print("3. Update a Youtube Video Details ")
        print("4. Delete a Youtube Video ")
        print("5. Exit the app ")
        choice = input("Enter Your Choice: ")
        # print(videos)

        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_video(videos)
            case '3':
                update_video(videos)
            case '4':
                delete_video(videos)
            case '5':
                break
            case _:
                print("Invalid Choice")

if __name__ == "__main__":
    main()