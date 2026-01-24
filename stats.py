def word_count(text):
    word_list = text.split()
    num_words = len(word_list)
    return num_words

def char_count(text):
    char_dict = {}

    for char in text.lower():
        if char not in char_dict:
            char_dict[char] = 1
        else:
            char_dict[char] += 1
    return char_dict

def char_sort(char_dict):
    char_dict_list = [] # empty list that will hold multiple dictionaries with two key-value pairs: {"char": "b", "num" 4868}.
    
    def sort_on(items): # helper funtion for sorting - not sure how or why this works yet.
        return items["num"]
    
    for char in char_dict:
        if char.isalpha(): # Only want to include alphabetical characters.
            new_dict = {}
            new_dict["char"] = char # add first key/value pair.
            new_dict["num"] = char_dict[char] # add second key/value pair.
            char_dict_list.append(new_dict) # add both key/value pairs to char_dict_list as list item.

    char_dict_list.sort(reverse=True, key=sort_on) # sort our list of dictionary items using the value of the "num" key within each dictionary item.
    return char_dict_list