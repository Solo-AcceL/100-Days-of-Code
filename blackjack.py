import random
import os
clear=lambda: os.system('cls')

deck=[11,2,3,4,5,6,7,8,9,10,10,10,10]

logo = """
.------.            _     _            _    _            _    
|A_  _ |.          | |   | |          | |  (_)          | |   
|( \/ ).-----.     | |__ | | __ _  ___| | ___  __ _  ___| | __
| \  /|K /\  |     | '_ \| |/ _` |/ __| |/ / |/ _` |/ __| |/ /
|  \/ | /  \ |     | |_) | | (_| | (__|   <| | (_| | (__|   < 
`-----| \  / |     |_.__/|_|\__,_|\___|_|\_\ |\__,_|\___|_|\_\\
      |  \/ K|                            _/ |                
      `------'                           |__/           
"""

def deal_card():
    return random.choice(deck)

def score(cards):
    if sum(cards)==21 and len(cards)==2:
        return 0
    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare_hands(score_user,score_dealer):
    if score_user==score_dealer:
        return "It's a tie!"
    elif score_dealer==0:
        return "You lose!!! Dealer has a blackjack!"
    elif score_user==0:
        return "You win!!! You have a blackjack!"
    elif score_user>21:
        return "You lose!!! You busted!"
    elif score_dealer>21:
        return "You win!!! Dealer busted!"
    elif score_user>score_dealer:
        return "You win!!! Your score is higher than the dealer's!"
    else:
        return "You lose!!! Your score is lower than the dealer's!"

def play_game():
    print(logo)
    user_hand=[]
    dealer_hand=[]
    for i in range(2):
        user_hand.append(deal_card())
        dealer_hand.append(deal_card())

    game_over=False
    while not game_over:
        score_user=score(user_hand)
        score_dealer=score(dealer_hand)
        print(f"Your hand is: {user_hand}, Current score: {score_user}")
        print(f"Dealer's hand is: {dealer_hand[0]}")
        if score_user==0 or score_dealer==0 or score_user>21:
            game_over=True
        else:
            ask=input("Would you like to hit or stand? (h/s) \n")
            if ask=='h':
                user_hand.append(deal_card())
                score_user=score(user_hand)
                if score_user>21:
                    game_over=True
            else:
                game_over=True

    while score_dealer!=0 and score_dealer<17:
        dealer_hand.append(deal_card())
        score_dealer=score(dealer_hand)

    print(f"Your hand is: {user_hand}, Final score: {score_user}",end="\n")
    print(f"Dealer's hand is: {dealer_hand}, Final score: {score_dealer}",end="\n")
    print(compare_hands(score_user,score_dealer),end="\n\n")
        
while input("Would you like to play a game of Blackjack? (y/n) \n")=='y':
    clear()
    play_game()
    


    



    

        
    

