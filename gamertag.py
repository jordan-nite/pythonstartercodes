import random
import time

gamer_tag = input("Enter your gamer tag: ")
weapon = input("Choose your weapon: ")

print(f"Welcome to the game {gamer_tag}, armed with your {weapon}!")

power_level = random.randint(1, 100)
print("Your power level is:", power_level)

if power_level > 75:
    print("You're a mighty warrior!")
    print("You have unlocked a special ability!")
    special_ability = random.choice(["Invisibility", "Super Strength", "Speed Boost"])
    print(f"Your special ability is: {special_ability}")
    advanced_training = random.choice(["Sword Mastery", "Archery", "Stealth"])
    print(f"You can train in: {advanced_training}")

elif power_level > 50:
    print("You’re strong but not quite legendary.")
    print("You have access to advanced training.")
    advanced_training = random.choice(["Sword Mastery", "Archery", "Stealth"])
    print(f"You can train in: {advanced_training}")

else:
    print("You might want to train more!")
    print("Keep practicing to improve your skills.")
    print("No advanced training available yet.")

print("Loading your game profile...")
time.sleep(2)
print("Profile loaded! Get ready to play!")
enemy_encounter = random.choice(["Goblin", "Dragon", "Bandit", "Zombie"])
print(f"An enemy approaches: {enemy_encounter}!")
input("Press Enter to continue...")
choice=input("What do you choose to do? (Attack/Defend/Run): ")
if choice=="Attack":
    print(f"You bravely attack the {enemy_encounter} with your {weapon}!")
elif choice=="Defend":
    print(f"You defend yourself against the {enemy_encounter}!")
elif choice=="Run":
    print(f"You run away from the {enemy_encounter} to safety!")
else:
    print("Invalid choice! The enemy takes advantage of your hesitation!")
if choice=="Attack" and {enemy_encounter}=="Goblin":
    "You defeated the Goblin! Congratulations!"
elif choice=="Attack" and {enemy_encounter}=="Dragon":
    "The Dragon overpowers you! Better luck next time!"
elif choice=="Attack" and {enemy_encounter}=="Bandit":
    "You outsmarted the Bandit and won the fight!"
elif choice=="Attack" and {enemy_encounter}=="Zombie":
    "You managed to fend off the Zombie!"
if choice=="Defend":
    print("You successfully defended against the attack!")
    if power_level < 30:
        print("The enemy breaks through your defense! You need to be stronger!")
    else:
        print("Your defense holds strong! Well done!")
if choice=="Run" and enemy_encounter=="power_level<50":
    print('You got walked down luh dudee!')
elif choice=="Run" and enemy_encounter=="power_level>50":
    "You escaped safely!"
input("Would you like to continue playing? (yes/no): ")
if choice == "yes":
    print("Restarting the game...")
    time.sleep(2)
else: 
    print("Thanks for playing! Goodbye!")

