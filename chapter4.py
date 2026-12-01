from functions import get_choice, ask_chapter_again


def chapter4(nickname):
    # Replay replaces the chapter score instead of adding extra points.
    while True:
        print("\n=== Chapter 4: Los Angeles - The Champion ===")
        print('An experienced champion invites you to practice.')
        print('Champion: What do you want to learn?')
        options = ['Improve your weak techniques', 'Only practice your favorite throw', 'Ask for a photo and leave']
        results = ['You become a more complete athlete.', 'You improve one technique.', 'You get a photo but miss the lesson.']
        points = [3, 2, 1]
        choice = get_choice(options)
        print(nickname + ": " + results[choice])
        score = points[choice]
        print("Points earned:", score)
        if not ask_chapter_again():
            return score
