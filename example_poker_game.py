"""
Example Poker Game

A demonstration of two players playing 5 hands of poker using the integrated
poker game system. Tracks scores and displays hand results.
"""

from poker_game import Game
from poker_hands import PokerHand


class Player:
    """Represents a poker player with score tracking"""
    
    def __init__(self, name: str):
        """
        Initialize a player
        
        Args:
            name: Player's name
        """
        self.name = name
        self.score = 0
        self.hands_won = 0
        self.hands_played = 0
        self.best_hand = None
        self.hand_history = []
    
    def play_hand(self, hand: PokerHand):
        """
        Record a hand played by this player
        
        Args:
            hand: PokerHand object representing the hand
        """
        self.hands_played += 1
        self.hand_history.append(hand)
        
        # Update best hand if this is better
        if self.best_hand is None or hand > self.best_hand:
            self.best_hand = hand
    
    def win_hand(self, points: int = 1):
        """
        Record a hand win
        
        Args:
            points: Points awarded for winning (default 1)
        """
        self.score += points
        self.hands_won += 1
    
    def get_stats(self) -> dict:
        """
        Get player statistics
        
        Returns:
            Dictionary with player statistics
        """
        win_rate = (self.hands_won / self.hands_played * 100) if self.hands_played > 0 else 0
        
        return {
            'name': self.name,
            'score': self.score,
            'hands_won': self.hands_won,
            'hands_played': self.hands_played,
            'win_rate': round(win_rate, 1),
            'best_hand': self.best_hand
        }
    
    def __str__(self):
        """String representation of the player"""
        return f"{self.name} (Score: {self.score}, Won: {self.hands_won}/{self.hands_played})"


def compare_hands(hand1: PokerHand, hand2: PokerHand) -> str:
    """
    Compare two poker hands and return the result
    
    Args:
        hand1: First poker hand
        hand2: Second poker hand
        
    Returns:
        String describing the comparison result
    """
    if hand1 > hand2:
        return "Player 1 wins"
    elif hand2 > hand1:
        return "Player 2 wins"
    else:
        return "Tie"


def play_poker_game():
    """Play a 5-hand poker game between two players"""
    
    print("=" * 60)
    print("POKER GAME: 5 Hands")
    print("=" * 60)
    
    # Initialize game and players
    game = Game()
    player1 = Player("Alice")
    player2 = Player("Bob")
    
    print(f"Initial deck: {game.deck.size()} cards")
    print(f"Players: {player1.name} vs {player2.name}")
    print()
    
    # Play 5 hands
    for hand_num in range(1, 6):
        print(f"--- HAND {hand_num} ---")
        
        # Check if we need to reshuffle
        if game.deck.size() < 10:  # Need at least 10 cards for 2 hands
            print("Reshuffling discard pile into deck...")
            game.reshuffle_discard_into_deck()
        
        # Deal hands
        hand1 = game.deal_hand()
        hand2 = game.deal_hand()
        
        # Players play their hands
        player1.play_hand(hand1)
        player2.play_hand(hand2)
        
        # Display hands
        print(f"{player1.name}: {hand1}")
        print(f"{player2.name}: {hand2}")
        
        # Determine winner
        if hand1 > hand2:
            player1.win_hand()
            result = f"{player1.name} wins!"
        elif hand2 > hand1:
            player2.win_hand()
            result = f"{player2.name} wins!"
        else:
            result = "Tie!"
        
        print(f"Result: {result}")
        print(f"Deck remaining: {game.deck.size()} cards")
        print()
        
        # Discard hands
        game.discard_hand(hand1)
        game.discard_hand(hand2)
    
    # Game summary
    print("=" * 60)
    print("GAME SUMMARY")
    print("=" * 60)
    
    # Display final scores
    stats1 = player1.get_stats()
    stats2 = player2.get_stats()
    
    print(f"{player1.name}:")
    print(f"  Score: {stats1['score']}")
    print(f"  Hands Won: {stats1['hands_won']}/{stats1['hands_played']} ({stats1['win_rate']}%)")
    print(f"  Best Hand: {stats1['best_hand']}")
    print()
    
    print(f"{player2.name}:")
    print(f"  Score: {stats2['score']}")
    print(f"  Hands Won: {stats2['hands_won']}/{stats2['hands_played']} ({stats2['win_rate']}%)")
    print(f"  Best Hand: {stats2['best_hand']}")
    print()
    
    # Determine overall winner
    if player1.score > player2.score:
        winner = player1.name
    elif player2.score > player1.score:
        winner = player2.name
    else:
        winner = "Tie"
    
    print(f"OVERALL WINNER: {winner}")
    print(f"Final Deck State: {game.get_deck_info()}")
    
    # Display hand history
    print("\n" + "=" * 60)
    print("HAND HISTORY")
    print("=" * 60)
    
    for i, (h1, h2) in enumerate(zip(player1.hand_history, player2.hand_history), 1):
        print(f"Hand {i}:")
        print(f"  {player1.name}: {h1}")
        print(f"  {player2.name}: {h2}")
        print(f"  Winner: {compare_hands(h1, h2)}")
        print()


def main():
    """Main function to run the poker game"""
    try:
        play_poker_game()
    except Exception as e:
        print(f"Error during game: {e}")
        print("This might happen if the deck runs out of cards.")


if __name__ == "__main__":
    main()
