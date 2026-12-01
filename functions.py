def get_nickname():
    while True:
        name = input("Enter your nickname: ").strip()
        if name:
            return name
        print("Nickname cannot be empty.")


def get_choice(options):
    while True:
        for i, option in enumerate(options, 1):
            print(str(i) + ". " + option)
        choice = input("Enter your choice: ")
        if choice in ["1", "2", "3"]:
            return int(choice) - 1
        print("Invalid choice. Try again.")


def ask_chapter_again():
    while True:
        choice = input("1. Continue   2. Replay chapter: ")
        if choice == "1":
            return False
        elif choice == "2":
            return True
        print("Invalid choice.")
