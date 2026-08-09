import random

suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

def create_deck():
    deck=[]

    for suit in suits:
        for rank in ranks:
            deck.append((rank, suit))

    return deck

def shuffle_deck(deck):
    random.shuffle(deck)

def deal_card(deck):
    return deck.pop()

def calculate_hand_value(hand):
    total = 0
    aces = 0

    for card in hand:
        rank = card[0]

        if rank in ["J", "Q", "K"]:
            total += 10
        elif rank == "A":
            total += 11
            aces += 1
        else:
            total += int(rank)

    while total > 21 and aces > 0:
        total -= 10
        aces -= 1

    return total

def display_card(card):
    print(f"{card[0]} of {card[1]}")

def display_game(player_hand, dealer_hand):
    print("\nDealer:")
    display_card(dealer_hand[0])
    print("[Hidden Card]")

    print("\nPlayer:")
    for card in player_hand:
        display_card(card)

    print("Total:", calculate_hand_value(player_hand))

def player_turn(deck, player_hand, dealer_hand):

    while calculate_hand_value(player_hand) < 21:

        choice = input("\nWould you like to hit or stand? (h/s): ").lower().strip()

        if choice == "h":
            player_hand.append(deal_card(deck))
            display_game(player_hand, dealer_hand)

        elif choice == "s":
            break
        else:
            print("Please enter 'h' or 's'.")

    total = calculate_hand_value(player_hand)

    if total > 21:
        print("\nYou busted!")

def display_dealer_hand(dealer_hand):
    print("\nDealer:")

    for card in dealer_hand:
        display_card(card)

    print("Total:", calculate_hand_value(dealer_hand))

def dealer_turn(deck, dealer_hand):
    display_dealer_hand(dealer_hand)

    while calculate_hand_value(dealer_hand) < 17:
        print("\n Dealer hits.")

        dealer_hand.append(deal_card(deck))
        display_dealer_hand(dealer_hand)

    if calculate_hand_value(dealer_hand) > 21:
        print("\nDealer busted!")
    else:
        print("\nDealer stands.")

def determine_winner(player_hand, dealer_hand):
    player_total = calculate_hand_value(player_hand)
    dealer_total = calculate_hand_value(dealer_hand)

    player_blackjack = is_blackjack(player_hand)
    dealer_blackjack = is_blackjack(dealer_hand)
    

    if player_blackjack and dealer_blackjack:
        print("\nBoth have blackjack. Push!")

    elif player_blackjack:
        print("\nBlackjack! You win!")

    elif dealer_blackjack:
        print("\nDealer had blackjack. Dealer wins!")

    elif player_total > 21:
        print("\nDealer wins!")

    elif dealer_total > 21:
        print("\nYou win!")

    elif player_total > dealer_total:
        print("\nYou win!")

    elif dealer_total > player_total:
        print("\nDealer wins!")

    else:
        print("\nPush!")

def is_blackjack(hand):
    return len(hand) == 2 and calculate_hand_value(hand) == 21

def play_round():
    deck = create_deck()
    shuffle_deck(deck)

    player_hand = []
    dealer_hand = []

    player_hand.append(deal_card(deck))
    dealer_hand.append(deal_card(deck))
    player_hand.append(deal_card(deck))
    dealer_hand.append(deal_card(deck))

    display_game(player_hand, dealer_hand)

    if is_blackjack(player_hand) or is_blackjack(dealer_hand):
        display_dealer_hand(dealer_hand)
        determine_winner(player_hand, dealer_hand)
        return

    player_turn(deck, player_hand, dealer_hand)

    if calculate_hand_value(player_hand) <= 21:
        dealer_turn(deck, dealer_hand)

    determine_winner(player_hand, dealer_hand)

play_round()