from functions import get_choice, ask_chapter_again


def chapter1(nickname):
    # Replay replaces the chapter score instead of adding extra points.
    while True:
        print("\n=== Chapter 1: Chicago - A New Beginning ===")
        print('You enter a judo club. Coach Mike welcomes you.')
        print('Coach: What is your first goal?')
        options = ['Practice basic throws', 'Challenge the strongest athlete immediately', 'Watch practice without joining']
        results = ['You improve your technique.', 'You learn that experience matters.', 'You miss a chance to practice.']
        points = [3, 2, 1]
        choice = get_choice(options)
        print(nickname + ": " + results[choice])
        score = points[choice]
        print("Points earned:", score)
        if not ask_chapter_again():
            return score
