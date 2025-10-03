import sys
from stats import get_words_count, get_book_text ,get_characters_count, get_sorted_list_of_characters_with_counts
def main():
    system_argv = sys.argv
    if len(system_argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = system_argv[1]
    words = get_words_count(get_book_text(file_path))
    characters_count = get_characters_count(get_book_text(file_path))
    sorted_characters = get_sorted_list_of_characters_with_counts(characters_count)

    print("========== BOOKBOT ===========")
    print(f"Analyzing book found at {file_path}...")
    print("---------- Word Count ----------")
    print(f"Found {words} total words")
    print("---------- Character Count ----------")
    for item in sorted_characters:
        if item['char'].isalpha():  # Only print alphabetic characters
            print(f"{item['char']}: {item['num']}")
    print("========== END ==========")

main()