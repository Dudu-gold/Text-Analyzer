import string

class TextAnalyzer:
    def __init__(self, text):
        self.text = text.lower()

    def clean_text(self):
        translator = str.maketrans('', '', string.punctuation)
        return self.text.translate(translator)

    def word_count(self):
        words = self.clean_text().split()
        return len(words)

    def char_count(self):
        return len(self.text)

    def word_frequency(self):
        words = self.clean_text().split()
        frequency = {}
        
        for word in words:
            frequency[word] = frequency.get(word, 0) + 1
        return frequency

    def most_common_words(self, n=5):
        frequency = self.word_frequency()
        sorted_words = sorted(frequency.items(), key=lambda item: item[1], reverse=True)
        return sorted_words[:n]
    
    def sentence_count(self):
        sentences = self.text.split('.')
        return len([s for s in sentences if s.strip()])

    def punctuation_count(self):
        return sum(1 for char in self.text if char in string.punctuation)
    
def main():
    # Ask user for file or manual input
    file_name = input("Enter file name to read (or press Enter to type/paste manually): ")

    if file_name.strip():  # file mode
        try:
            with open(file_name, "r", encoding="utf-8") as f:
                text = f.read()
        except FileNotFoundError:
            print("File not found! Switching to manual input.")
            text = input("Enter text to analyze:\n")
    else:  # manual input mode
        text = input("Enter text to analyze:\n")
    
    # Create analyzer object
    analyzer = TextAnalyzer(text)

    # Print text analysis report
    print("\n--- Text Analysis Report ---") 
    print("Word Count:", analyzer.word_count())
    print("Character Count:", analyzer.char_count())
    print("Sentence Count:", analyzer.sentence_count())
    print("Punctuation Count:", analyzer.punctuation_count())
    print("Word Frequency:", analyzer.word_frequency())

    # Print most common words
    print("\nMost Common Words:")
    for word, count in analyzer.most_common_words():
        print(f"{word}: {count}")

    # Mental health check
    mental_health_words = ["sad", "anxious", "hopeless", "depressed"]
    for word in analyzer.word_frequency().keys():
        if word in mental_health_words:
            print(f"⚠️ Possible mental health concern: {word}")

if __name__ == "__main__":
    main()
