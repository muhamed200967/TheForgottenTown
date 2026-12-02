import time
import os
import mariadb
import pygame
from dotenv import load_dotenv
import time

start_time = time.perf_counter()
elapsed_second = round(time.perf_counter() - start_time)

conn = get_db_connection()  # type: ignore
cursor = conn.cursor()
cursor.execute(
    "INSERT INTO scores (player_name, complation_seconds) VALUE (%s %s)",
    ("Husnain", elapsed_second),
)
conn.commit()
cursor.close()
conn.close()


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
    slow_print("you found a unknown option...")
    time.sleep(0.07)
    slow_print("are you sure you want to enter?...")
    print("...""yes")
    time.sleep(0.07)
    slow_print("are you really sure...")
    time.sleep(0.07)
    print("yes")
    clear_screen()
    pygame.mixer.music.load("rickroll.mp3")
    pygame.mixer.music.play(start=43., loops=-1)
    slow_print("Never gonna give you up")
    time.sleep(0.07)
    slow_print("never gonna let you down")
    time.sleep(0.07)
    slow_print("Never gonna make you cry")
    time.sleep(0.07)
    slow_print("Never gonna say goodbye")
    time.sleep(0.07)
    slow_print("Never gonna tell a lie and hurt you")
    time.sleep(0.07)
    slow_print("We've known each other for so long")
    time.sleep(0.07)
    slow_print("Your heart's been aching, but you're too shy to say it")
    time.sleep(0.07)
    slow_print("Inside, we both know what's been going on")
    time.sleep(0.07)
    slow_print("We know the game and we're gonna play it")
    pygame.mixer.music.stop()



intro()
main_menu()
town_square()
