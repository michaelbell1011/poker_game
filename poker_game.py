"""
Poker Game Module

A module containing a Game class for managing a deck of cards and discard pile
for poker games.
"""

import random
from typing import List, Optional
from poker_hands import Card, Suit, PokerHand, get_highest_poker_hand


class Deck:
    """Represents a deck of playing cards"""
    
    def __init__(self):
        """Initialize a new deck with all 52 cards"""
        self.cards: List[Card] = []
        self._populate_deck()
    
    def _populate_deck(self):
        """Populate the deck with all 52 standard playing cards"""
        self.cards = []
        for suit in Suit:
            for rank in range(2, 15):  # 2 through Ace (14)
                self.cards.append(Card(rank, suit))
    
    def shuffle(self):
        """Shuffle the deck using Fisher-Yates algorithm"""
        random.shuffle(self.cards)
    
    def draw_card(self) -> Optional[Card]:
        """
        Draw a card from the top of the deck
        
        Returns:
            Card object if deck is not empty, None otherwise
        """
        if self.cards:
            return self.cards.pop()
        return None
    
    def draw_cards(self, count: int) -> List[Card]:
        """
        Draw multiple cards from the deck
        
        Args:
            count: Number of cards to draw
            
        Returns:
            List of Card objects (may be less than requested if deck runs out)
        """
        drawn_cards = []
        for _ in range(min(count, len(self.cards))):
            card = self.draw_card()
            if card:
                drawn_cards.append(card)
        return drawn_cards
    
    def add_card(self, card: Card):
        """
        Add a card to the deck
        
        Args:
            card: Card object to add
        """
        self.cards.append(card)
    
    def add_cards(self, cards: List[Card]):
        """
        Add multiple cards to the deck
        
        Args:
            cards: List of Card objects to add
        """
        self.cards.extend(cards)
    
    def size(self) -> int:
        """Return the number of cards in the deck"""
        return len(self.cards)
    
    def is_empty(self) -> bool:
        """Check if the deck is empty"""
        return len(self.cards) == 0
    
    def reset(self):
        """Reset the deck to a full 52-card deck and shuffle"""
        self._populate_deck()
        self.shuffle()
    
    def __str__(self):
        """String representation of the deck"""
        return f"Deck({self.size()} cards)"
    
    def __repr__(self):
        return f"Deck({self.cards})"


class DiscardPile:
    """Represents a discard pile for used cards"""
    
    def __init__(self):
        """Initialize an empty discard pile"""
        self.cards: List[Card] = []
    
    def add_card(self, card: Card):
        """
        Add a card to the discard pile
        
        Args:
            card: Card object to discard
        """
        self.cards.append(card)
    
    def add_cards(self, cards: List[Card]):
        """
        Add multiple cards to the discard pile
        
        Args:
            cards: List of Card objects to discard
        """
        self.cards.extend(cards)
    
    def take_all(self) -> List[Card]:
        """
        Take all cards from the discard pile
        
        Returns:
            List of all cards that were in the discard pile
        """
        all_cards = self.cards.copy()
        self.cards.clear()
        return all_cards
    
    def size(self) -> int:
        """Return the number of cards in the discard pile"""
        return len(self.cards)
    
    def is_empty(self) -> bool:
        """Check if the discard pile is empty"""
        return len(self.cards) == 0
    
    def peek_top(self) -> Optional[Card]:
        """
        Look at the top card without removing it
        
        Returns:
            Top card if pile is not empty, None otherwise
        """
        if self.cards:
            return self.cards[-1]
        return None
    
    def clear(self):
        """Clear all cards from the discard pile"""
        self.cards.clear()
    
    def __str__(self):
        """String representation of the discard pile"""
        return f"DiscardPile({self.size()} cards)"
    
    def __repr__(self):
        return f"DiscardPile({self.cards})"


