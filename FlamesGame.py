print("Hallo!")
name1 = list(input("Enter a first name :").lower().replace(" ", ""))
name2 = list(input("Enter a second name :").lower().replace(" ", ""))

name1.extend(name2)

uniqueLetters = []
for letter in name1:
    if name1.count(letter) == 1:
        uniqueLetters.append(letter)
print(f"Lettersleft : {uniqueLetters}")

flames = ["F", "L", "A", "M", "E", "S"]
n = len(uniqueLetters)  

index = 0
while len(flames) > 1 and n > 0:
    index = (index + n - 1) % len(flames)
    flames.pop(index)

last_letter = flames[0]

match last_letter:
    case "F":
        relation = "Friendship (Amitié)"
    case "L":
        relation = "Love (Amour)"
    case "A":
        relation = "Affection (Affection)"
    case "M":
        relation = "Marriage (Mariage)"
    case "E":
        relation = "Enemies (Ennemis)"
    case "S":
        relation = "Siblings / Soulmates (Frères et sœurs / Âmes sœurs)"

print("Last letter :", last_letter)
print("Predicted relationship:", relation)

