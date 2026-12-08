import unittest

from game import collect_item, move_player, new_game


class TestMysteryIsland(unittest.TestCase):

    def test_new_game_starts_with_fresh_state(self):
        game = new_game()

        self.assertEqual(game["energy"], 5)
        self.assertEqual(game["location"], "beach")
        self.assertEqual(game["inventory"], [])
        self.assertEqual(game["status"], "playing")

    def test_invalid_move_does_not_change_state(self):
        game = new_game()

        message = move_player(game, "cave")

        self.assertIn("cannot move", message)
        self.assertEqual(game["location"], "beach")
        self.assertEqual(game["energy"], 5)

    def test_valid_move_costs_one_energy(self):
        game = new_game()

        move_player(game, "jungle")

        self.assertEqual(game["location"], "jungle")
        self.assertEqual(game["energy"], 4)

    def test_move_is_case_and_space_tolerant(self):
        game = new_game()

        move_player(game, "  JUNGLE  ")

        self.assertEqual(game["location"], "jungle")

    def test_rope_can_be_collected_at_beach(self):
        game = new_game()

        message = collect_item(game)

        self.assertIn("Rope", message)
        self.assertIn("rope", game["inventory"])

    def test_item_cannot_be_collected_twice(self):
        game = new_game()

        collect_item(game)
        message = collect_item(game)

        self.assertIn("already", message)
        self.assertEqual(game["inventory"].count("rope"), 1)

    def test_bridge_is_blocked_without_rope(self):
        game = new_game()

        move_player(game, "jungle")
        move_player(game, "cave")

        energy_before = game["energy"]

        message = move_player(game, "old bridge")

        self.assertIn("need a rope", message)
        self.assertEqual(game["location"], "cave")
        self.assertEqual(game["energy"], energy_before)

    def test_lighthouse_is_blocked_without_lantern(self):
        game = new_game()

        game["location"] = "old bridge"
        game["inventory"].append("rope")

        energy_before = game["energy"]

        message = move_player(game, "lighthouse")

        self.assertIn("need a lantern", message)
        self.assertEqual(game["location"], "old bridge")
        self.assertEqual(game["energy"], energy_before)

    def test_lantern_can_be_collected_in_cave(self):
        game = new_game()

        game["location"] = "cave"

        collect_item(game)

        self.assertIn("lantern", game["inventory"])

    def test_player_wins_with_lantern_and_enough_energy(self):
        game = new_game()

        game["inventory"].extend(["rope", "lantern"])
        game["location"] = "old bridge"

        message = move_player(game, "lighthouse")

        self.assertIn("You restored", message)
        self.assertEqual(game["location"], "lighthouse")
        self.assertEqual(game["status"], "won")

    def test_energy_reaching_zero_causes_loss(self):
        game = new_game()

        game["energy"] = 1

        message = move_player(game, "jungle")

        self.assertIn("Game Over", message)
        self.assertEqual(game["energy"], 0)
        self.assertEqual(game["status"], "lost")

    def test_ended_game_cannot_move_again(self):
        game = new_game()

        game["energy"] = 1

        move_player(game, "jungle")

        message = move_player(game, "beach")

        self.assertIn("already ended", message)
        self.assertEqual(game["energy"], 0)


if __name__ == "__main__":
    unittest.main()