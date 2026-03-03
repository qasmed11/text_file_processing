# ==================== Dictionaries Exercise ====================

# Define dictionary of movies and their information
movies = {
    "The Dark Knight": {
        "year": 2008,
        "genre": "Action",
        "director": "Christopher Nolan",
        "actors": ["Christian Bale", "Heath Ledger", "Aaron Eckhart"]
    },
    "Inception": {
        "year": 2010,
        "genre": "Sci-Fi",
        "director": "Christopher Nolan",
        "actors": ["Leonardo DiCaprio", "Joseph Gordon-Levitt", "Ellen Page"]
    },
    "Pulp Fiction": {
        "year": 1994,
        "genre": "Crime",
        "director": "Quentin Tarantino",
        "actors": ["John Travolta", "Samuel L. Jackson", "Uma Thurman"]
    }
}

# Print out the movies and their information using square bracket syntax and .keys and .values
for movie in movies:
    print(f"Movie: {movie}")
    for key, value in movies[movie].items():
        print(f"{key}: {value}")
    print()

# Update an element in the dictionary
movies["The Dark Knight"]["year"] = 2009

# Delete an element from the dictionary
del movies["Pulp Fiction"]

# Get a value from the dictionary using .get
genre = movies.get("Inception").get("genre")
print(f"The genre of Inception is {genre}.")

# Add a new movie: The user can add a new movie to the database by entering its title, genre, director, release date, and actors.
new_movie_title = input("Enter the title of the new movie: ")
new_movie_genre = input("Enter the genre of the new movie: ")   
new_movie_director = input("Enter the director of the new movie: ")
new_movie_year = int(input("Enter the year of the new movie: "))
new_movie_actors = input("Enter the actors of the new movie : ")
movies[new_movie_title] = {
    "year": new_movie_year,
    "genre": new_movie_genre,
    "director": new_movie_director,
    "actors": new_movie_actors,
}   

# Edit a movie: The user can edit any existing movie by updating its information, such as the title, genre, director, release date, or actors
edit_movie_title = input("Enter the title of the movie you want to edit: ")
if edit_movie_title in movies:
    edit_movie_genre = input("Enter the new genre of the movie: ")   
    edit_movie_director = input("Enter the new director of the movie: ")
    edit_movie_year = int(input("Enter the new year of the movie: "))
    edit_movie_actors = input("Enter the new actors of the movie : ")
    movies[edit_movie_title] = {
        "year": edit_movie_year,
        "genre": edit_movie_genre,
        "director": edit_movie_director,
        "actors": edit_movie_actors,
    }
else:
    print("Movie not found.")

    # Delete a movie: The user can delete any movie from the database.
delete_movie_title = input("Enter the title of the movie you want to delete: ")
if delete_movie_title in movies:
    del movies[delete_movie_title]
    print(f"{delete_movie_title} has been deleted.")    
else:
    print("Movie not found.")
    # View all movies: The program should display a list of all the movies in the database with their corresponding information.
print("Movies in the database:")
for movie in movies:
    print(f"Movie: {movie}")
    for key, value in movies[movie].items():
        print(f"{key}: {value}")
    print() 

    #Search movies: The program should allow the user to search for a specific movie based on its title or any other criteria, such as the director, genre, release date, or actors.
search_movie_title = input("Enter the title of the movie you want to search for: ")
if search_movie_title in movies:
    print(f"Movie: {search_movie_title}")
    for key, value in movies[search_movie_title].items():
        print(f"{key}: {value}")        
else:    print("Movie not found.")




import json

# initialize empty dictionary for storing movie data
movie_database = {}

# Function to add a new movie to the database
def add_movie():
    title = input("Enter the movie title: ")
    genre = input("Enter the movie genre: ")
    director = input("Enter the name of the director: ")
    release_date = input("Enter the release date of the movie (YYYY-MM-DD): ")
    actors = input("Enter the names of the actors (separated by commas): ")
    actors_list = actors.split(", ")
    
    movie_database[title] = {
        "genre": genre,
        "director": director,
        "release_date": release_date,
        "actors": actors_list
    }
    
    print(f"{title} has been added to the database.")

