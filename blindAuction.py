gavel_art='''                         ___________
                         \         /
                          )_______(
                          |"""""""|_.-._,.---------.,_.-._
                          |       | | |               | | ''-.
                          |       |_| |_             _| |_..-'
                          |_______| '-' `'---------'` '-'
                          )"""""""(
                        ./_________\.
                         `'-------'`
                       .-------------.
                     ./_______________\.
'''

import os
clear = lambda: os.system('cls')

print(gavel_art, end='\n\n')
print("Welcome to the blind auction!",end ="\n\n")
auction_dict={}

bidding=True
while bidding:
    name=input("What is your name? \n")
    bid_amount=int(input("How much do you want to bid? \n$"))
    auction_dict[name]=bid_amount
    ask=input("Are there any other bidders? (y/n) \n")
    if ask=='n':
        clear()
        print("The auction is over!")
        print("The winning bid is: $"+str(auction_dict[max(auction_dict, key=auction_dict.get)]))
        print("The winner is: "+max(auction_dict, key=auction_dict.get))
        print("Thanks for participating!")
        bidding=False
    else:
        clear()
        bidding=True

