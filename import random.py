import random
import os
#import randint
print("|============================================================.---------------.|")
print("|                                                            |/_ Commodore |  |")
print("|              WELCOME TO MY WORDLIST DICTIONARY                                ")
print("|              PLEASE PROCEED WITH CAUTION AND HAVE FUN                       |")
print("|-----------------------------------------------------------------------------|")
print("||Es| |F1 |F2 |F3 |F4 |F5 | |F6 |F7 |F8 |F9 |F10|                Power [____] |")
print("||__| |___|___|___|___|___| |___|___|___|___|___|                Drive [____] |")
print("| _____________________________________________     ________    ___________   |")
print("||   |! |\" |£ |$ |% |^ |& |* |( |) |_ |+ || |<-|   |Del|Help|  |( |) |/ |* | |")
print("||___|1_|2_|3_|4_|5_|6_|7_|8_|9_|0_|-_|=_|\_|__|   |___|____|  |__|__|__|__|  |")
print("||<-  |Q |W |E |R |T |Y |U |I |O |P |{ |} |   ||               |7 |8 |9 |- |  |")
print("||->__|__|__|__|__|__|__|__|__|__|__|[_|]_|_  ||               |__|__|__|__|  |")
print("||Ctr|oC|A |S |D |F |G |H |J |K |L |: |@ |  |<'|               |4 |5 |6 |+ |  |")
print("||___|_L|__|__|__|__|__|__|__|__|__|;_|'_|__|__|       __      |__|__|__|__|  |")
print("||^    |  |Z |X |C |V |B |N |M |< |> |? |^     |      |A |     |1 |2 |3 |E |  |")
print("||_____|__|__|__|__|__|__|__|__|__|__|__|______|    __||_|__   |__|__|__|n |  |")
print("|   |Alt|A  |                       |A  |Alt|      |<-|| |->|  |0    |. |t |  |")
print("|   |___|___|_______________________|___|___|      |__|V_|__|  |_____|__|e_|  |")
print("|                                                                             |")
print("'-----------------------------------------------------------------------------'")






#-----------------------------------------------
server = {
    "name": "Werewolf 5x",
    "biome": "Desert",
    "wipe_day": "Thursday",
    "max_players": 200
}

# 2. Skriv ut all data med print(server['nyckel'])
print("Server information:")
print(server["name"])
print(server["biome"])
print(server["wipe_day"])
print(server["max_players"])

print("--------------------------------")

# 3. Flera dictionaries i en lista (flera Rust-servrar)
servers = [
    {
        "name": "Werewolf 5x",
        "biome": "Desert",
        "wipe_day": "Thursday",
        "max_players": 200
    },
    {
        "name": "Werewolf 3x",
        "biome": "Grasslands",
        "wipe_day": "Monday",
        "max_players": 150
    }
]

# 4. Skriv ut samtliga servrar på ett snyggt sätt
print("Available Rust servers:")
for server in servers:
    print(f"{server['name']} | Biome: {server['biome']} | Wipe: {server['wipe_day']} | Players: {server['max_players']}")

print("--------------------------------")

# 5. Lägg till en server
new_server = {
    "name": input("Server name: "),
    "biome": input("Biome: "),
    "wipe_day": input("Wipe day: "),
    "max_players": int(input("Max players: "))
}

servers.append(new_server)
print("Server added!")

print("--------------------------------")

# 6. Ta bort en server (via index)
remove_index = int(input("Which server do you want to remove? (index): "))
if 0 <= remove_index < len(servers):
    servers.pop(remove_index)
    print("Server removed!")
else:
    print("Invalid index")

print("--------------------------------")

# 7. Ändra en server
change_index = int(input("Which server do you want to edit? (index): "))
if 0 <= change_index < len(servers):
    servers[change_index]["wipe_day"] = input("New wipe day: ")
    print("Server updated!")
else:
    print("Invalid index")

print("--------------------------------")

# 8. ÖVERKURS – dictionary i dictionary (Rust materials) #OBS KANSKE INTE FUNKAR"
materials = {
    "wood": {
        "stack_size": 1000,
        "use": "Building"
    },
    "stone": {
        "stack_size": 1000,
        "use": "Upgrading bases"
    },
    "metal_fragments": {
        "stack_size": 1000,
        "use": "Weapons and doors",
    },
}

print("Rust materials:"),
for material in materials:
    print(material, materials[material])