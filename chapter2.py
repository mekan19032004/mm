from functions import get_choice, ask_chapter_again


def chapter2(nickname):
    # Replay replaces the chapter score instead of adding extra points.
    while True:
        print("\n=== Chapter 2: Denver - Mountain Training ===")
        print('You arrive at a training camp in Colorado.')
        print('Coach: How will you prepare for the tournament?')
        options = ['Train hard without resting', 'Follow a balanced training and recovery plan', 'Skip practice to explore the city']
        results = ['You become tired.', 'You build strength and recover well.', 'You enjoy the city but miss training.']
        points = [1, 3, 2]
        choice = get_choice(options)
        print(nickname + ": " + results[choice])
        score = points[choice]
        print("Points earned:", score)
        if not ask_chapter_again():
            return score
