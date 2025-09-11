def count_words(text):
    words = text.split()
    return len(words)
  
def number_of_letters(text):
    #make all charcters lower
    text = text.lower()
    #new dictionary
    charc_count ={}
    for charcter in text:
        if charcter in charc_count:
            charc_count [charcter] += 1
        else:
            charc_count[charcter] = 1
    return charc_count

def sort_on (letters):
    return letters ["num"]

def get_sorted_char_list(raw_data):
    new_list = []
    for item, item_value in raw_data.items():
        new_list.append({"char": item, "num" :item_value})

    new_list.sort( reverse=True,key=sort_on)
    return new_list 