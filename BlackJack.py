import random
import art

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards) > 21:
        cards.remove(11)
        cards.append(1)
    return sum(cards)

def compare(u_score,c_score):
    if u_score == c_score:
        return "Draw"
    elif c_score == 0:
        return "Opponent has a BlackJack. You Lose"
    elif u_score == 0:
        return "You Win!. You have a BlackJack"
    elif u_score > 21:
        return "You went over. You Lose"
    elif c_score > 21:
        return "The Opponent went over. You Win!"
    elif u_score > c_score:
        return "You Win!"
    else:
        return "You Lose"

def play_game():
    print(art.logo)
    user_cards = []
    computer_cards = []
    computer_score = -1
    user_score = -1
    is_game_over = False

    for _ in range(2):
        user_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        user_score = calculate_score(user_cards)
        computer_score = calculate_score(computer_cards)

        print(f"Your Cards: {user_cards}. Current Score: {user_score}")
        print(f"Computer's first hand: {computer_cards[0]}")

        if user_score == 0 or computer_score == 0 or user_score > 21:
            is_game_over = True
        else:
            more_cards = input("Type 'y' to get another card, Type 'n' to pass").lower()
            if more_cards == 'y':
                user_cards.append(deal_card())
            else:
                is_game_over = True

    while computer_score != 0 and computer_score < 17:
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)

    print(f"Computer's final hand: {computer_cards}, Final Score: {computer_score}")
    print(compare(user_score,computer_score))

while input("Do you want to want to play a game of BlackJack?. Type 'y' for yes and 'n' for no").lower() == "y":
    print("\n"*50)
    play_game()