class Game:
    """Main game class managing deck and discard pile"""
    
    def __init__(self):
        """Initialize a new game with a shuffled deck and empty discard pile"""
        self.deck = Deck()
        self.discard = DiscardPile()
        self.deck.shuffle()
    
    def deal_hand(self, num_cards: int = 5) -> PokerHand:
        """
        Deal a hand of cards from the deck and evaluate it as a poker hand
        
        Args:
            num_cards: Number of cards to deal (default 5)
            
        Returns:
            PokerHand object representing the evaluated hand
            
        Raises:
            ValueError: If num_cards is not 5 (required for poker hands)
        """
        if num_cards != 5:
            raise ValueError("Poker hands must contain exactly 5 cards")
        
        cards = self.deck.draw_cards(num_cards)
        if len(cards) != 5:
            raise ValueError("Not enough cards in deck to deal a poker hand")
        
        return get_highest_poker_hand(cards)
    
    def deal_cards(self, num_cards: int) -> List[Card]:
        """
        Deal raw cards from the deck without evaluation
        
        Args:
            num_cards: Number of cards to deal
            
        Returns:
            List of Card objects
        """
        return self.deck.draw_cards(num_cards)
    
    def discard_hand(self, hand: PokerHand):
        """
        Discard a poker hand
        
        Args:
            hand: PokerHand object to discard
        """
        self.discard.add_cards(hand.cards)
    
    def discard_cards(self, cards: List[Card]):
        """
        Discard raw cards
        
        Args:
            cards: List of Card objects to discard
        """
        self.discard.add_cards(cards)
    
    def reshuffle_discard_into_deck(self):
        """
        Reshuffle all discarded cards back into the deck
        This is useful when the deck runs out of cards
        """
        if not self.discard.is_empty():
            discarded_cards = self.discard.take_all()
            self.deck.add_cards(discarded_cards)
            self.deck.shuffle()
    
    def reset_game(self):
        """Reset the game with a fresh shuffled deck and empty discard pile"""
        self.deck.reset()
        self.discard.clear()
    
    def get_deck_info(self) -> dict:
        """
        Get information about the current state of the deck and discard pile
        
        Returns:
            Dictionary with deck and discard pile information
        """
        return {
            'deck_size': self.deck.size(),
            'discard_size': self.discard.size(),
            'total_cards': self.deck.size() + self.discard.size(),
            'deck_empty': self.deck.is_empty(),
            'discard_empty': self.discard.is_empty()
        }
    
    def __str__(self):
        """String representation of the game"""
        return f"Game(Deck: {self.deck}, Discard: {self.discard})"
    
    def __repr__(self):
        return f"Game(deck={self.deck}, discard={self.discard})"


# Example usage and test cases
if __name__ == "__main__":
    print("Poker Game Module Test")
    print("=" * 30)
    
    # Create a new game
    game = Game()
    print(f"Initial game state: {game}")
    print(f"Game info: {game.get_deck_info()}")
    print()
    
    # Deal a few hands
    print("Dealing hands:")
    hand1 = game.deal_hand()
    print(f"Hand 1: {hand1}")
    
    hand2 = game.deal_hand()
    print(f"Hand 2: {hand2}")
    
    print(f"Deck size after dealing: {game.deck.size()}")
    print()
    
    # Discard the hands
    print("Discarding hands:")
    game.discard_hand(hand1)
    game.discard_hand(hand2)
    print(f"Discard pile size: {game.discard.size()}")
    print(f"Top card in discard: {game.discard.peek_top()}")
    print()
    
    # Test reshuffling
    print("Reshuffling discard into deck:")
    game.reshuffle_discard_into_deck()
    print(f"After reshuffle: {game.get_deck_info()}")
    print()
    
    
    # Test dealing all cards
    print("\nDealing all remaining cards:")
    all_cards = []
    while not game.deck.is_empty():
        card = game.deck.draw_card()
        if card:
            all_cards.append(card)
    
    print(f"Dealt {len(all_cards)} cards")
    print(f"Deck empty: {game.deck.is_empty()}")
    print(f"Total cards dealt: {len(all_cards)}")

    # Test deck reset
    print("Resetting game:")
    game.reset_game()
    print(f"After reset: {game.get_deck_info()}")