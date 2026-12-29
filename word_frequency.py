def analyze_text(sentence):
    # Convert text to lowercase and split into a list of words
    words = sentence.lower().split()
    
    # A set automatically removes duplicate words
    unique_words = set(words)
    
    # A dictionary to count how many times each word appears
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
        
    return unique_words, frequency

# Main execution
sample = "Python is easy and Python is powerful"
unique, counts = analyze_text(sample)

print("Unique Words:", unique)
print("Word Counts:", counts)
