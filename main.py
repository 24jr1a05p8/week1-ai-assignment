import json
import random
from datetime import datetime
import os

# --- Helper Functions ---

def load_data(filename="Tips.json"):
    """Loads the study tips and quotes from the JSON file."""
    try:
        with open(filename, 'r') as file:
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: Could not find {filename}. Make sure it is in the same directory.")
        return None

def save_to_output(text, filename="output.txt"):
    """Appends the generated result to a text file."""
    with open(filename, 'a') as file:
        file.write(text + "\n")
    print(f"(Result saved to {filename})")

# --- Main Program Logic ---

def main():
    # 1. Load the JSON data
    data = load_data()
    if not data:
        return

    # 2. Ask the user for their name
    print("=" * 40)
    user_name = input("Welcome! Please enter your name: ").strip()
    
    # 3. Display a personalized greeting
    print(f"\nHello, {user_name}! It's great to see you.")
    print("=" * 40)

    # 4. Display the menu in a loop
    while True:
        print("\n--- Main Menu ---")
        print("1. Generate Study Tips")
        print("2. Generate Motivation Quote")
        print("3. Display Current Date & Time")
        print("4. Exit")
        
        choice = input("Please select an option (1-4): ").strip()

        if choice == '1':
            tip = random.choice(data["study_tips"])
            result = f"[{user_name}'s Study Tip]: {tip}"
            print(f"\n💡 {result}")
            save_to_output(result)

        elif choice == '2':
            quote = random.choice(data["motivation_quotes"])
            result = f"[{user_name}'s Motivation]: {quote}"
            print(f"\n✨ {result}")
            save_to_output(result)

        elif choice == '3':
            now = datetime.now()
            formatted_time = now.strftime("%Y-%m-%d %H:%M:%S")
            result = f"[{user_name}'s Time Check]: The current date and time is {formatted_time}"
            print(f"\n🕒 {result}")
            save_to_output(result)

        elif choice == '4':
            print(f"\nGoodbye, {user_name}! Have a productive day!")
            break

        else:
            print("\n❌ Invalid choice. Please enter a number between 1 and 4.")

if __name__ == "__main__":
    # Clear the terminal for a cleaner start (optional)
    os.system('cls' if os.name == 'nt' else 'clear')
    main()