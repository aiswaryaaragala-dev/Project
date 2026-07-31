import random

# Create deck
colors = ["Red", "Green", "Blue", "Yellow"]
numbers = [str(i) for i in range(10)]

deck = [color + " " + number for color in colors for number in numbers]
random.shuffle(deck)

# Deal cards
player1 = [deck.pop() for _ in range(5)]
player2 = [deck.pop() for _ in range(5)]

# Start card
top_card = deck.pop()

turn = 1

while player1 and player2:
    print("\nTop Card:", top_card)

    if turn == 1:
        hand = player1
        print("Player 1 Cards:")
    else:
        hand = player2
        print("Player 2 Cards:")

    for i, card in enumerate(hand):
        print(i, card)

    choice = input("Enter card index to play or D to draw: ")

    if choice.upper() == "D":
        if deck:
            drawn_card = deck.pop()
            hand.append(drawn_card)
            print("You drew:", drawn_card)
        else:
            print("No more cards left in the deck!")

    else:
        try:
            choice = int(choice)

            if choice < 0 or choice >= len(hand):
                print("Invalid card index!")
                continue

            card = hand[choice]

            top_color, top_number = top_card.split()
            card_color, card_number = card.split()

            if top_color == card_color or top_number == card_number:
                top_card = hand.pop(choice)
                print("Played:", top_card)
            else:
                print("Invalid move! Card does not match.")
                continue

        except ValueError:
            print("Please enter a valid number or D.")
            continue

    turn = 2 if turn == 1 else 1

if not player1:
    print("\nPlayer 1 Wins!")
else:
    print("\nPlayer 2 Wins!")