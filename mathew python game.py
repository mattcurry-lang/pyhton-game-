import random 
def mathew_number_guessing_game():
    secret_no= random.randint(1, 100)
    attempts = 0 
    guess = None
    
    
    print("Welcome to my game;number guessing game By Mathew!!")
    print("I have picked a number between 1 and 100.Try to guess it ")
    print('-'*50)
    while attempts < 10:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < secret_no:
                print("Too low! Try a higher number.")
            elif guess > secret_no:
                print("Too High! Try a lower number.")
            else:
                print(f"Congratulation! You guessed the number {secret_no} in {attempts}attempts.")
                return
            
        except ValueError:
            print("Invalid input . Please a whole number.")
            
    print('-'*40)
    

    print("Game over !!")
    print(f"The number was{secret_no}")


if __name__ == "__main__":
    while True:
        mathew_number_guessing_game()
        answer=input("Do you want to play again? (Yes/No):").lower()
        if answer != "Yes":
            print("Thank you for playing!: ")  
            break
        
    

