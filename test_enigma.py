"""
Run with:  python -m unittest -v test_enigma.py
"""

import unittest

from enigma import (
    ALPHABET,
    REFLECTOR_B,
    ROTOR_SPECS,
    Plugboard,
    Reflector,
    Rotor,
    make_machine,
)


class TestEnigma(unittest.TestCase):
    def test_01_plugboard_rejects_invalid_pairs(self):
        """Invalid input: overlapping pairs or a letter paired with itself."""
        with self.assertRaises(ValueError):
            Plugboard(("AB", "BC"))
        with self.assertRaises(ValueError):
            Plugboard(("AA",))

    def test_02_rotor_position_validation(self):
        """Valid letters (any case) update the window; invalid ones are rejected."""
        rotor = Rotor("I", ROTOR_SPECS["I"][0], "Q")
        rotor.position = "d"
        self.assertEqual(rotor.position, "D")
        for bad in ("?", "AB", "", 5, None):
            with self.assertRaises(ValueError):
                rotor.position = bad
        self.assertEqual(rotor.position, "D")  # failed sets change nothing

    def test_03_rotor_forward_backward_are_inverses(self):
        """backward(forward(x)) == x at every window position."""
        rotor = Rotor("II", ROTOR_SPECS["II"][0], "E")
        for position in ALPHABET:
            rotor.position = position
            for signal in range(26):
                self.assertEqual(rotor.backward(rotor.forward(signal)), signal)

    def test_04_rotor_advance_wraps_and_reports_notch(self):
        """Z wraps to A, and rotor III has its notch at V."""
        rotor = Rotor("III", ROTOR_SPECS["III"][0], "V", "Z")
        rotor.advance()
        self.assertEqual(rotor.position, "A")
        rotor.position = "V"
        self.assertTrue(rotor.at_notch)
        rotor.advance()
        self.assertFalse(rotor.at_notch)

    def test_05_reflector_is_reciprocal_and_rejects_bad_wiring(self):
        """reflect(reflect(x)) == x and reflect(x) != x; self-mapping fails."""
        reflector = Reflector(REFLECTOR_B)
        for signal in range(26):
            self.assertNotEqual(reflector.reflect(signal), signal)
            self.assertEqual(reflector.reflect(reflector.reflect(signal)), signal)
        with self.assertRaises(ValueError):
            Reflector(ALPHABET)

    def test_06_middle_rotor_double_steps(self):
        """ADU -> ADV -> AEW -> BFX shows the double-step."""
        machine = make_machine(positions="ADU")
        seen = []
        for _ in range(3):
            machine._step_rotors()
            seen.append(machine.positions)
        self.assertEqual(seen, ["ADV", "AEW", "BFX"])

    def test_07_set_positions_is_atomic(self):
        """A bad set_positions call must not change any rotor."""
        machine = make_machine(positions="ADU")
        with self.assertRaises(ValueError):
            machine.set_positions("A?A")
        self.assertEqual(machine.positions, "ADU")

    def test_08_nonletters_are_discarded_without_stepping(self):
        """Spaces, digits and punctuation produce no output and no stepping."""
        machine = make_machine()
        self.assertEqual(machine.process_text("! 123 ,."), "")
        self.assertEqual(machine.positions, "AAA")
        self.assertEqual(make_machine().process_text("a a-1!a"),
                         make_machine().process_text("AAA"))

    def test_09_reference_vectors(self):
        """Known ciphertexts for rotors I-II-III, reflector B, start AAA."""
        self.assertEqual(make_machine().process_text("AAAAA"), "BDZGO")
        self.assertEqual(make_machine().process_text("HELLOWORLD"), "ILBDAAMTAZ")

    def test_10_round_trip_with_fresh_machines(self):
        """Two NEW machines with the same settings encrypt then decrypt."""
        settings = dict(positions="MCK", pairs=("AB", "CD", "EF"))
        ciphertext = make_machine(**settings).process_text("ATTACK")
        self.assertEqual(make_machine(**settings).process_text(ciphertext), "ATTACK")
        self.assertNotEqual(ciphertext, "ATTACK")


if __name__ == "__main__":
    unittest.main()
