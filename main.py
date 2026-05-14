class VocabularyTrainer:
    def __init__(self):
        self.words = {}
        self.score = 0

    def add_word(self, word, translation):
        self.words[word] = translation

    def remove_word(self, word):
        if word in self.words:
            del self.words[word]

    def practice(self):
        for word, translation in self.words.items():
            user_answer = input(f"What is the translation of '{word}'? ")
            if user_answer.lower() == translation.lower():
                self.score += 1
                print("Correct!")
            else:
                print(f"Sorry, the correct answer is '{translation}'")

    def review(self):
        for word, translation in self.words.items():
            print(f"{word} - {translation}")

    def show_score(self):
        print(f"Your current score is {self.score} out of {len(self.words)}")


def main():
    trainer = VocabularyTrainer()
    while True:
        print("\n1. Add word")
        print("2. Remove word")
        print("3. Practice")
        print("4. Review")
        print("5. Show score")
        print("6. Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            word = input("Enter a word: ")
            translation = input("Enter the translation: ")
            trainer.add_word(word, translation)
        elif choice == "2":
            word = input("Enter a word to remove: ")
            trainer.remove_word(word)
        elif choice == "3":
            trainer.practice()
        elif choice == "4":
            trainer.review()
        elif choice == "5":
            trainer.show_score()
        elif choice == "6":
            break
        else:
            print("Invalid choice. Please choose a valid option.")


if __name__ == "__main__":
    main()