def get_num_words(file_text):
    file_words = file_text.split()
    word_count = len(file_words)
    return word_count

def get_num_char(file_text):
    chars_nums_dict = {}
    for char in file_text.lower():
        if char in chars_nums_dict:
            chars_nums_dict[char] += 1
        else:
            chars_nums_dict[char] = 1
    return chars_nums_dict

def sort_on(item: tuple[str, int]) -> int:
    return item[1]

def chars_dict_to_sorted_list(chars_nums_dict: dict[str, int]) -> list[tuple[str, int]]:
    chars_nums_list = []
    for char in chars_nums_dict:
        chars_nums_list.append((char, chars_nums_dict[char]))
    return sorted(chars_nums_list, reverse=True, key=sort_on)

def get_sorted(chars_nums_dict):
    chars_nums_list = []
    for char in chars_nums_dict:
        chars_nums_list.append({"char": char, "num": chars_nums_dict[char]})
    def sort_on(items):
        return items["num"]
    chars_nums_list.sort(reverse=True, key=sort_on)
    return chars_nums_list
