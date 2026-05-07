import random
from typing import List


class CardInstance:
    def __init__(self, instance_id: int, card_id: str, owner_id: int | str):
        self.instance_id = instance_id
        self.card_id = card_id
        self.owner_id = owner_id


class PlayerState:
    def __init__(self,  player_id: int):
        self.player_id = player_id
        self.authority = 50
        self.trade = 0
        self.combat = 0

        self.deck: list[CardInstance] = []
        self.hand: list[CardInstance] = []
        self.discard_pile: list[CardInstance] = []
        self.in_play_ships: list[CardInstance] = []
        self.in_play_bases: list[CardInstance] = []

    def reset_turn_resources(self):
        self.trade = 0
        self.combat = 0


def draw_cards(player: PlayerState, n: int) -> List[CardInstance]:
    drawn: List[CardInstance] = []

    for _ in range(n):
        if not player.deck:
            if not player.discard_pile:
                break

            random.shuffle(player.discard_pile)
            player.deck = player.discard_pile
            player.discard_pile = []

        card = player.deck.pop(0)
        player.hand.append(card)
        drawn.append(card)

    return drawn


class MatchState:
    def __init__(self, player1_id, player2_id):
        self.turn_number = 1
        self.current_player_id = player1_id

        self.players: dict[int | str , PlayerState]

