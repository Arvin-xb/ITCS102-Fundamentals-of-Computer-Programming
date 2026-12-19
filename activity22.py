#LIST & DICTIONARY

anime = ["Naruto", "One Piece", "Jojo's Bizarre Adventure: Stardust Crusaders"]

# Naruto
naruto_cast = ["Naruto", "Sasuke", "Sakura", "Kakashi"]

Naruto = ["Nine-Tails host", "Rasengan", "Dreams of becoming Hokage"]
Sasuke = ["Uchiha clan", "Sharingan", "Chidori", "Seeks revenge on Itachi"]
Sakura = ["Medical ninja", "Super strength", "Pink hair", "Loves Sasuke"]
Kakashi = ["Copy Ninja", "Team 7 sensei", "Sharingan", "Always late"]

# One Piece
onepiece_cast = ["Luffy", "Zoro", "Nami", "Sanji"]

Luffy = ["Straw Hat captain", "Rubber body", "Gomu Gomu no Mi", "Wants to be Pirate King"]
Zoro = ["Swordsman", "Three-sword style", "Green hair", "Always gets lost"]
Nami = ["Navigator", "Loves money and treasure", "Clima-Tact", "Map maker"]
Sanji = ["Cook", "Black Leg style", "Loves women", "Never hits a woman"]

# JJBA: Stardust Crusaders
jojo_cast = ["Jotaro", "Joseph", "Kakyoin", "Polnareff"]

Jotaro = ["Star Platinum", "Stoic", "Yare yare daze", "Joseph's grandson"]
Joseph = ["Hermit Purple", "Hamon user", "Clever fighter", "Jotaro's grandfather"]
Kakyoin = ["Hierophant Green", "Emerald Splash", "Loves cherries", "Former DIO follower"]
Polnareff = ["Silver Chariot", "Skilled swordsman", "Silver hair", "Wants revenge for his sister"]

#level 3
naruto_chars = {"Naruto": Naruto, "Sasuke": Sasuke, "Sakura": Sakura, "Kakashi": Kakashi}
onepiece_chars = {"Luffy": Luffy, "Zoro": Zoro, "Nami": Nami, "Sanji": Sanji}
jojo_chars = {"Jotaro": Jotaro, "Joseph": Joseph, "Kakyoin": Kakyoin, "Polnareff": Polnareff}

#genre
shonen_adventure = {"Naruto": naruto_chars, "One Piece": onepiece_chars}
supernatural_action = {"Jojo's Bizarre Adventure: Stardust Crusaders": jojo_chars}

#main directory
anime = {"Old anime": shonen_adventure, "New anime": supernatural_action}

print("=== 1. Going down one level at a time")
print(anime["Old anime"]["Naruto"]["Sasuke"][1])

print()
print("=== 2. Loop level 1: categories ===")
for catergory in anime:
    print(catergory)

print()
print("=== 3. Loop levels 1-2: categories and titles ===")
for catergory, titles in anime.items():
    print(catergory)
    for title in titles:
        print(" -", title)

print()
print("=== 4. Loop All levels ===")
for catergory, titles in anime.items():
    print(catergory)
    for title, characters in titles.items():
        print(" " + title)
        for name, info in characters.items():
            print("    ", + name)
            print("       Description:", info[0])
            print("       Power:", info[1])

print()
print("=== 5. Count every character ===")
count = 0
for titles in anime.values():
    for characters in titles.values():
        for name in characters:
            count = count + 1
print("Total characters:", count)

print()
print("=== 6. Search for a character ===")
search = "Minato"
found = False
for catergory, titles in anime.items():
    for titles, characters in titles.items():
        if search in characters:
            print(search, "is from", title, "(" + catergory + ")")
            print("Power":, characters[search][1])
            found = True
if found == False:
    print(search, "not found.")
