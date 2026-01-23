def main():
    file_path = "books/frankenstein.txt"
#    print(get_book_text(file_path)) # Test if opening and reading book file works.
    book_text = get_book_text(file_path)
    print(word_count(book_text)) # Test if word count function works.
    
def get_book_text(file_path):
    with open(file_path) as f:
        book_text = f.read()
    return book_text

def word_count(text):
    word_list = text.split()
    num_words = len(word_list)
    return num_words

main()