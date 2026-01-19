import random

colors = ["Green", "Yellow", "Red", "Blue"]
def generate_deck():

    deck = []

    for color in colors:
        deck.append((color, 0))

    for color in colors:
        for number in range(1, 10):
            deck.append((color, number))
            deck.append((color, number))

    for _ in range(4):
        deck.append(("Wild", "Wild"))
        deck.append(("Wild","+4"))
    for color in colors:
        for _ in range(2):
            deck.append((color,"Rev"))
            deck.append((color,"Draw 2"))
            deck.append((color,"Skip"))

    random.shuffle(deck)
    # print(len(deck))

    return deck
