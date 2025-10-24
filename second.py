#PROJECT =AOM GAMES
#CREATING GAMES FROM CONCEPTS OF HELLO WORLD TO FUNCTIONS.SMILE

#Creating the intro to AOM GAMES
print("WELCOME TO AOM GAMES!!")
print("CREATING FUN FROM BORING CONCEPTS.SMILEEEE😊!!\n")

#Asking the user to sign up
print("-------Sign up------")
name=input("Enter your username:")
attempt=2
for i in range(3):

    password = input(f"Create a password(at leasts must be 8 characters,you have {attempt-i} attempts): ")

    if len(password) < 8:
        print("Password must be at least 8 characters long!")
        continue

    confirm = input("Confirm password: ")

    if password == confirm:
        print("Signed in!\n")
        break


    else:
        print("Passwords do not match!")
        continue
else:
    print("\nToo many attempts. Try again later!")


enter = input("Enter ------YES----- to teleport to this new world!!!😎:").lower()
while enter == "yes":

    print("\n\nWelcome to the brand new world where everything is made a fantasy")
    print("Explore these games:🕹️")
    print('\n1.Rock,Paper or Scissors')
    print('2.AOM SCI-MATH QUIZ')
    print("3.Hangman.Unwrap the words")
    print('4.Tumtum anaa Koko')
    print('5.Riddle')
    print("6.EXIT")

    game = int(input("Enter your option: "))
    if game == 1:
        attempt = 5
        point = 3
        score = 0
        print("\n\n-----------ROCK,PAPER OR SCISSORS------------")
        print('A win is 3 points')
        print('You get to play 5 rounds with AOI_bot')
        print("Beginnn😁")

        for i in range(1, attempt + 1):
            import random

            choices = ["rock", "paper", "scissors"]
            player = input("Rock, paper or scissors.You choose: ").lower()
            aom_bot = random.choice(choices)

            print("Aom_bot chose:", aom_bot)

            if player == aom_bot:
                print("It's a tie!\n")
                print(f"You have {score} points")
                print("Let's play again!")
                print(f"You have {attempt - i} round(s) more.")
                continue
            elif (player == "rock" and aom_bot == "scissors") or \
                    (player == "paper" and aom_bot == "rock") or \
                    (player == "scissors" and aom_bot == "paper"):
                score += point
                print(f"You win.\nYou have earned {score} points👌!!")
                print(f"You have {attempt - i} round(s) more.")
                continue
            else:

                print("You lose!!")
                print(f"You have {score} points.let's play again.👌!!")
                print(f"You have {attempt - i} round(s) more.")
            continue
        print("\n\nThank you for playing!")
        print(f"{name} you earned {score} points.\n")
        proceed = input("Explore other Games")
        print("--------------MENU-------------")
    elif game == 2:
        attempt = 5
        point = 3
        score = 0
        print("------Welcome to the Sci-Math Quiz!------")
        print("---------------------------------------------")
        print("In this quiz,a question is asked with possible answers.Enter the option you choose(e.g B or C)")


        # Question 1

        print("\n1. What gas do plants take in for photosynthesis?")
        print("A) Oxygen  B) Nitrogen  C) Carbon dioxide  D) Helium")
        answer = input("Your answer: ").upper()
        if answer == "C":
            score += 3
        else:
            print("Wrong answer!The answer is C\n")

        # Question 2
        print("\n2. What is 9 x 7?")
        print("A) 56  B) 63  C) 72  D) 97")
        answer = input("Your answer: ").upper()
        if answer == "B":
            score += 3
        else:
            print("Wrong answer!The answer is B\n")
        # Question 3
        print("\n3. What is the center of an atom called?")
        print("A) Electron  B) Proton  C) Nucleus  D) Neutron")
        answer = input("Your answer: ").upper()
        if answer == "C":
            score += 3
        else:
            print("Wrong answer!The answer is C\n")
        # Question 4
        print("\n4. What is 12 squared?")
        print("A) 24  B) 120  C) 142  D) 144")
        answer = input("Your answer: ").upper()
        if answer == "D":
            score += 3
        else:
            print("Wrong answer!The answer is D\n")

        # Question 5
        print("\n5. Which planet is known as the Red Planet?")
        print("A) Venus  B) Jupiter  C) Mars  D) Mercury")
        answer = input("Your answer: ").upper()
        if answer == "C":
            score += 3
        else:
            print("Wrong answer!The answer is C\n")

        # Final Results
        print("\n------------------------------------")
        print("Quiz Complete!")
        print("You scored", score, "out of 15")

        if score == 15:
            print("Excellent! Perfect score! 🎉")
        elif score >= 9:
            print("Good job! 🙂")
        else:
            print("Keep practicing! 👀")
        proceed = input("Explore other Games")
        print("--------------MENU-------------")
    elif game == 3:
        # ------------------------------
        # Hangman(unwrap the words)
        # ------------------------------

        word = "science"  # the secret word
        guessed = ""  # letters the player guesses
        tries = 7  # wrong guess limit

        print("Welcome to Hangman(Unwrap the words)!")
        print("Guess the secret word!")
        print("Hint:The word is the fundamental study and experimentation of things under observation")
        print("You have", tries, "wrong attempts.\n")

        while tries > 0:
            failed = 0

            for char in word:
                if char in guessed:
                    print(char, end=" ")
                else:
                    print("_", end=" ")
                    failed += 1

            print()

            if failed == 0:
                print("\n🎉 You won! The word was:", word)
                break

            guess = input("Guess a letter: ").lower()

            if guess in guessed:
                print("You already tried that letter!")
                continue

            guessed += guess

            if guess not in word:
                tries -= 1
                print("Wrong letter!")
                print("Tries left:", tries)

                if tries == 0:
                    print("\n💀 Game Over! The word was:", word)
        proceed = input("Explore other Games")
        print("--------------MENU-------------")
    elif game == 4:
        import random

        print("🎴 Welcome to the Red or Black Card Game! 🎴")
        print("You will play 15 rounds. Guess correctly to earn points!\n")

        score = 0
        rounds = 15

        for i in range(1, rounds + 1):
            print("Round", i)

            guess = input("Is it Red or Black?: ").upper()

            # Randomly generate card color
            card = random.choice(["RED", "BLACK"])

            print("Card drawn:",card)

            if guess == card:
                print("✅ Correct! +1 point\n")
                score += 1
            else:
                print("❌ Wrong! No point.\n")

        print("===================================")
        print("Game Over!")
        print("Your total score is:", score, "out of", rounds)

        if score >= 12:
            print("🔥 Excellent guessing!")
        elif score >= 8:
            print("🙂 Good job!")
        else:
            print("😅 Try again next time!")
        proceed = input("Explore other Games")
        print("--------------MENU-------------")

    elif game == 5:
        score = 0

        print("Welcome to the Riddle Game!\n")

        # ---------- RIDDLE 1 ----------
        clues = [
            "Clue 1: I have hands but cannot clap.",
            "Clue 2: I hang on walls.",
            "Clue 3: I like numbers.",
            "Clue 4: People look at me often.",
            "Clue 5: I tell the time."
        ]

        answer = "clock"
        for i in range(5):
            print(clues[i])
            guess = input("Your guess: ").lower()

            if guess == answer:
                if i == 0:
                    score += 5
                elif i == 1:
                    score += 4
                else:
                    score += 3
                print("Correct!\n")
                print("Next riddle!")
                break

            else:
                print("Wrong guess!")
                continue
        print("\nThe answer is:", answer,)
        print("------------------------------------\n")

        # ---------- RIDDLE 2 ----------
        clues = [
            "Clue 1: I have a face but no eyes.",
            "Clue 2: I am seen in the sky.",
            "Clue 3: I can cause tides.",
            "Clue 4: I change shapes.",
            "Clue 5: I shine at night."
        ]

        answer = "moon"
        print("Riddle 2")
        for i in range(5):
            print(clues[i])
            guess = input("Your guess: ").lower()

            if guess == answer:
                if i == 0:
                    score += 5
                elif i == 1:
                    score += 4
                else:
                    score += 3
                print("Correct!\n")
                break
            else:
                print("Wrong guess!")
                continue
        print("\nYour answer is:", answer)
        print("------------------------------------\n")
        # ---------- RIDDLE 3 ----------
        clues = [
            "Clue 1: I have no legs but can run.",
            "Clue 2: I am found in rivers.",
            "Clue 3: You drink me.",
            "Clue 4: I can be clean or dirty.",
            "Clue 5: I fall from the sky."
        ]

        answer = "water"
        print("Riddle 3")
        for i in range(5):
            print(clues[i])
            guess = input("Your guess: ").lower()

            if guess == answer:
                if i == 0:
                    score += 5
                elif i == 1:
                    score += 4
                else:
                    score += 3
                print("Correct!\n")
                break
            else:
                print("Wrong guess!")
                continue
        print("\nThe answer is:",answer)
        print("------------------------------------\n")

        # ---------- RIDDLE 4 ----------
        clues = [
            "Clue 1: I am not alive but I grow.",
            "Clue 2: I like heat.",
            "Clue 3: I can destroy.",
            "Clue 4: I need air to survive.",
            "Clue 5: People fear me."
        ]

        answer = "fire"
        print("Riddle 4")
        for i in range(5):
            print(clues[i])
            guess = input("Your guess: ").lower()

            if guess == answer:
                if i == 0:
                    score += 5
                elif i == 1:
                    score += 4
                else:
                    score += 3
                print("Correct!\n")
                break
            else:
                print("Wrong guess!")
                continue
        print("\nThe answer is:", answer)

        clues = []

        # FINAL SCORE
        print("\n\nYour total score is:", score,"points")
        if score >= 12:
         print("EXcellent.You are a genuis")
        else:
            print("Good game!")
        proceed = input("Explore other Games")
        print("--------------MENU-------------")

    else:
        break

print("Thank you for playing AOM GAMES!")





