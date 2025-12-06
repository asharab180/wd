# Program: Advanced Python Functions with List Comprehension

def main():
    # Get all words starting with a vowel from a sentence
    sentence = "Advanced Python Functions are very powerful"
    
    vowel_words = [word for word in sentence.split() if word[0].lower() in "aeiou"]
    
    print("Original sentence:", sentence)
    print("Words starting with a vowel (List Comprehension):", vowel_words)

if __name__ == "__main__":
    main()
