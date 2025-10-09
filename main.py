import sys
from stats import count_words, count_character, sorted_list

def get_book_text(filepath):  
    with open(filepath) as f:
        file_contents = f.read()
        
        return file_contents


def main():

        if len(sys.argv) != 2:
            print("Usage: python3 main.py <path_to_book>")
            sys.exit(1)

        print("=============== BOOKBOT ================")
        filepath = sys.argv[1]
        book = get_book_text(filepath)
        print(f"Analyzing book found at {filepath}...")
        
        
        word_count = count_words(book)
        print("----------- Word Count ----------------")
        print(f"Found {word_count} total words")

        #character_count = count_character(book)
        #print(character_count)
        print("---------- Character Count ------------")
        list_sorted_book = sorted_list(book)
        print(list_sorted_book)

        print("================ END =====================")


main()
