
from stats import count_words, number_of_letters, get_sorted_char_list
import sys

def get_book_text(path):
    with open(path) as f:
        return f.read()
    


def main():
    if len(sys.argv) < 2:
        print ("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    else:
        filepath = sys.argv[1]
    text = get_book_text(filepath)
  
    
    print ("============ BOOKBOT ============")
    print (f"Analyzing book found at {filepath}")
    print("----------- Word Count ----------")

    num_words = count_words(text)

    print (f"Found {num_words} total words")
    print ("--------- Character Count -------")
    
    letter_count = number_of_letters(text)
    sorted_letters = get_sorted_char_list(letter_count)

    for item in sorted_letters:
        charc = item["char"]  # Get the character string
        total_num = item["num"] # Get the number
        if charc.isalpha():     # ONLY check if charc is alphabetical
            print(f"{charc}: {total_num}") # Then print
    print ("============= END ===============")

    
main()

