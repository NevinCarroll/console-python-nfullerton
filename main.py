import random
import time
from Enemy import Enemy
from Player import Player

# Player and enemy as global variables
player = Player(10, 3, 5)
current_enemy = Enemy(0, 0)

# Player stats, shown at then end of the game to
enemies_killed = 0
damage_dealt = 0
healing_received = 0

# Keep looping until game and program end
game_running = True
program_running = True

def game_start():
    """
    Plays the introduction of the game, gives a description of the game and the controls. Allows the user to continue playing
    or quit the game.
    :return:
    """
    print("Welcome to Mob Slayer! Your goal is to survive as long as you can against an endless wave of enemies.")
    print("The enemies will come one at a time, each turn you can choose to damage the enemy (1), or heal (2).")
    print("The amount you damage or heal will depend on what your current stats are, shown at the bottom of the screen.")
    print("Type yes (y) or no (n), if you wish to proceed.")

    in_introduction = True
    user_input = ""

    # Check valid input
    while in_introduction:
        user_input = input().lower()
        if user_input != "y" and user_input != "n":
            print("Invalid input. Please enter yes (y) or no (n).")
        else:
            in_introduction = False

    # Return if player wishes to play or not
    if user_input == "y":
        return 1
    elif user_input == "n":
        return 0
    return None

def display_message(message, duration):
    """
    Displays message to user about game state
    :param message: message to display
    :param duration: time in seconds to display message
    """
    print(message)
    time.sleep(duration) # Allow user to read message before moving to next turn

def generate_enemy():
    """
    Generate an enemy with random stats
    """
    # Randomize stats of enemy
    enemy_health = random.randint(1, 10)
    enemy_damage = random.randint(1, 4)
    return Enemy(enemy_health, enemy_damage)

def process_input(user_input):
    """
    Process input of user to determine which action to take.
    :return:
    """
    global player
    global current_enemy
    global game_running
    global damage_dealt, healing_received, enemies_killed

    # Process input of player
    if user_input == "1":
        # Deal damage to enemy
        current_enemy.take_damage(player.get_damage())
        damage_dealt += player.get_damage() # Increment damage dealt stat
        if current_enemy.get_health() <= 0:
            # Kill enemy and track kill
            enemies_killed += 1
            display_message(f"You dealt {player.get_damage()} damage to enemy, killing it!", 3)
        else:
            # Display damage done to enemy
            display_message(f"You dealt {player.get_damage()} damage to enemy!", 3)
    elif user_input == "2":
        # Used to display what health, either healing power, or the health remaining that will otherwise over heal if not
        # capped
        missing_health = player.get_maximum_health() - player.get_health()
        heal_amount = min(player.get_healing_power(), missing_health)

        healing_received += heal_amount
        display_message(f"You healed {heal_amount} health.", 3)

        # Heal player after display amount healed
        player.heal()


def game_restart():
    """
    Restart the game, resetting health of player and their stats
    :return:
    """
    global player
    global enemies_killed
    global damage_dealt
    global healing_received

    # Reset player and their stats
    player = Player(10, 3, 5)
    enemies_killed = 0
    damage_dealt = 0
    healing_received = 0

def game_over():
    """
    Display the game over message, and stats like enemies killed, damage delt, and healing received
    :return:
    """
    global program_running
    print("Game Over!")
    print("Stats:")
    print(f"You killed {enemies_killed} enemies.")
    print(f"You dealt {damage_dealt} damage.")
    print(f"You received {healing_received} healing.")

    # See if player wishes to start a new game
    print("Do you want to play again? (y/n)")
    processing_input = True
    while processing_input:
        user_input = input().lower()

        if user_input != "y" and user_input != "n":
            print("Invalid input. Please enter y, or n.")
        elif user_input == "y":
            game_restart() # Rest player before going back into game
            processing_input = False
        else:
            program_running = False
            processing_input = False



def game_loop():
    """
    Main game loop, checks for user input, then process user input,
    :return:
    """
    global current_enemy
    global game_running
    current_enemy = generate_enemy()

    game_running = True
    # Main game loop
    while game_running:
        # Display player and enemy stats
        print(f"Enemy - Health: {current_enemy.get_health()} Damage: {current_enemy.get_damage()}")
        print(f"Player - Health: {player.get_health()} Damage: {player.get_damage()} Healing Power: {player.get_healing_power()}")

        # Check for valid input
        processing_choice = True
        user_input = ""
        while processing_choice:
            print("Pick an option:")
            print("Attack (1)")
            print("Heal (2)")
            print("Quit Game (quit)")

            user_input = input().lower()

            if user_input in ["1", "2", "quit"]:
                processing_choice = False
            else:
                display_message("Invalid input. Please enter 1, 2, or quit.", 2)

        # Process input of player
        process_input(user_input)

        # Quit and go to game over screen
        if user_input == "quit":
            game_running = False
            break

        # Generate new enemy if current one is dead, else have enemy attack back
        if current_enemy.get_health() <= 0:
            display_message("Generating new enemy...", 3)
            current_enemy = generate_enemy()
        else:
            # Player takes damage and check if they are dead
            player.take_damage(current_enemy.get_damage())
            if player.get_health() <= 0:
                display_message(f"Enemy dealt {current_enemy.get_damage()} damage to you!", 3)
                display_message("You are dead! Game over!", 3)
                game_running = False
            else:
                display_message(f"Enemy dealt {current_enemy.get_damage()} damage to you!", 3)

    # Head to game over screen
    game_over()

if __name__ == '__main__':
    # Check if user wishes to play game
    user_choice = game_start()

    if user_choice == 1:
        print("Starting the game...")
        # Have game keep repeating until user quits
        while program_running:
            game_loop()

    print("Goodbye!")

