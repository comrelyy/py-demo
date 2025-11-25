import collections

# namedtuple is a factory function for creating tuple subclasses with named fields
# Card is a class with two attributes: rank and suit
Card = collections.namedtuple('Card', ['rank', 'suit'])

class FrenchDeck:
    ranks = [str(n) for n in range(2,11)] + list('JQKA')
    suits = 'spades diamonds clubs hearts'.split()
    
    def __init__(self):
        self._cards = [Card(rank,suit) for suit in self.suits 
                                       for rank in self.ranks] 
        
    def __len__(self):
        return len(self._cards)
    
    def __getitem__(self, position):
        return self._cards[position]
    
    suits_values = dict(spades=3, hearts=2, diamonds=1, clubs=0)

    # The spades_high function is a class method
    # It takes a card as an argument and returns a value
    # The value is calculated by the rank value times the number of suits plus the suit value
    def spades_high(card):
        rank_value = FrenchDeck.ranks.index(card.rank)
        return rank_value * len(FrenchDeck.suits) + FrenchDeck.suits_values[card.suit]
    

    
deck = FrenchDeck()

print(len(deck))

print(deck[0])