
def initialize():
    deck = []
    for i in range(108):
        #amt of cards in uno deck
        id = i
        for n in range(25):
            #amt of cards per color
            val = n        
            d = dict(id=dict(n=val))