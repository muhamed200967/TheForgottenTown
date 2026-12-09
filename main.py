import os
import time
import mariadb
import pygame
from dotenv import load_dotenv

load_dotenv()


def get_db_connection():
    return mariadb.connect(
        host=os.environ.get("DB_HOST", "localhost"),
        port=int(os.environ.get("DB_PORT", 3306)),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
    )


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def slow_print(text, delay=0.10):
    for character in text:
        print(character, end="", flush=True)
        time.sleep(delay)
    print()


def intro():
    clear_screen()
    slow_print("THE FORGOTTEN TOWN")
    time.sleep(1)

    clear_screen()
    slow_print("They say every town has a story")
    time.sleep(1.5)
    slow_print("Some are remembered.")
    time.sleep(1.5)
    slow_print("Others are forgotten.")
    time.sleep(1.5)
    input("\nPress ENTER to continue...")


def main_menu():
    clear_screen()
    slow_print("THE FORGOTTEN TOWN")
    print("\n1. Start Game")
    print("2. Credits")
    print("3. Exit")
    print("4. ...")

    choice = input("\nChoose an option: ").strip()
    

    if choice == "1":
        slow_print("Your story begins...")
        start_time = time.perf_counter()
        town_square()
        elapsed_second = round(time.perf_counter() - start_time)
        save_score("Husnain", elapsed_second)
    elif choice == "2":
        slow_print("Created by Husnain")
        input("\nPress ENTER to return...")
        main_menu()
    elif choice == "3":
        slow_print("Thank you for playing")
        return
    elif choice in ("4", "..."):
        rickroll()
    else:
        slow_print("Invalid choice.")
        time.sleep(1)
        main_menu()


def save_score(player_name, completion_seconds):
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO scores (player_name, score) VALUES (%s, %s)",
            (player_name, completion_seconds),
        )
        conn.commit()
    finally:
        cursor.close()
        conn.close()


def town_square():
    clear_screen()
    slow_print("You arrive at the town square.")
    clear_screen()
    slow_print("The streets are completely empty.")
    clear_screen()
    slow_print("A large clock stands in the middle.")
    clear_screen()
    slow_print("Its hands are stuck at 11:47.")
    clear_screen()

    slow_print("STORY OPTIONS...")
    print(".   Examine the clock closely")
    print("..  Explore a nearby spot")
    print("... Hide and observe")
    choice = input("\nChoose an option: ").strip()
    clear_screen()

    if choice == ".":
        slow_print("YOU WILL NOW BE TELEPORTED")
        clear_screen()
        Examine()


def Examine():
    delay =1
    slow_print("You walk out and look around—there's nothing but you and the tower.")
    clear_screen()
    slow_print("Suddenly a glare on the tower's clock appers.")
    clear_screen()
    slow_print("suddenly the branches behind you start breaking")
    clear_screen()
    slow_print("You duck into a bush right by the tower.")
    clear_screen()
    slow_print(".", delay=1)
    slow_print("." ,delay=1)
    slow_print("." ,delay=1)

    

    print("CHOICES")

    slow_print("yes")
    print("or")
    slow_print("no")

    print("are you scared?")
    choice = input("\n")
    if choice == "yes":
     slow_print("you watch as a slender tall figgure walks out from behind the trees "
                   "his head poking out the trees, he stands about 5 meters away from you, "
                   "listening,")
    clear_screen()
    slow_print("An hour passes by, the thing lft half an hoeur ago")
    clear_screen()
    slow_print("it's 11:47....")
    clear_screen()

    if choice == "no":
        clear_screen()
        slow_print("so you're not scared,")
        clear_screen()
        slow_print("the slender figgure hears a branch creek right over you, as he is inspecting you lett out an fart...") 
        clear_screen()
        slow_print("you died...", delay=0.12)
        clear_screen()
        Examine()


        


def rickroll():
    clear_screen()
    slow_print("You found an unknown option...", delay=0.07)
    slow_print("Are you sure you want to enter?...", delay=0.07)
    input("Type yes to enter: ")
    slow_print("Are you really sure...", delay=0.07)

    slow_print("Type yes again: ", delay=0.10)
    slow_print("Kidding, you don't have a choice.", delay=0.07)
    time.sleep(0.8)

    clear_screen()
    pygame.mixer.init()
    if os.path.exists("rickroll.mp3"):
        pygame.mixer.music.load("rickroll.mp3")
        pygame.mixer.music.play(start=43.0, loops=-1)
        
    lyrics = [
        "Never gonna give you up",
        "Never gonna let you down",
        "Never gonna make you cry",
        "Never gonna say goodbye",
        "Never gonna tell a lie and hurt you",
        "We've known each other for so long",
        "Your heart's been aching, but you're too shy to say it",
        "Inside, we both know what's been going on",
        "We know the game and we're gonna play it",
    ]
    for line in lyrics:
        slow_print(line, delay=0.07)

    pygame.mixer.music.stop()



main_menu()