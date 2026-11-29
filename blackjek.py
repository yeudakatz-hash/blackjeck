from blackjek.deck import *
from blackjek.turn import *
from blackjek.winner import *




def main():
    cards = create_cards()
    player_cards, computer_cards, cards = div_card(cards)
    print("=== Blackjack ===")
    player_turn(player_cards, cards)
    computer_turn(computer_cards, cards)
    sum_comp = sum_cards(computer_cards)
    print(f"Final score: You {sum_cards(player_cards)} | Computer {sum_comp}")
    print(winner(sum_cards(player_cards), sum_comp))


main()        
        
        
        
        
        
        
        
        

        