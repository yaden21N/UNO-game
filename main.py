from deck import generate_deck, colors
from player import Player, PCPlayer
import random

deck = generate_deck()
discarded_cards=[deck.pop()]


print("========= Welcome to Uno =============")

while True:
    mode = input("Do you want to play against the PC or other players? (pc/players): ").strip().lower()
    if mode in ['pc']:
        vs_pc = True
        break
    elif mode in ['players']:
        vs_pc = False
        break
    else:
        print("Please enter 'pc' or 'players'")

def draw_card(deck,player:Player,num_cards):
    for _ in range(num_cards):
             if len(deck) > 0:
                    player.hand.append(deck.pop())
             else:
                    print(".")

if vs_pc:
    players = [
        Player("You", [deck.pop() for _ in range(7)]),
        PCPlayer("PC", [deck.pop() for _ in range(7)])
    ]
    num_players = 2
else:
    while True:
         try:
            num_players_input = input("Enter number of players (2-10): ")
            num_players = int(num_players_input)
            if num_players < 2 or num_players > 10:
                print("Please enter a number between 2 and 10.")
                continue
            break
         except ValueError:
            print("Invalid input. Please enter a number.")

    players = [Player(f"Player {i+1}", [deck.pop() for _ in range(7)]) for i in range(num_players)]
current=0
direction=1

while True:
    player = players[current]
    upper_card = discarded_cards[-1]

    print(f"\nCard on top of discard pile: {upper_card}")
    print(player.show_hand())

    if isinstance(player, PCPlayer):
        
        selected_card = player.play_card(upper_card)
        
        if selected_card is not None:
            discarded_cards.append(selected_card)
            print(f"{player.name} played: {selected_card}")
            
            
            if selected_card[0] == "Wild":
                chosen_color = random.choice(colors)
                print(f"{player.name} chooses {chosen_color} for the Wild card")
                
                if selected_card[1] == "+4":
                    new_card = (chosen_color, "+4")
                    next_player_index = current + direction
                    if next_player_index >= len(players):
                        next_player_index = 0
                    elif next_player_index < 0:
                        next_player_index = len(players) - 1
                    next_player = players[next_player_index]
                    draw_card(deck=deck, num_cards=4, player=next_player)
                    current += 1
                else:
                    new_card = (chosen_color, "Wild")

                discarded_cards[-1] = new_card
                selected_card = new_card
        else:
            print(f"{player.name} picked up a card")
            drawn_card = deck.pop()
            if drawn_card[0] == upper_card[0] or drawn_card[1] == upper_card[1]:
                discarded_cards.append(drawn_card)
                selected_card = drawn_card
            else:
                player.hand.append(drawn_card)
                selected_card = None
    else:
        i = 0
        for card in player.hand:
            print(i, card)
            i += 1

        print(f"\n")
        choice = input("Your choice: ")
        if not choice.isdigit():
            print("Please enter a valid digit")
            continue

        choice = int(choice)
        if choice < 0 or choice >= len(player.hand):
                     print("Number out of range.")
                     continue
        
        selected_card = player.hand[choice]
        
       
        if selected_card[0]==upper_card[0] or selected_card[1]==upper_card[1]:
            discarded_cards.append(player.hand.pop(choice))
        elif selected_card[0]=="Wild":
            player.hand.pop(choice)
            while True:
                print(f"Available colors: {colors}")
                new_colour = input("Please select a color: ").strip().capitalize()
                if new_colour in colors:
                    break
                else:
                    print("Invalid color. Please choose from the available colors.")
            
            if selected_card[1] == "+4":
                new_card = (new_colour, "+4")
                next_player_index = current + direction
                if next_player_index >= len(players):
                    next_player_index = 0
                elif next_player_index < 0:
                    next_player_index = len(players) - 1
                next_player = players[next_player_index]
                draw_card(deck=deck, num_cards=4, player=next_player)
                current+=1
            else:
                new_card = (new_colour, "Wild")
            discarded_cards.append(new_card)
        else:
            print("======")
            print("Invalid card played, Please select another card or draw from deck")
            drawn_card=deck.pop()
            if drawn_card[0]==upper_card[0] or drawn_card[1]==upper_card[1]:
                discarded_cards.append(drawn_card)
                selected_card = drawn_card
            else:
                player.hand.append(drawn_card)
                selected_card = None
    
  
    if selected_card:
        if selected_card[1]=="Rev":
             direction *= -1  
        elif selected_card[1]=="Draw 2":
             next_player_index = current + direction
             if next_player_index >= len(players):
                 next_player_index = 0
             elif next_player_index < 0:
                 next_player_index = len(players) - 1
             next_player = players[next_player_index]
             draw_card(deck=deck,num_cards=2,player=next_player)
             current+=1
        elif selected_card[1]=="Skip":
             current += direction


    number_of_cards=len(player.hand)
    if number_of_cards == 1:
        uno_call = input("You have one card! Call UNO? (y/n): ").strip().lower()
        if uno_call.startswith('y'):
            print("UNO!")
        else:
            print("Penalty! You did not call UNO. Draw 2 cards.")
            draw_card(deck=deck,num_cards=2,player=player)
            
    if len(deck)==0:
        deck=generate_deck()

    if number_of_cards==0:
        print(f"\nEND GAME {player.name} WON")
        break

    current += direction
    if current >= len(players):
        current = 0
    elif current < 0:
        current = len(players) - 1

    print(f"\ {player.name} played: {selected_card}")
    print(f"\n")
    print(player.show_hand())
    print(number_of_cards)
    print("===========")
    print(f"\nDiscarded cards :",discarded_cards)
    print("===========")
    print(f"\nAmount of cards left :",len(deck))
    print("===========")
 
