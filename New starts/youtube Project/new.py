import json

def load_date():
    try:
        with open('youtube.txt','r') as file:
            test = json.load(file)
            # print(test)
            return test
    except FileNotFoundError:
        return []

def save_data_helper(videos):
    with open('youtube.txt','w') as file:
        json.dump(videos, file)

def list_all_videos(videos):
    print("\n")
    print("*" * 70)
    for index, video in enumerate(videos, start=1):
        print(f"{index}. {video['name']}, Duration: {video['time']} ")
    print("\n")
    print("*" * 70)

def add_videos(videos):
    name = input("Enter Video Name: ")
    time = input("Enter Video Time: ")
    videos.append({'name':name, 'time': time})
    save_data_helper(videos)

def update_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter The Video Number To Update: "))
    if 1<= index <= len(videos):
        name = input("Enter New Video name: ")
        time = input("Enter New Video Time: ")
        videos[index-1] = {'name':name, 'time':time}
        save_data_helper(videos)
    else:
        print("Invalid Index Selected")

def delete_videos(videos):
    list_all_videos(videos)
    index = int(input("Enter The Video Number To Deleted: "))
    if 1 <= index <= len(videos):
        del videos[index-1]
        save_data_helper(videos)
        print("Successfully Deleted Video")
    else:
        print("Invalid Video Index Selected")

    

def main():
    videos = load_date()
    while True:
        print("\n Youtube manager | choose an option: ")
        print("1: List all youtube videos")
        print("2: Add a youtube videos")
        print("3: Update a youtube videos details")
        print("4: Delete a youtube videos")
        print("5: Exit the App")
        choice = input("Enter your choice: ")
        # print(videos)
        
        match choice:
            case '1':
                list_all_videos(videos)
            case '2':
                add_videos(videos)
            case '3':
                update_videos(videos)
            case '4':
                delete_videos(videos)
            case '5':
                break
            case _:
                print("Invalid Choice")

if __name__ == "__main__":
    main()
            