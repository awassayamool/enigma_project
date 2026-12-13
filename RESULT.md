# Phase 2 Results Report

All results use rotors I-II-III (left to right), reflector B and ring settings
fixed at A. Intercepts are the synthetic classroom data in
`phase2_intercepts_simplified.txt`. Crib: `WETTERVORHERSAGE`.

## Case A: no plugboard

- Ciphertext: `CLLRHUOGSYSDBJNMEBPBEVSGHYBSB`
- Alignments surviving the no-self-encryption test: 0, 2, 3, 4, 7, 8, 11, 13.
- Exhaustive search over all 26^3 starting windows at offset 0: one match,
  windows `MCK`.
- Searching every allowed alignment gave the same single match: `MCK` at
  offset 0.
- Verification: decrypting the full message with `MCK` gives
  `WETTERVORHERSAGEFOLGTAMMORGEN`.

## Case B: unknown plugboard

- Ciphertext: `PBFOFEPATRCLANWUMDYLLECSCMBTU`, crib offset 0.
- Candidate windows: AAA, PRA, ZZZ. Suggested test letter: `E` (highest degree).
- Trying all 26 partners for `E` in each window left one partial stop: window
  `PRA`, `E` paired with `N`, deduced pairs `AT`, `EN`, `RS`. Thirteen menu
  edges were checked and three stayed unresolved, so this is a hypothesis and
  not yet a complete key.
- Verification with `CandidateChecker` using window `PRA` and pairs
  `AT EN RS` gave `WETTERVORHERSAGEFOLGTAMMORGEN`, so the crib matched and the
  whole message was recovered.

## What the extra tests show

- A short crib is not enough: a two-letter crib matches many settings, and a
  six-letter crib leaves stops in the wrong windows (for example `ZZZ`) that
  still fit the crib but decrypt the message to nonsense.
- A partial stop proves nothing by itself. Only a complete setting checked
  against the whole message is conclusive.

## Limitations

- This is a software teaching model, not a model of the real Turing-Welchman
  Bombe.
- Case B searches only the three given windows and the 26 partners of one
  test letter.