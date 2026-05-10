# MAJOR ASSIGNMENT-1
# Blackjack Card Game using OOP in Python

import random
from enum import Enum


# =========================
# CARD CLASS
# =========================

class Suit(Enum):
    HEARTS = "Hearts"
    DIAMONDS = "Diamonds"
    CLUBS = "Clubs"
    SPADES = "Spades"


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def value(self):
        if self.rank in ['Jack', 'Queen', 'King']:
            return 10
        elif self.rank == 'Ace':
            return 11
        else:
            return int(self.rank)

    def __str__(self):
        return f"{self.rank} of {self.suit.value}"


# =========================
# DECK CLASS
# =========================

class Deck:
    def __init__(self):
        self.cards = []
        ranks = ['Ace', '2', '3', '4', '5', '6',
                 '7', '8', '9', '10',
                 'Jack', 'Queen', 'King']

        for suit in Suit:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)

    def draw_card(self):
        return self.cards.pop()


# =========================
# PLAYER CLASS
# =========================

class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []
        self.stand = False

    def add_card(self, card):
        self.hand.append(card)

    def hand_value(self):
        total = 0
        aces = 0

        for card in self.hand:
            total += card.value()

            if card.rank == 'Ace':
                aces += 1

        while total > 21 and aces:
            total -= 10
            aces -= 1

        return total

    def display_hand(self):
        print(f"\n{self.name}'s Hand:")
        for card in self.hand:
            print(card)

        print("Total =", self.hand_value())


# =========================
# BLACKJACK GAME CLASS
# =========================

class BlackjackGame:
    def __init__(self, num_players):
        self.deck = Deck()
        self.deck.shuffle()

        self.players = []

        for i in range(num_players):
            name = input(f"Enter Player {i+1} Name: ")
            self.players.append(Player(name))

        self.dealer = Player("Dealer")

    def initial_deal(self):
        for player in self.players:
            player.add_card(self.deck.draw_card())
            player.add_card(self.deck.draw_card())

        self.dealer.add_card(self.deck.draw_card())
        self.dealer.add_card(self.deck.draw_card())

    def player_turns(self):
        for player in self.players:

            while not player.stand:

                player.display_hand()

                if player.hand_value() > 21:
                    print(player.name, "BUSTED!")
                    break

                choice = input("Hit or Stand? (h/s): ").lower()

                if choice == 'h':
                    player.add_card(self.deck.draw_card())

                else:
                    player.stand = True

    def dealer_turn(self):

        print("\nDealer's Turn")

        while self.dealer.hand_value() <= 16:
            self.dealer.add_card(self.deck.draw_card())

        self.dealer.display_hand()

        if self.dealer.hand_value() > 21:
            print("Dealer BUSTED!")

    def show_results(self):

        dealer_total = self.dealer.hand_value()

        for player in self.players:

            player_total = player.hand_value()

            print(f"\nResult for {player.name}")

            if player_total > 21:
                print("Player Busted! Dealer Wins.")

            elif dealer_total > 21:
                print("Dealer Busted! Player Wins.")

            elif player_total > dealer_total:
                print("Player Wins!")

            elif player_total < dealer_total:
                print("Dealer Wins!")

            else:
                print("Match Draw!")

    def play_game(self):

        self.initial_deal()

        self.player_turns()

        self.dealer_turn()

        self.show_results()


# =========================
# MAIN PROGRAM
# =========================

num_players = int(input("Enter Number of Players: "))

game = BlackjackGame(num_players)

game.play_game()