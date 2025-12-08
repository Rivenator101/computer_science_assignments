#---------------------------------------------------------------------------------------
# DESCRIPTION: HERO MEDIA LIBRARY
# FILE NAME: ANWAR_RIVEN_HERO_MEDIA.py
# TEACHER: MR. PALLADINI
# COURSE: ICS3U
# NAME : Riven
#---------------------------------------------------------------------------------------

#---------------------------------------------------------------------------------------
# INSTRUCTIONS:
# CHOOSE A TOPIC TO CENTER YOUR PROGRAM AROUND LIKE BOOKS, MOVIES, VIDEO GAMES, ETC.
# THE PROGRAM WILL READ/WRITE FROM 3 SEPERATE FILES.
# FOR EXAMPLE IF YOUR TOPIC IS BOOKS THEN YOU MIGHT BE DEALING WITH THE FOLLOWING:
#
# FILE 1: ROWS OF BOOK TITLES
# FILE 2: ROWS OF YEAR RELEASED
# FILE 3: ROWS OF BOOK RATING
#
# THINK OF EACH FILE IN TERMS OF ROWS OF DATA.
# UNDERSTAND THAT A ROW OF DATA IN 1 FILE CORRESPONDS TO THE SAME ROW IN ANOTHER FILE,
# SO YOU CAN'T CHANGE THE ORDER OF THE INFORMATION IN THE FILES.
#
# DO NOT USE ANY GLOBAL VARIABLES
#
# THE FOLLOWING ARE THE ONLY FUNCTIONS THAT CAN BE DEFINED.
# RENAME EACH FUNCTION WITH A DESCRIPTIVE AND APPROPRIATE NAME.
# DO NOT CHANGE THE ORDER OF THE FUNCTIONS.
# THE main() FUNCTION IS THE ONLY FUNCTION THAT CAN CALL OTHER FUNCTIONS.
#
# RENAME THIS FILE AND SUBMIT IT WHEN DONE.
#---------------------------------------------------------------------------------------

# Function 1: Display menu
def display_menu():
    print("\n--- HERO MEDIA MENU ---")
    print("1. Show all Batman media")
    print("2. Show all Marvel media")
    print("3. Add a new entry")
    print("4. Delete an entry")
    print("5. Search for an entry")
    print("6. Quit")
    choice = input("Enter your choice (1-6): ")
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
def display_entries(titles, years, ratings, franchise_name):
    if not titles:
        print(f"No {franchise_name} media found.")
        return
    print(f"\n--- {franchise_name} MEDIA LIST ---")
    for i in range(len(titles)):
        print(f"{i+1}. {titles[i]} ({years[i]}) - Rating: {ratings[i]}/10")

# Function 5: Add a new entry
def add_entry(titles, years, ratings, franchise_name):
    title = input(f"Enter {franchise_name} title: ")
    year = input("Enter year released: ")
    rating = input("Enter rating (1-10): ")
    titles.append(title)
    years.append(year)
    ratings.append(rating)
    print(f"{title} added successfully!")

# Function 6: Delete an entry
def delete_entry(titles, years, ratings, franchise_name):
    display_entries(titles, years, ratings, franchise_name)
    if not titles:
        return
    choice = int(input(f"Enter the number of the {franchise_name} entry to delete: "))
    if 1 <= choice <= len(titles):
        removed = titles.pop(choice - 1)
        years.pop(choice - 1)
        ratings.pop(choice - 1)
        print(f"{removed} deleted successfully!")
    else:
        print("Invalid choice.")

# Function 7: Search for an entry
def search_entry(titles, years, ratings, franchise_name):
    search = input(f"Enter the {franchise_name} title to search: ")
    found = False
    for i in range(len(titles)):
        if search.lower() == titles[i].lower():
            print(f"Found: {titles[i]} ({years[i]}) - Rating: {ratings[i]}/10")
            found = True
            break
    if not found:
        print(f"{search} not found in {franchise_name} media.")

# Main function
def main():
    batman_titles = read_file("batman_titles.txt")
    batman_years = read_file("batman_years.txt")
    batman_ratings = read_file("batman_ratings.txt")
    
    marvel_titles = read_file("marvel_titles.txt")
    marvel_years = read_file("marvel_years.txt")
    marvel_ratings = read_file("marvel_ratings.txt")

    while True:
        choice = display_menu()
        if choice == "1":
            display_entries(batman_titles, batman_years, batman_ratings, "Batman")
        elif choice == "2":
            display_entries(marvel_titles, marvel_years, marvel_ratings, "Marvel")
        elif choice == "3":
            universe = input("Add to Batman or Marvel? ").strip().lower()
            if universe == "batman":
                add_entry(batman_titles, batman_years, batman_ratings, "Batman")
                write_file("batman_titles.txt", batman_titles)
                write_file("batman_years.txt", batman_years)
                write_file("batman_ratings.txt", batman_ratings)
            elif universe == "marvel":
                add_entry(marvel_titles, marvel_years, marvel_ratings, "Marvel")
                write_file("marvel_titles.txt", marvel_titles)
                write_file("marvel_years.txt", marvel_years)
                write_file("marvel_ratings.txt", marvel_ratings)
            else:
                print("Invalid universe choice.")
        elif choice == "4":
            universe = input("Delete from Batman or Marvel? ").strip().lower()
            if universe == "batman":
                delete_entry(batman_titles, batman_years, batman_ratings, "Batman")
                write_file("batman_titles.txt", batman_titles)
                write_file("batman_years.txt", batman_years)
                write_file("batman_ratings.txt", batman_ratings)
            elif universe == "marvel":
                delete_entry(marvel_titles, marvel_years, marvel_ratings, "Marvel")
                write_file("marvel_titles.txt", marvel_titles)
                write_file("marvel_years.txt", marvel_years)
                write_file("marvel_ratings.txt", marvel_ratings)
            else:
                print("Invalid universe choice.")
        elif choice == "5":
            universe = input("Search in Batman or Marvel? ").strip().lower()
            if universe == "batman":
                search_entry(batman_titles, batman_years, batman_ratings, "Batman")
            elif universe == "marvel":
                search_entry(marvel_titles, marvel_years, marvel_ratings, "Marvel")
            else:
                print("Invalid universe choice.")
        elif choice == "6":
            print("Goodbye, hero fan!")
            break
        else:
            print("Invalid choice. Please select 1-6.")

# MAIN PROGRAM
main()
