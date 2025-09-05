"""
Example usage of the poker hand evaluator
"""

from poker_hands import get_highest_poker_hand, create_card, Card, Suit

def main():
    """Demonstrate how to use the poker hand evaluator"""
    
    print("Poker Hand Evaluator - Example Usage")
    print("=" * 40)
    
    # Example 1: Create cards using the helper function
    print("\nExample 1: Using create_card helper function")
    cards1 = [
        create_card(14, 'S'),  # Ace of Spades
        create_card(14, 'H'),  # Ace of Hearts
        create_card(14, 'D'),  # Ace of Diamonds
        create_card(14, 'C'),  # Ace of Clubs
        create_card(2, 'S')    # 2 of Spades
    ]
    
    hand1 = get_highest_poker_hand(cards1)
    print(f"Cards: {' '.join(str(card) for card in cards1)}")
    print(f"Hand: {hand1}")
    
    # Example 2: Create cards directly
    print("\nExample 2: Creating cards directly")
    cards2 = [
        Card(10, Suit.SPADES),
        Card(9, Suit.HEARTS),
        Card(8, Suit.DIAMONDS),
        Card(7, Suit.CLUBS),
        Card(6, Suit.SPADES)
    ]
    
    hand2 = get_highest_poker_hand(cards2)
    print(f"Cards: {' '.join(str(card) for card in cards2)}")
    print(f"Hand: {hand2}")
    
    # Example 3: Compare two hands
    print("\nExample 3: Comparing two hands")
    cards3 = [
        Card(13, Suit.SPADES),  # King
        Card(13, Suit.HEARTS),  # King
        Card(7, Suit.DIAMONDS), # 7
        Card(7, Suit.CLUBS),    # 7
        Card(2, Suit.SPADES)    # 2
    ]
    
    hand3 = get_highest_poker_hand(cards3)
    print(f"Hand 1: {hand1}")
    print(f"Hand 2: {hand2}")
    print(f"Hand 3: {hand3}")
    print(f"Hand 1 > Hand 2: {hand1 > hand2}")
    print(f"Hand 1 > Hand 3: {hand1 > hand3}")
    print(f"Hand 2 > Hand 3: {hand2 > hand3}")

if __name__ == "__main__":
    main()
