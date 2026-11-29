
def winner(t_player, t_computer):
    if t_player > 21 and t_computer > 21:
        return "It's a draw!!"
    elif t_computer > 21: 
        return "Player is Winner!"
    elif t_player> 21:
        return "Computer is Winner"
    if t_player > t_computer:
        return "Player is Winner!" 
    elif t_computer > t_player:
        return "Computer is Winner"
    else:
        return "It's a draw!!"
