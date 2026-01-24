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