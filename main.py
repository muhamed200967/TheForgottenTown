import os
import time
import mariadb
import pygame
import time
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


start_time = time.perf_counter()
elapsed_second = round(time.perf_counter() - start_time)

conn = get_db_connection()  
cursor = conn.cursor()
cursor.execute(
    "INSERT INTO scores (player_name, complation_seconds) VALUE (%s %s)",
    ("Husnain", elapsed_second),
)
conn.commit()
cursor.close()
conn.close()


def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")


def slow_print(text, delay=0.09):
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
    print("2.credits")
    print("3. Exit")
    print("4 ...")


    choice = input("\nChose an option: ")

    if choice == "1":
        slow_print("your story begins...")
        town_square() 
        
    
       

    

    elif choice == "2":
        slow_print(" Created by[Husnain & CHATGPT]")
        input("\npress ENTER to return")

    elif choice =="3":
        slow_print("Thank you for playing")
        return

    elif choice == "...":
        rickroll()

    else:
        slow_print("invalid choise.")
        time.sleep(1)
        main_menu()



def town_square():
   clear_screen()

   slow_print("you arrive at the town square.")
   clear_screen
   slow_print("The streets are completely empty.")
   clear_screen
   slow_print("A large clock stands in the middel.")
   clear_screen
   slow_print("I'ts hands are stuck at 11:47.")
   clear_screen()

   slow_print("STORY OPTIONS...")
   print("."" Examine the clock cloesly")
   print(".."" Explore a nearby spot")
   print("..."" Hide and observe")
   choice = input("\nChose an option: ")
   clear_screen

   if choice == ".":
       slow_print("YOU WILL NOW BE TELLEPORTED")
       Examine()
      

def Examine():
    print("you walk out and look around theres nothing butt you and the tower")
    clear_screen
    print("suddenly a glare on the tower's clock from behind you appers ")
    clear_screen
    print("you duck into a bush right by the tower")
    clear_screen
print("")


def rickroll():
    clear_screen()
    slow_print("you found a unknown option...", delay=0.07)
    slow_print("are you sure you want to enter?...", delay=0.07)
    input("type yes to enter: ")
    slow_print("are you really sure...", delay=0.07)
    input("type yes again: ")
    slow_print("kidding you dont have a choise", delay=0.07)
    time.sleep(0.8)

    clear_screen()
    pygame.mixer.init()
    pygame.mixer.music.load("rickroll.mp3")
    pygame.mixer.music.play(start=43.0, loops=-1)

    slow_print("Never gonna give you up", delay=0.07)
    slow_print("never gonna let you down", delay=0.07)
    slow_print("Never gonna make you cry", delay=0.07)
    slow_print("Never gonna say goodbye", delay=0.07)
    slow_print("Never gonna tell a lie and hurt you", delay=0.07)
    slow_print("We've known each other for so long", delay=0.07)
    slow_print("Your heart's been aching, but you're too shy to say it", delay=0.07)
    slow_print("Inside, we both know what's been going on", delay=0.07)
    slow_print("We know the game and we're gonna play it", delay=0.07)
    pygame.mixer.music.stop()

intro()
main_menu()
town_square()