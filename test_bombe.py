"""
Run with:  python -m unittest -v test_bombe.py
"""

import unittest

from bombe_starter_simplified import BombeSimulator, CandidateChecker, CribMenu

ORDER = ("I", "II", "III")
INTERCEPT_A = "CLLRHUOGSYSDBJNMEBPBEVSGHYBSB"
INTERCEPT_B = "PBFOFEPATRCLANWUMDYLLECSCMBTU"
CRIB = "WETTERVORHERSAGE"
TRUE_MESSAGE = "WETTERVORHERSAGEFOLGTAMMORGEN"


class TestBombe(unittest.TestCase):
    def test_01_invalid_crib_inputs(self):
        """An empty crib, a colliding offset, or an oversized crib is rejected."""
        with self.assertRaises(ValueError):
            BombeSimulator(INTERCEPT_A, "123 !")        # no letters at all
        with self.assertRaises(ValueError):
            CribMenu("QAXD", "AB", 1)                    # A over A: collision
        with self.assertRaises(ValueError):
            CribMenu("QAXD", "AB", 5)                    # offset out of bounds
        self.assertEqual(BombeSimulator("ABC", "ABCDEF").alignments(), [])

    def test_02_contradiction_is_rejected(self):
        """A plugboard guess that contradicts the crib raises ValueError."""
        attack = BombeSimulator("ICXMSKDITVZQCTWTMBOYI", "CRYPTOGRAPHYANDCODING")
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ORDER, "ABC", "C", "A")

    def test_03_too_many_pairs_is_rejected(self):
        """The max_pairs limit turns an over-large hypothesis into an error."""
        attack = BombeSimulator("ICXMSKDITVZQCTWTMBOYI", "CRYPTOGRAPHYANDCODING")
        ok = attack.propagate(attack.menu(0), ORDER, "ABC", "C", "M")
        self.assertEqual(len(ok["pairs"]), 3)
        with self.assertRaises(ValueError):
            attack.propagate(attack.menu(0), ORDER, "ABC", "C", "M", max_pairs=2)

    def test_04_short_crib_gives_nonunique_candidates(self):
        """A 2-letter crib matches many settings; the true key is only one."""
        attack = BombeSimulator(INTERCEPT_A, "WE")
        matches = attack.search_no_plugboard(orders=[ORDER], offsets=[0])
        windows = [m[1] for m in matches]
        self.assertGreater(len(matches), 1)
        self.assertIn("MCK", windows)

    def test_05_false_positive_stop_is_exposed_by_full_check(self):
        """A stop can fit a short crib yet decrypt the message to nonsense."""
        attack = BombeSimulator(INTERCEPT_B, "WETTER")
        stops = attack.run_menu(attack.menu(0), ORDER, ["ZZZ"],
                                test_letter="E", partners="A")
        self.assertEqual(len(stops), 1)                    # it survives propagation
        checker = CandidateChecker(INTERCEPT_B, "WETTER", 0)
        result = checker.check(ORDER, "ZZZ", stops[0]["pairs"])
        self.assertTrue(result["matches_crib"])            # fits the short crib...
        self.assertNotEqual(result["plaintext"], TRUE_MESSAGE)  # ...but is wrong

    def test_06_case_b_full_key_recovers_message(self):
        """Window PRA with pairs AT EN RS decrypts the whole intercept."""
        attack = BombeSimulator(INTERCEPT_B, CRIB)
        stops = attack.run_menu(attack.menu(0), ORDER, ["AAA", "PRA", "ZZZ"])
        self.assertEqual([(s["positions"], s["pairs"]) for s in stops],
                         [("PRA", ("AT", "EN", "RS"))])
        self.assertGreater(stops[0]["unresolved_edges"], 0)  # still only partial
        result = CandidateChecker(INTERCEPT_B, CRIB, 0).check(
            ORDER, "PRA", ("AT", "EN", "RS"))
        self.assertTrue(result["matches_crib"])
        self.assertEqual(result["plaintext"], TRUE_MESSAGE)


if __name__ == "__main__":
    unittest.main()