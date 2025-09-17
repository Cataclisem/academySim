import random
import matplotlib.pyplot as plt
import numpy as np
from pprint import pprint

#random.seed(42069)

class academy():

    def __init__(self, num_players: int):
        self.num_players = num_players
        self.cards = [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]*num_players
        random.shuffle(self.cards)
        self.players = [{"total": 0, "cards_drawn" : [] } for _ in range(num_players)]

    def play_game(self):
        [self.players[index % self.num_players]["cards_drawn"].append(card) for index, card in enumerate(self.cards)]
        for player in range(self.num_players):
            self.players[player]["total"] = sum(self.players[player]["cards_drawn"])


def converter(num: int):
    hexConv = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, "A", "B", "C", "D"]
    return str(hexConv[num // 14]) + str(hexConv[num % 14])


sim_runs = 1000000
num_players = 6 

total_sips = [[] for _ in range(num_players)]

for i in range(sim_runs):
    game = academy(num_players)
    game.play_game()
    [total_sips[player].append(int(game.players[player]["total"])) for player in range(num_players)]
    
    if i % 100000 == 0:
        print(f"we are at: {i}")

print(f"------------Data Analyse----------------")

for index, data in enumerate(total_sips):
    non_repeat = set(data)
    points_data, height_data = zip(*[(x, data.count(x)) for x in non_repeat])
    labels = [converter(x) for x in points_data]
    plt.bar(points_data, height=height_data, tick_label = labels)
    print(f"player {index + 1} stats: ")
    print(f" Mean:               {np.mean(data)},\n Variance:           {np.var(data)},\n Standard Deviation: {np.std(data)}")
    print(f" Worst Game: {converter(min(data))}, Best Game: {converter(max(data))}")
    print(f"---------------------------")

plt.locator_params(axis='x', nbins=40)
plt.tight_layout()
plt.show()