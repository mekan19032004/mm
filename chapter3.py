from functions import get_choice, ask_chapter_again


def chapter3(nickname):
    # Replay replaces the chapter score instead of adding extra points.
    while True:
        print("\n=== Chapter 3: Dallas - Regional Tournament ===")
        print('Your opponent is strong and aggressive.')
        print('Coach: What is your strategy?')
        options = ['Attack without a plan', 'Wait without attempting a throw', 'Stay calm and use your practiced technique']
        results = ['Your opponent counters you.', 'You miss opportunities to score.', 'You score with a clean throw.']
        points = [1, 2, 3]
        choice = get_choice(options)
        print(nickname + ": " + results[choice])
        score = points[choice]
        print("Points earned:", score)
        if not ask_chapter_again():
            return score
