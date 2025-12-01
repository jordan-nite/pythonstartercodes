import random

location = ("Alabama", "Alaska", "Arizona", "Arkansas", "California", "Colorado", "Connecticut",)
random_location = random.choice(location)
print("Hey asia! Im going to select a place.")
print("Let me see...")
place = random_location
print("You should go to " + place)
print("Orrrr... you can choose your own destination! preferable to me")
asia = input("Would you like to come to me? ")
if asia.lower() in ['yes', 'y', 'yea', 'ofc', 'yeah']:
    print("Cant wait to see you bby!! kisses")
else:
    print("Youre fake.(")

