from .add_sum_cards import *
from .validations import *



def player_turn(player_cards, cards):
    choose = "d"
    while not choose == "s":
        print(f"Your hand: {player_cards} | Total: {sum_cards(player_cards)}")
        if sum_cards(player_cards) > 21:
            break
        choose = validate_choose()
        if choose == "d":
            add_card(player_cards, cards, "player") 
    
    
    
    
def computer_turn(computer_cards, cards):
    print("Computer's turn")
    print(f"Computer's hand: {computer_cards} | Total: {sum_cards(computer_cards)}")
    while sum_cards(computer_cards) < 18:
        if sum_cards(computer_cards) < 18:
            add_card(computer_cards, cards, "Computer")
            print(f"Computer's hand: {computer_cards} | Total: {sum_cards(computer_cards)}")

