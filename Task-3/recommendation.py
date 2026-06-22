movie_database = {
    "Avatar": ["Interstellar", "The Martian", "Gravity"],
    "Interstellar": ["Inception", "Gravity", "The Martian"],
    "Inception": ["Interstellar", "Tenet", "Shutter Island"],
    "Titanic": ["The Notebook", "Avatar", "A Walk to Remember"],
    "Bahubali": ["RRR", "Magadheera", "Eega"],
    "RRR": ["Bahubali", "Magadheera", "Pushpa"],
    "Pushpa": ["KGF", "Salaar", "RRR"],
    "KGF": ["Salaar", "Pushpa", "Vikram"],
    "Salaar": ["KGF", "Pushpa", "Bahubali"],
    "Vikram": ["Leo", "KGF", "Master"],
    "Leo": ["Vikram", "Master", "Kaithi"],
    "Master": ["Leo", "Vikram", "Kaithi"]
}


def display_movies():
    print("\nAvailable Movies:")
    print("-" * 30)

    for movie in sorted(movie_database.keys()):
        print(movie)

    print("-" * 30)


def recommend_movie(movie_name):
    if movie_name in movie_database:
        print(f"\nRecommendations based on '{movie_name}':")
        print("-" * 40)

        for movie in movie_database[movie_name]:
            print("⭐", movie)

    else:
        print("\nMovie not found in database.")
        print("Please choose a movie from the available list.")


def main():
    print("=" * 50)
    print("🎬 MOVIE RECOMMENDATION SYSTEM")
    print("=" * 50)

    while True:
        print("\n1. Show Available Movies")
        print("2. Get Recommendations")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            display_movies()

        elif choice == "2":
            movie = input("\nEnter movie name: ").strip()
            recommend_movie(movie)

        elif choice == "3":
            print("\nThank you for using the Recommendation System!")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()