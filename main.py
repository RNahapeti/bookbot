def main():
    file_path = "books/frankenstein.txt"
    print(get_book_text(file_path))
    
def get_book_text(file_path):
    with open(file_path) as f:
        book_text = f.read()
    return book_text

main()