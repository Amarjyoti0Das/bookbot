import sys
from stats import get_num_words, get_num_char, chars_dict_to_sorted_list

DEFAULT_BOOK_PATH = "books/frankenstein.txt"

def get_file_text(file_path):
    file_text = ""
    with open(file_path) as file:
        file_text = file.read()
    return file_text

def main():
    if len(sys.argv) > 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = sys.argv[1] if len(sys.argv) == 2 else DEFAULT_BOOK_PATH
    file_text = get_file_text(file_path)
    word_count = get_num_words(file_text)
    chars_nums_list = chars_dict_to_sorted_list(get_num_char(file_text))
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    print(chars_nums_list)
    print("============= END ===============")

main()
