# Olika räknesätt
print(5 + 3)   # Addition: 8
print(5 - 3)   # Subtraktion: 2
print(5 * 3)   # Multiplikation: 15
print(5 / 3)   # Division: 1.666...

# Specialoperatorer
print(5 % 3)   # Modulus: resten vid division (5 / 3 → rest = 2)
print(5 // 3)  # Floor division: heltalsdivision (5 / 3 → 1)
print(5 ** 3)  # Upphöjt till: 5^3 = 125


# Fråga efter namn och ålder
förnamn = input("Skriv ditt förnamn: ")
efternamn = input("Skriv ditt efternamn: ")
ålder = input("Hur gammal är du? ")

print(f"Hej {förnamn} {efternamn}, du är {ålder} år gammal!")





# Miniräknare som multiplicerar två tal
tal1 = float(input("Mata in det första talet: "))
tal2 = float(input("Mata in det andra talet: "))

resultat = tal1 * tal2
print(f"Resultatet av {tal1} * {tal2} = {resultat}")





# BMI = vikt (kg) / (längd i meter)^2
vikt = float(input("Ange din vikt i kg: "))
längd = float(input("Ange din längd i meter: "))

bmi = vikt / (längd ** 2)
print(f"Ditt BMI är {bmi:.2f}")






# Anta att en människa lever ca 90 år
ålder = int(input("Hur gammal är du? "))
år_kvar = 90 - ålder
veckor_kvar = år_kvar * 52

print(f"Du har ungefär {veckor_kvar} veckor kvar om du lever tills du blir 90.")





# 1 kg ≈ 2.20462 lbs
kg = float(input("Ange vikt i kilogram: "))
lbs = kg * 2.20462

print(f"{kg} kg är lika med {lbs:.2f} lbs")
