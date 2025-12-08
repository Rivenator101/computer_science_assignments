#---------------------------------------------------------------------------------------
# DESCRIPTION: BATMAN MEDIA LIBRARY
# FILE NAME: ANWAR_RIVEN_BATMAN_MEDIA.py
# TEACHER: MR. PALLADINI
# COURSE: ICS3U
# NAME : Riven
#---------------------------------------------------------------------------------------

# Function 1: Display menu
def display_menu():
    print("\n--- 🦇🦇🦇 BATMAN MEDIA MENU 🦇🦇🦇 ---")
    print("1. Show all Batman media (RAAAAAAHHH YAYYYYYY I LOVE BATMAN!!!)")
    print("2. Add a new entry <3 ;D")
    print("3. Delete an entry </3 ;-;")
    print("4. Search for an entry !!!")
    print("5. Quit (Goodbye, Batman fan! ;3)")
    choice = input("🦇🦇 Enter your choice 🦇🦇 (1-5): ")
    return choice

# Function 2: Read file
def read_file(filename):
    try:
        with open(filename, "r") as file:
            return [line.strip() for line in file.readlines()]
    except FileNotFoundError:
        return []

# Function 3: Write file
def write_file(filename, data):
    with open(filename, "w") as file:
        for item in data:
            file.write(str(item) + "\n")

# Function 4: Display entries
def display_entries(titles, years, ratings):
    if not titles:
        print("No Batman media found.")
        return
    print("\n--- 🦇🦇🦇 BATMAN MEDIA LIST 🦇🦇🦇 ---")
    for i in range(len(titles)):
        print(f"{i+1}. {titles[i]} ({years[i]}) - Rating: {ratings[i]}/10")

# Function 5: Add a new entry
def add_entry(titles, years, ratings):
    title = input("Enter Batman title: ")
    year = input("Enter year released: ")
    rating = input("Enter rating (1-10): ")
    titles.append(title)
    years.append(year)
    ratings.append(rating)
    print(f"{title} added successfully!!!!!!!!!!")

# Function 6: Delete an entry
def delete_entry(titles, years, ratings):
    display_entries(titles, years, ratings)
    if not titles:
        return
    choice = int(input("Enter the number of the entry to delete: "))
    if 1 <= choice <= len(titles):
        removed = titles.pop(choice - 1)
        years.pop(choice - 1)
        ratings.pop(choice - 1)
        print(f"{removed} deleted successfully! ;(")
    else:
        print("Invalid choice. OOPSIE WOOPSIE!!!")

# Function 7: Search for an entry
def search_entry(titles, years, ratings):
    search = input("Enter the Batman title to search: ")
    found = False
    for i in range(len(titles)):
        if search.lower() == titles[i].lower():
            print(f"Found: {titles[i]} ({years[i]}) - Rating: {ratings[i]}/10")
            found = True
            break
    if not found:
        print(f"{search} not found in the Batman library ;( BUT YOU CAN ADD IT!!!")

# Main function
def main():
    titles = read_file("titles.txt")
    years = read_file("years.txt")
    ratings = read_file("ratings.txt")

    while True:
        choice = display_menu()
        if choice == "1":
            display_entries(titles, years, ratings)
        elif choice == "2":
            add_entry(titles, years, ratings)
            write_file("titles.txt", titles)
            write_file("years.txt", years)
            write_file("ratings.txt", ratings)
        elif choice == "3":
            delete_entry(titles, years, ratings)
            write_file("titles.txt", titles)
            write_file("years.txt", years)
            write_file("ratings.txt", ratings)
        elif choice == "4":
            search_entry(titles, years, ratings)
        elif choice == "5":
            print("Goodbye, Batman fan!")
            break
        else:
            print("Invalid choice. Oops Please select 1-5.")

# MAIN PROGRAM
main()
# END OF PROGRAM
#---------------------------------------------------------------------------------------
