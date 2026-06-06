import random

def main():
    """
    A program that generates a random 2-digit number and asks the user to square it.
    After the user enters their answer, it displays the correct answer.
    """
    
    # Generate a random 2-digit number (10 to 99)
    number = random.randint(10, 99)
    
    print("=" * 50)
    print("🔢 SQUARE IT CHALLENGE 🔢")
    print("=" * 50)
    print(f"\nThe random number is: {number}")
    print(f"\nCan you square this number? ({number}²)")
    
    # Get user input
    try:
        user_answer = input("\nEnter your answer: ")
        user_answer = int(user_answer)
    except ValueError:
        print("❌ Invalid input! Please enter a valid number.")
        return
    
    # Calculate the correct answer
    correct_answer = number * number
    
    # Check if user's answer is correct
    print("\n" + "=" * 50)
    print(f"The correct answer is: {number}² = {correct_answer}")
    print("=" * 50)
    
    if user_answer == correct_answer:
        print("✅ CORRECT! Great job! 🎉")
    else:
        print(f"❌ INCORRECT! You entered {user_answer}, but the correct answer is {correct_answer}")
        difference = abs(user_answer - correct_answer)
        print(f"   Difference: {difference}")
    
    print("\n")

if __name__ == "__main__":
    while True:
        main()
        play_again = input("Do you want to try another number? (yes/no): ").strip().lower()
        if play_again not in ['yes', 'y']:
            print("\n👋 Thanks for playing! Goodbye!")
            break
