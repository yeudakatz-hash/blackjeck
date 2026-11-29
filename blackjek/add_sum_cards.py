
def cards_without_a(cards):
    total = 0
    for i in cards:
        if i in ("K", "Q","J"):
            total += 10
        elif i == "A":
            total+= 1
        else:
            total += i   
    return total         
                




def sum_cards(p_cards):
    total = 0
    for card in p_cards:
        if card == "A":
            if cards_without_a(p_cards) < 12:
                total += 11
            else:
                total += 1
        elif card in ("J", "K", "Q"):
            total += 10
        else:
            total += card
    return total


def add_card(player_cards, cards, player):
    new_card = cards.pop(0)
    if player == "Computer":
        print(f"Computer drew {new_card}")
    else:
        print(f"Your drew {new_card}")
    player_cards.append(new_card)