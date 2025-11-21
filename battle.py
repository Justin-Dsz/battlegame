import random as rd
from getpass import getpass
import time

class Player:
    health = 100
    mode = 0
    def attack(self):
        self.damage = rd.randint(1,10)
        return self.damage
    
    def defend(self):
        mode = 1

p1 = Player()
p2 = Player()

print("WELCOME TO BATTLE!\n")
while (p1.health > 0) and (p2.health > 0):
    print(f"Player1 health: {p1.health}\nPlayer2 health: {p2.health}\n")
    while True:
        choice = getpass("Player1 choose:\n1.Attack\n2.Defend\n")
        if (choice == 1) or (choice == 2):
            break
        else:
            print("Invalid choice, enter again...\n")

    if choice == 1:
        damage = p1.attack()
        if p2.mode == 0:
            p2.health -= damage
            print(f"Player1 attacked! - {damage} damage!")
        else:

    else:
        p1.defend()
        