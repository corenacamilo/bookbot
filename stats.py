def count_words(book):
    return len(book.split())

def count_character(book):
    book_dic = {}

    for char in book.lower():
        if char in book_dic:
            book_dic[char] += 1
        else:
            book_dic[char] = 1
        
    return book_dic

def sorted_list(book):
    book = count_character(book)
    list_sorted = sorted(book.items(), key=lambda item: item[1], reverse=True)
    for char, count in list_sorted:
        if char.isalpha():
            print(f"{char}: {count}")