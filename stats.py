def get_book_text(filepath: str) -> str:
    with open(filepath) as file:
        return file.read()
    
def get_words_count(file_content: str) -> int:
    words = file_content.split()
    return len(words)

def get_characters_count(file_content : str) -> dict:
    characters = {}
    for char in file_content:
        lower_char = char.lower()
        characters[lower_char] = characters.get(lower_char, 0) + 1
    return characters

def sort_on(items : dict, key="num") -> int:
    return items["num"]

def get_sorted_list_of_characters_with_counts(characters_count_dict: dict) -> list:
    list_of_dicts = []
    for key, value in characters_count_dict.items():
        temp_dict = {}
        temp_dict["char"] = key
        temp_dict["num"] = value
        list_of_dicts.append(temp_dict)
    list_of_dicts.sort(key=sort_on, reverse=True)
    return list_of_dicts