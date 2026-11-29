from random import shuffle


def create_cards():
    cards = []
    d = {1:"A", 11: "J" , 12:"Q" , 13: "K"}
    for j in range(4):
        for i in range(1, 14):
            if i == 1:
                cards.append("A")
            elif i == 11:
                cards.append("J")
            elif i == 12:
                cards.append("Q")
            elif i == 13:
                cards.append("K")
            else:
                cards.append(int(i))
    shuffle(cards)
    return cards


def div_card(cards):
    player_cards = cards[:2]
    computer_cards = cards[2:4]
    cards = cards[4:]
    return player_cards, computer_cards, cards