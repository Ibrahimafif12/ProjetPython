
def get_valid_name(prompt):
    while True:
        user_input = input(prompt).strip()
        # On enlève les espaces pour vérifier si le reste contient uniquement des lettres
        cleaned = user_input.replace(" ", "")
        
        if cleaned.isalpha():
            return list(cleaned.lower())
        
        print(" Veuillez entrer uniquement des lettres de l'alphabet (pas de chiffres ni de symboles).\n")

# Utilisation dans votre jeu :
name1 = get_valid_name("Enter a first name : ")
name2 = get_valid_name("Enter a second name : ")
print("Hallo!")

# Élimination des lettres communes (paire par paire)
for letter in name1[:]:
    if letter in name2:
        name1.remove(letter)
        name2.remove(letter)

n = len(name1) + len(name2)
print(f"\nLetters left count : {n}")

flames = ["F", "L", "A", "M", "E", "S"]

if n > 0:
    index = 0
    while len(flames) > 1:
        index = (index + n - 1) % len(flames)
        flames.pop(index)
    last_letter = flames[0]
else:
    last_letter = "F"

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
