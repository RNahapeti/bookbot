from stats import word_count, char_count, char_sort

def main():
    file_path = "books/frankenstein.txt"
    book_text = get_book_text(file_path) # Assign whole book as string to book_text.
    num_words = word_count(book_text) # Assign word count to variable.
    num_char = char_count(book_text) # Assign character count to variable.
    sorted_list = char_sort(num_char) # Assign new list of dictionaries to variable.
#---Structured report output---
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for dict in sorted_list:
        print(f"{dict["char"]}: {dict["num"]}")
    print("============= END ===============")
    
def get_book_text(file_path):
    with open(file_path) as f:
        book_text = f.read()
    return book_text


main()