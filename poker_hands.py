"""
Poker Hand Evaluator

A comprehensive Python module for evaluating poker hands from 5 cards.
Supports all standard poker hand rankings from high card to royal flush.
"""

from collections import Counter
from enum import Enum
from typing import List, Tuple, Optional


class Suit(Enum):
    """Card suits"""
    HEARTS = "H"
    DIAMONDS = "D"
    CLUBS = "C"
    SPADES = "S"


class HandRank(Enum):
    """Poker hand rankings from highest to lowest"""
    ROYAL_FLUSH = 10
    STRAIGHT_FLUSH = 9
    FOUR_OF_A_KIND = 8
    FULL_HOUSE = 7
    FLUSH = 6
    STRAIGHT = 5
    THREE_OF_A_KIND = 4
    TWO_PAIR = 3
    ONE_PAIR = 2
    HIGH_CARD = 1


class Card:
    """Represents a playing card"""
    
    def __init__(self, rank: int, suit: Suit):
        """
        Initialize a card
        
        Args:
            rank: Card rank (2-14, where 11=J, 12=Q, 13=K, 14=A)
            suit: Card suit
        """
        if not (2 <= rank <= 14):
            raise ValueError("Rank must be between 2 and 14")
        self.rank = rank
        self.suit = suit
    
    def __str__(self):
        """String representation of the card"""
        rank_str = {11: 'J', 12: 'Q', 13: 'K', 14: 'A'}.get(self.rank, str(self.rank))
        return f"{rank_str}{self.suit.value}"
    
    def __repr__(self):
        return f"Card({self.rank}, {self.suit})"
    
    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit
    
    def __lt__(self, other):
        return self.rank < other.rank


class PokerHand:
    """Represents a poker hand and its evaluation"""
    
    def __init__(self, cards: List[Card]):
        """
        Initialize a poker hand
        
        Args:
            cards: List of exactly 5 Card objects
        """
        if len(cards) != 5:
            raise ValueError("A poker hand must contain exactly 5 cards")
        
        self.cards = sorted(cards, key=lambda c: c.rank, reverse=True)
        self.rank, self.kickers = self._evaluate_hand()
    
    def _evaluate_hand(self) -> Tuple[HandRank, List[int]]:
        """
        Evaluate the poker hand and return its rank and kickers
        
        Returns:
            Tuple of (hand_rank, kickers) where kickers are sorted by importance
        """
        ranks = [card.rank for card in self.cards]
        suits = [card.suit for card in self.cards]
        rank_counts = Counter(ranks)
        
        # Check for flush
        is_flush = len(set(suits)) == 1
        
        # Check for straight
        is_straight, straight_high = self._check_straight(ranks)
        
        # Check for straight flush
        if is_straight and is_flush:
            if straight_high == 14:  # Ace high straight
                return HandRank.ROYAL_FLUSH, [14]
            else:
                return HandRank.STRAIGHT_FLUSH, [straight_high]
        
        # Check for four of a kind
        if 4 in rank_counts.values():
            four_kind = [rank for rank, count in rank_counts.items() if count == 4][0]
            kicker = [rank for rank, count in rank_counts.items() if count == 1][0]
            return HandRank.FOUR_OF_A_KIND, [four_kind, kicker]
        
        # Check for full house
        if 3 in rank_counts.values() and 2 in rank_counts.values():
            three_kind = [rank for rank, count in rank_counts.items() if count == 3][0]
            pair = [rank for rank, count in rank_counts.items() if count == 2][0]
            return HandRank.FULL_HOUSE, [three_kind, pair]
        
        # Check for flush
        if is_flush:
            return HandRank.FLUSH, sorted(ranks, reverse=True)
        
        # Check for straight
        if is_straight:
            return HandRank.STRAIGHT, [straight_high]
        
        # Check for three of a kind
        if 3 in rank_counts.values():
            three_kind = [rank for rank, count in rank_counts.items() if count == 3][0]
            kickers = sorted([rank for rank, count in rank_counts.items() if count == 1], reverse=True)
            return HandRank.THREE_OF_A_KIND, [three_kind] + kickers
        
        # Check for two pair
        pairs = [rank for rank, count in rank_counts.items() if count == 2]
        if len(pairs) == 2:
            pairs.sort(reverse=True)
            kicker = [rank for rank, count in rank_counts.items() if count == 1][0]
            return HandRank.TWO_PAIR, pairs + [kicker]
        
        # Check for one pair
        if len(pairs) == 1:
            pair = pairs[0]
            kickers = sorted([rank for rank, count in rank_counts.items() if count == 1], reverse=True)
            return HandRank.ONE_PAIR, [pair] + kickers
        
        # High card
        return HandRank.HIGH_CARD, sorted(ranks, reverse=True)
    
    def _check_straight(self, ranks: List[int]) -> Tuple[bool, int]:
        """
        Check if the ranks form a straight
        
        Args:
            ranks: List of card ranks
            
        Returns:
            Tuple of (is_straight, high_card)
        """
        unique_ranks = sorted(set(ranks))
        
        # Check for regular straight
        if len(unique_ranks) == 5:
            if unique_ranks[-1] - unique_ranks[0] == 4:
                return True, unique_ranks[-1]
        
        # Check for ace-low straight (A-2-3-4-5)
        if unique_ranks == [2, 3, 4, 5, 14]:
            return True, 5  # 5 is the high card in ace-low straight
        
        return False, 0
    
    def __str__(self):
        """String representation of the hand"""
        cards_str = " ".join(str(card) for card in self.cards)
        return f"{self.rank.name.replace('_', ' ').lower()}: {cards_str}"
    
    def __repr__(self):
        return f"PokerHand({self.cards})"
    
    def __lt__(self, other):
        """Compare two poker hands"""
        if self.rank.value != other.rank.value:
            return self.rank.value < other.rank.value
        
        # Same hand rank, compare kickers
        for self_kicker, other_kicker in zip(self.kickers, other.kickers):
            if self_kicker != other_kicker:
                return self_kicker < other_kicker
        
        return False  # Hands are equal
    
    def __eq__(self, other):
        """Check if two hands are equal"""
        return self.rank == other.rank and self.kickers == other.kickers


