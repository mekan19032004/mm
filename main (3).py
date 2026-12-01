from functions import get_nickname
from chapter1 import chapter1
from chapter2 import chapter2
from chapter3 import chapter3
from chapter4 import chapter4
from chapter5 import chapter5


def main():
    print("=== JUDO ADVENTURE: THE AMERICAN DREAM ===")
    nickname = get_nickname()
    print("Welcome, " + nickname + "! Your adventure starts in Chicago.")
    score = 0
    score += chapter1(nickname)
    score += chapter2(nickname)
    score += chapter3(nickname)
    score += chapter4(nickname)
    score += chapter5(nickname)
    print("\nFinal score:", score, "/ 15")
    if score >= 13:
        print("Congratulations! You won the gold medal!")
    elif score >= 10:
        print("Congratulations! You won the silver medal!")
    elif score >= 8:
        print("You won the bronze medal!")
    else:
        print("You did not win a medal. Keep training!")
    print("Thank you for playing, " + nickname + "!")


if __name__ == "__main__":
    main()
