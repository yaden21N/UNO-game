
class Player:
    def __init__(self, name, current_hand):
        self.name = name
        self.hand = current_hand
       
        pass

    def show_hand(self):
        return f"{self.name} hand: {self.hand}"

class PCPlayer(Player):
    def __init__(self, name, current_hand):
        super().__init__(name, current_hand)
    
    def find_playable_card(self, top_card):
        for i, card in enumerate(self.hand):
           if card[0] == top_card[0] or card[1] == top_card[1]:
                return i
          
           elif card[0] == "Wild":
                return i
        return None 
    
    def play_card(self, top_card):
        card_index = self.find_playable_card(top_card)
        if card_index is not None:
            played_card = self.hand.pop(card_index)
            return played_card
        return None  
    
 
    
   