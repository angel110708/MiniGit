import os

def init():
    os.makedirs("minigit_repo", exist_ok=True)
    os.makedirs("minigit_repo/commits", exist_ok=True)
    print("Repository created!")
    with open("minigit_repo/notes.txt","a") as file:
        pass

def commit():
    message = input("Enter commit message: ")
    content = input("Enter file content: ")
    with open("minigit_repo/notes.txt","w") as file:
        file.write(content)

    files = os.listdir("minigit_repo/commits")
    version = len(files) + 1

    filename = f"minigit_repo/commits/version{version}.txt"
    
    with open(filename, "w") as file:
        file.write(content)
    with open(filename, "a") as file:
        file.write("\nCommit : " + message)    

    print("Version", version, "saved!")
def log():
    files = os.listdir("minigit_repo/commits")

    for filename in files:
        print("\n", filename)

        with open("minigit_repo/commits/" + filename, "r") as file:
            content = file.read()
            print(content)
def status():
    folder = "minigit_repo/commits"

    files = os.listdir(folder)

    if len(files) == 0:
        print("No commits yet!")
        return

    latest = files[-1]

    with open(folder + "/" + latest, "r") as file:
        saved_content = file.read()

    saved_content = saved_content.split("\nCommit : ")[0]

    with open("minigit_repo/notes.txt", "r") as file:
        current_content = file.read()

    if saved_content == current_content:
        print("No changes detected!")
    else:
        print("File has changed!")
def restore():
    folder = "minigit_repo/commits"

    version = input("Enter version number to restore: ")

    filename = folder + "/version" + version + ".txt"

    try:
        with open(filename, "r") as file:
            content = file.read()

        content = content.split("\nCommit : ")[0]

        message = "Restored from version " + version

        files = os.listdir(folder)
        new_version = len(files) + 1

        new_filename = folder + "/version" + str(new_version) + ".txt"

        with open(new_filename, "w") as file:
            file.write(content)
            file.write("\nCommit : " + message)

        print("Version", new_version, "restored and saved!")

    except FileNotFoundError:
        print("Version not found!")
def menu():
    while True:
        print("\n--- MiniGit Menu ---")
        print("1. Create Repository")
        print("2. Commit")
        print("3. View History")
        print("4. Check Status")
        print("5. Restore Version")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            init()

        elif choice == "2":
            commit()

        elif choice == "3":
            log()

        elif choice == "4":
            status()

        elif choice == "5":
            restore()

        elif choice == "6":
            print("MiniGit closed!")
            break

        else:
            print("Invalid choice!")


menu()        
init()
commit()
log()
status()
restore()
