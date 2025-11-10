earth_weight = float(input("Enter your weight on Earth: "))
print("1. Mercury, 2. Venus, 3. Mars, 4. Jupiter, 5. Saturn, 6. Uranus, 7. Neptune")
planet = int(input("Enter the planet number you'd be on (1-7): "))

if planet == 1:
    weight = earth_weight * 0.38
    print(f"Your weight on Mercury would be {weight:.2f}")
elif planet == 2:
    weight = earth_weight * 0.91
    print(f"Your weight on Venus would be {weight:.2f}")
elif planet == 3:
    weight = earth_weight * 0.38
    print(f"Your weight on Mars would be {weight:.2f}")
elif planet == 4:
    weight = earth_weight * 2.53
    print(f"Your weight on Jupiter would be {weight:.2f}")
elif planet == 5:
    weight = earth_weight * 1.07
    print(f"Your weight on Saturn would be {weight:.2f}")
elif planet == 6:
    weight = earth_weight * 0.89
    print(f"Your weight on Uranus would be {weight:.2f}")
elif planet == 7:
    weight = earth_weight * 1.14
    print(f"Your weight on Neptune would be {weight:.2f}")
else:
    print("Invalid planet number")