# Function to edit an existing movie in the database
def edit_movie():
    title = input("Enter the movie title to edit: ")
    if title in movie_database:
        print(f"Current information for {title}:")
        print(json.dumps(movie_database[title], indent=4))
        
        # Prompt user for updated information
        genre = input("Enter the movie genre (or press Enter to keep current value): ")
        director = input("Enter the name of the director (or press Enter to keep current value): ")
        release_date = input("Enter the release date of the movie (YYYY-MM-DD) (or press Enter to keep current value): ")
        actors = input("Enter the names of the actors (separated by commas) (or press Enter to keep current value): ")
        actors_list = actors.split(", ")
        
        # Update the dictionary with the new information
        if genre:
            movie_database[title]["genre"] = genre
        if director:
            movie_database[title]["director"] = director
        if release_date:
            movie_database[title]["release_date"] = release_date
        if actors:
            movie_database[title]["actors"] = actors_list
        
        print(f"{title} has been updated.")
    else:
        print(f"{title} is not in the database.")

# Function to delete a movie from the database
def delete_movie():
    title = input("Enter the movie title to delete: ")
    if title in movie_database:
        del movie_database[title]
        print(f"{title} has been deleted from the database.")
    else:
        print(f"{title} is not in the database.")

# Function to view all movies in the database
def view_all_movies():
    print("All movies in the database:")
    for movie, info in movie_database.items():
        print(f"{movie}: {json.dumps(info, indent=4)}")

# Function to search for a movie based on user-specified criteria
def search_movies():
    print("Search movies in the database:")
    criteria = input("Enter the search criteria: ")
    matches = []
    for movie, info in movie_database.items():
        if criteria in movie or criteria in info["genre"] or criteria in info["director"] or criteria in info["actors"]:
            matches.append(movie)
    if matches:
        print("Matches found:")
        for match in matches:
            print(f"{match}: {json.dumps(movie_database[match], indent=4)}")
    else:
        print("No matches found.")

# Function to save movie data to a file
def save_data():
    filename = input("Enter the filename to save to: ")
    with open(filename, "w") as file:
        json.dump(movie_database, file, indent=4)
    print("Data saved successfully.")

# Function to load movie data from a file
def load_data():
    filename = input("Enter the filename to load from: ")
    with open(filename, "r") as file:
        data = json.load(file)
    global movie_database
    movie_database = data
    print("Data loaded successfully.")

# Main program loop
while True:
    print("\n==== Movie Database Management System ====\n")
    print("1. Add a new movie")
    print("2. Edit an existing movie")
    print("3. Delete a movie")
    print("4. View all movies")
    print("5. Search movies")
    print("6. Save data to file")
    print("7. Load data from file")
    print("8. Exit\n")
    choice = input("Enter your choice: ")

    if choice == "1":
        add_movie()
    elif choice == "2":
        edit_movie()
    elif choice == "3":
        delete_movie()
    elif choice == "4":
        view_all_movies()
    elif choice == "5":
        search_movies()
    elif choice == "6":
        save_data()
    elif choice == "7":
        load_data()
    elif choice == "8":
        exit()
    else:
        print("Invalid choice. Please try again.")


# Save and load data: The program should have the ability to save and load data to and from a file to ensure that movie data is not lost between program sessions.
# Function to save movie data to a file
def save_data():
    filename = input("Enter the filename to save to: ")
    with open(filename, "w") as file:
        json.dump(movie_database, file, indent=4)
    print("Data saved successfully.")

# Function to load movie data from a file
def load_data():
    filename = input("Enter the filename to load from: ")
    with open(filename, "r") as file:
        data = json.load(file)
    global movie_database
    movie_database = data
    print("Data loaded successfully.")  


# Main program loop
while True:
    print("\n==== Movie Database Management System ====\n")
    print("1. Add a new movie")
    print("2. Edit an existing movie")
    print("3. Delete a movie")
    print("4. View all movies")
    print("5. Search movies")
    print("6. Save data to file")
    print("7. Load data from file")
    print("8. Exit\n")
    choice = input("Enter your choice: ").strip()

    if choice == "1":
        add_movie()
    elif choice == "2":
        edit_movie()
    elif choice == "3":
        delete_movie()
    elif choice == "4":
        view_all_movies()
    elif choice == "5":
        search_movies()
    elif choice == "6":
        save_data()
    elif choice == "7":
        load_data()
    elif choice == "8":
        exit()
    else:
        print("Invalid choice. Please try again.")
