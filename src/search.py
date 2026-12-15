# Keyword search core: tokenizer and inverted index

def tokenize(text):
    return text.lower().split()

if __name__ == "__main__":
    word = input("Please enter the test words: ")
    print(tokenize(word))
