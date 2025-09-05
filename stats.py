def get_word_count(text):
    word_count = len(text.split())
    return word_count

def char_count(text):
    char_count = {}
    for charct in text.lower():
        if charct not in char_count:
            char_count[charct] = 1
        else:
            char_count[charct] +=1
    return char_count

def sort_char_counts(char_counts):
    char_list = [
        {"char": ch, "num": count}
        for ch, count in char_counts.items()
        if ch.isalpha()
    ]
    char_list.sort(key=lambda x: x["num"], reverse=True)
    return char_list
