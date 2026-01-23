def main():
    file_path = "books/frankenstein.txt"
    book_text = get_book_text(file_path) # Assign whole book as string to book_text.
    num_words = word_count(book_text) # Assign word count to variable.
    print(f"Found {num_words} total words") # Test if word count function works as intended.
    
def get_book_text(file_path):
    with open(file_path) as f:
        book_text = f.read()
    return book_text

def word_count(text):
    word_list = text.split()
    num_words = len(word_list)
    return num_words

main()