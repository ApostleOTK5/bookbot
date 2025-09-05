from stats import get_word_count
from stats import char_count
from stats import sort_char_counts
import sys

def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()
    

def main():
    if len(sys.argv)<2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        book_text = get_book_text(sys.argv[1])
        total_words = get_word_count(book_text)
        charact_count = char_count(book_text)
        sorted_charct_count = sort_char_counts(charact_count)

        print("============ BOOKBOT ============\nAnalyzing book found at books/frankenstein.txt...\n----------- Word Count ----------")
        print(f'Found {total_words} total words')
        print("--------- Character Count -------")
        for item in sorted_charct_count:
            print(f"{item['char']}: {item['num']}")
        print("============= END ===============")

if __name__ == "__main__":
    main()