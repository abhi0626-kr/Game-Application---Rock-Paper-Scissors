import random
import time

class RockPaperScissors:
    def __init__(self):
        self.choices = ["rock", "paper", "scissors"]
        self.user_score = 0
        self.computer_score = 0
        self.rounds_played = 0
        
    def get_computer_choice(self):
        """Randomly select computer's choice"""
        return random.choice(self.choices)
    
    def determine_winner(self, user_choice, computer_choice):
        """Determine the winner of a round"""
        if user_choice == computer_choice:
            return "tie"
        elif (user_choice == "rock" and computer_choice == "scissors") or \
             (user_choice == "paper" and computer_choice == "rock") or \
             (user_choice == "scissors" and computer_choice == "paper"):
            return "user"
        else:
            return "computer"
    
    def display_choices(self, user_choice, computer_choice):
        """Display both choices in a formatted way"""
        print(f"\nYou chose: {user_choice.upper()}")
        print(f"Computer chose: {computer_choice.upper()}")
    
    def display_result(self, winner, user_choice, computer_choice):
        """Display the result of the round"""
        if winner == "tie":
            print("It's a tie!")
        elif winner == "user":
            print(f"🎉 You win! {user_choice.capitalize()} beats {computer_choice}.")
            self.user_score += 1
        else:
            print(f"💻 Computer wins! {computer_choice.capitalize()} beats {user_choice}.")
            self.computer_score += 1
        
        self.rounds_played += 1
    
    def display_score(self):
        """Display current score"""
        print(f"\n📊 Score: You {self.user_score} - {self.computer_score} Computer")
        print(f"Rounds played: {self.rounds_played}")
    
    def get_user_choice(self):
        """Get and validate user's choice"""
        while True:
            print("\nChoose one:")
            print("1. Rock")
            print("2. Paper")
            print("3. Scissors")
            print("4. Quit game")
            
            choice = input("Enter your choice (1-4): ").strip()
            
            if choice == "1":
                return "rock"
            elif choice == "2":
                return "paper"
            elif choice == "3":
                return "scissors"
            elif choice == "4":
                return "quit"
            else:
                print("❌ Invalid choice. Please enter 1, 2, 3, or 4.")
    
    def play_round(self):
        """Play a single round of the game"""
        user_choice = self.get_user_choice()
        
        if user_choice == "quit":
            return False
        
        computer_choice = self.get_computer_choice()
        
        # Add some suspense
        print("\nRock...")
        time.sleep(0.5)
        print("Paper...")
        time.sleep(0.5)
        print("Scissors...")
        time.sleep(0.5)
        print("Shoot!")
        
        self.display_choices(user_choice, computer_choice)
        
        winner = self.determine_winner(user_choice, computer_choice)
        self.display_result(winner, user_choice, computer_choice)
        self.display_score()
        
        return True
    
    def play_game(self):
        """Main game loop"""
        print("=" * 50)
        print("🎮 Welcome to Rock, Paper, Scissors! 🎮")
        print("=" * 50)
        print("Game Rules:")
        print("- Rock beats Scissors")
        print("- Paper beats Rock")
        print("- Scissors beats Paper")
        print("- Same choices result in a tie")
        print("=" * 50)
        
        while True:
            if not self.play_round():
                break
            
            play_again = input("\nWould you like to play another round? (y -yes/n -no): ").strip().lower()
            if play_again != 'y':
                break
        
        self.display_final_results()
    
    def display_final_results(self):
        """Display final results when the game ends"""
        print("\n" + "=" * 50)
        print("🏁 FINAL RESULTS 🏁")
        print("=" * 50)
        print(f"Total rounds played: {self.rounds_played}")
        print(f"Your score: {self.user_score}")
        print(f"Computer's score: {self.computer_score}")
        
        if self.user_score > self.computer_score:
            print("🎉 Congratulations! You won the game! 🎉")
        elif self.computer_score > self.user_score:
            print("💻 Computer won the game. Better luck next time!")
        else:
            print("🤝 It's a tie overall!")
        
        print("Thanks for playing!")
        print("=" * 50)

def main():
    """Main function to run the game"""
    game = RockPaperScissors()
    game.play_game()

if __name__ == "__main__":
    main()