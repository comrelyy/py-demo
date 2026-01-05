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
        self._cards.append(Card('Joker', 'spades'))
        self._cards.append(Card('Joker', 'hearts'))
    def __len__(self):
        return len(self._cards)
    
    def __getitem__(self, position):
        return self._cards[position]
    
    def remove(self, card):
        self._cards.remove(card)
    
    suits_values = dict(spades=3, hearts=2, diamonds=1, clubs=0)

    # The spades_high function is a class method
    # It takes a card as an argument and returns a value
    # The value is calculated by the rank value times the number of suits plus the suit value
    def spades_high(card):
        if card.rank == 'Joker':
            if card.suit == 'spades':
                return 99
            return 100
        rank_value = FrenchDeck.ranks.index(card.rank)
        return rank_value * len(FrenchDeck.suits) + FrenchDeck.suits_values[card.suit]
    

def main():
    import random
    deck = FrenchDeck()
    size = len(deck)
    mark = [1] * 54
    player_num = 3
    player_A = []
    player_B = []
    player_C = []

    for i in range(size - 1):
        remainLen = size - 1 - i
       # print(f"Remaining cards: {remainLen}")
        random_index = random.randint(0, remainLen)
        card = deck[random_index]
        # if mark[random_index] == 0:
        #     for j in range(max(random_index,size - random_index)):
        #         if mark[random_index - j] > 0:
        #             random_index -=  j
        #             break
        #         if mark[random_index + j] > 0:
        #             random_index += j
        #             break
        #     card = deck[random_index]
        # mark[random_index] = 0
       ## print(f"Card {i+1}: {card.rank} of {card.suit}")
        if i % player_num == 0:
            player_A.append(card)
        elif i % player_num == 1:
            player_B.append(card)
        else:
            player_C.append(card)
        deck.remove(card)

    print("\nPlayer A's cards:")
    player_A.sort(key=FrenchDeck.spades_high)
    for card in player_A:
        print(f"{card.rank} of {card.suit}")
    print("\nPlayer B's cards:")
    player_B.sort(key=FrenchDeck.spades_high)
    for card in player_B:
        print(f"{card.rank} of {card.suit}")
    print("\nPlayer C's cards:")
    player_C.sort(key=FrenchDeck.spades_high)
    for card in player_C:
        print(f"{card.rank} of {card.suit}")
    # print(len(deck))
    # print(deck.__getitem__(4))

    # deck.spades_high(deck[0])

    # for card in deck:
    #     print(card)

if __name__ == "__main__":
    main()