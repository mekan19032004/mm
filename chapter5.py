from functions import get_choice, ask_chapter_again


def chapter5(nickname):
    # Replay replaces the chapter score instead of adding extra points.
    while True:
        print("\n=== Chapter 5: New York - The Final ===")
        print('You reach the final of a fictional national championship.')
        print('Coach: What will you do in your final match?')
        options = ['Rush into an attack', 'Stay focused and wait for the right opportunity', 'Give up when the match becomes difficult']
        results = ['Your attack is countered.', 'You use your training to score.', 'You lose your chance to win.']
        points = [2, 3, 1]
        choice = get_choice(options)
        print(nickname + ": " + results[choice])
        score = points[choice]
        print("Points earned:", score)
        if not ask_chapter_again():
            return score