def get_highest_poker_hand(cards: List[Card]) -> PokerHand:
    """
    Determine the highest poker hand from a list of 5 cards
    
    Args:
        cards: List of exactly 5 Card objects
        
    Returns:
        PokerHand object representing the highest possible hand
        
    Raises:
        ValueError: If cards list doesn't contain exactly 5 cards
    """
    return PokerHand(cards)


def create_card(rank: int, suit: str) -> Card:
    """
    Create a card from rank and suit string
    
    Args:
        rank: Card rank (2-14, where 11=J, 12=Q, 13=K, 14=A)
        suit: Suit as string ('H', 'D', 'C', 'S')
        
    Returns:
        Card object
    """
    suit_map = {'H': Suit.HEARTS, 'D': Suit.DIAMONDS, 'C': Suit.CLUBS, 'S': Suit.SPADES}
    if suit not in suit_map:
        raise ValueError(f"Invalid suit: {suit}. Must be one of H, D, C, S")
    
    return Card(rank, suit_map[suit])


# Example usage and test cases
if __name__ == "__main__":
    # Test cases
    test_cases = [
        # Royal Flush
        [Card(14, Suit.SPADES), Card(13, Suit.SPADES), Card(12, Suit.SPADES), 
         Card(11, Suit.SPADES), Card(10, Suit.SPADES)],
        
        # Straight Flush
        [Card(9, Suit.HEARTS), Card(8, Suit.HEARTS), Card(7, Suit.HEARTS), 
         Card(6, Suit.HEARTS), Card(5, Suit.HEARTS)],
        
        # Four of a Kind
        [Card(14, Suit.SPADES), Card(14, Suit.HEARTS), Card(14, Suit.DIAMONDS), 
         Card(14, Suit.CLUBS), Card(2, Suit.SPADES)],
        
        # Full House
        [Card(13, Suit.SPADES), Card(13, Suit.HEARTS), Card(13, Suit.DIAMONDS), 
         Card(7, Suit.CLUBS), Card(7, Suit.SPADES)],
        
        # Flush
        [Card(14, Suit.CLUBS), Card(10, Suit.CLUBS), Card(7, Suit.CLUBS), 
         Card(5, Suit.CLUBS), Card(3, Suit.CLUBS)],
        
        # Straight
        [Card(10, Suit.SPADES), Card(9, Suit.HEARTS), Card(8, Suit.DIAMONDS), 
         Card(7, Suit.CLUBS), Card(6, Suit.SPADES)],
        
        # Three of a Kind
        [Card(8, Suit.SPADES), Card(8, Suit.HEARTS), Card(8, Suit.DIAMONDS), 
         Card(5, Suit.CLUBS), Card(2, Suit.SPADES)],
        
        # Two Pair
        [Card(9, Suit.SPADES), Card(9, Suit.HEARTS), Card(5, Suit.DIAMONDS), 
         Card(5, Suit.CLUBS), Card(2, Suit.SPADES)],
        
        # One Pair
        [Card(10, Suit.SPADES), Card(10, Suit.HEARTS), Card(8, Suit.DIAMONDS), 
         Card(6, Suit.CLUBS), Card(2, Suit.SPADES)],
        
        # High Card
        [Card(14, Suit.SPADES), Card(10, Suit.HEARTS), Card(8, Suit.DIAMONDS), 
         Card(6, Suit.CLUBS), Card(2, Suit.SPADES)],
    ]
    
    hand_names = [
        "royal flush", "straight flush", "four of a kind", "full house", "flush",
        "straight", "three of a kind", "two pair", "one pair", "high card"
    ]
    
    print("Poker Hand Evaluator Test Results:")
    print("=" * 50)
    
    for i, (cards, expected_name) in enumerate(zip(test_cases, hand_names)):
        hand = get_highest_poker_hand(cards)
        print(f"Test {i+1}: {hand}")
        print(f"Expected: {expected_name}")
        actual_name = hand.rank.name.replace('_', ' ').lower()
        print(f"Match: {actual_name == expected_name}")
        print()
