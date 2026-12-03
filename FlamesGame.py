print("Hallo! Welcome to the FLAMES Game!")
while True:
        name1 = (input("Enter a first name of your choice : ").lower().replace(" ", ""))
        if not name1.isalpha() :
            print("Enter a valid name (only letters).")
            continue
        break
while True:
        name2 = (input("Enter a second name of your choice : ").lower().replace(" ", ""))
        if not name2.isalpha():
            print("Enter a valid name (only letters).")
            continue
        break
letters1 = list(name1)
letters2 = list(name2)

# Élimination des lettres communes (paire par paire)
for letter in letters1[:]:
    if letter in letters2:
        letters1.remove(letter)
        letters2.remove(letter)

n = len(letters1) + len(letters2)
print(f"The remaining letters are : {n}")

flames = ["F", "L", "A", "M", "E", "S"]
if n ==0:
    print("no letters remaining, no relation can be determined.")
    exit()
else:
    index = 0
    while len(flames) > 1:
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
print(f"The relation between {name1} and {name2} is: {relation}")
