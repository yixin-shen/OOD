from tracemalloc import start
from datetime import datetime
import math

import random

class Player:
    def __init__(self, name, pos):
        self.name = name
        self.pos = pos

class Game:
    def __init__(self, size, jumps, player_names):
        self.size = size
        self.jumps = jumps
        self.players = []

        for name in player_names:
            self.players.append(Player(name, 0))
        self.turn = 0
        self.winner = None
    
    def dice(self):
        return random.randint(1,6)
    
    def get_next_pos(self, curr_pos, steps):
        next_pos = curr_pos + steps
        if next_pos > self.size:
            return curr_pos
        if next_pos in self.jumps:
            return self.jumps[next_pos]
        return next_pos
    def play_turn(self):
        if self.winner:
            print("game is finishied")
            return

   
        player = self.players[self.turn]
        
        steps = self.dice()
        old_pos = player.pos
        new_pos = self.get_next_pos(old_pos, steps)
        player.pos = new_pos
        print(player.name, "rolled", steps, ":", old_pos, "->", new_pos)

        if player.pos == self.size:
            self.winner = player
            print(player.name)
            return
        self.turn = (self.turn + 1) % len(self.players)

jumps = {
    3: 22,
    5: 8,
    27: 1,
    21: 9
}

jumps = {
    3: 22,
    5: 8,
    27: 1,
    21: 9
}

game = Game(30, jumps, ["Alice", "Bob"])

game.play_turn()
game.play_turn()
game.play_turn()
game.play_turn()