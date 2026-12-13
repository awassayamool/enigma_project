# Enigma Simulator (Phase 1)
 
A simplified, text-based simulator of the three-rotor Enigma I machine,
written in Python with four cooperating classes.
 
## Requirements
 
Python 3.10 or newer. No third-party packages are needed.
 
## How to run
 
```
python enigma.py
```
 
Windows users can use `py enigma.py`. The program asks for three things:
 
1. **Starting windows** (for example `AAA`; press Enter for the default).
2. **Plugboard pairs** (for example `AB CD`; leave empty for none).
3. **Message** to encrypt or decrypt.
 
Example session:
 
```
Starting windows [AAA]: AAA
Plugboard pairs (e.g. AB CD):
Message: HELLOWORLD
Output: ILBDAAMTAZ
Final windows: AAK
```
 
Enigma is reciprocal: typing the output back in with the same starting
windows and plugboard pairs gives the original message.
 
## How to test
 
```
python -m doctest -v enigma.py
python -m unittest -v test_enigma.py
python -m unittest -v test_enigma_public_simplified.py
```
 
## Design
 
| Class | Responsibility |
|---|---|
| `Plugboard` | Reciprocal letter swaps (up to 10 pairs), validated and immutable. |
| `Rotor` | One wired rotor: window position, notch, `advance`, `forward`, `backward`. |
| `Reflector` | Fixed reciprocal reflector B. |
| `EnigmaMachine` | Owns the stepping rules and the full signal path. |
 
Signal path for each letter: step the rotors, then plugboard, right, middle
and left rotors, reflector, left, middle and right rotors back, and
plugboard. Stepping uses the double-step rule: the middle rotor also moves
when it is itself at its notch.
 
## Limitations
 
- Ring settings are fixed at A; there is no ring-setting control.
- Only rotors I, II and III and reflector B are available, in any distinct
  left-to-right order.
- Text only: letters A-Z are encrypted, everything else is discarded, and
  the output has no spaces or punctuation.
- Command-line interface only; there is no keyboard or lampboard display.
- The plugboard accepts at most 10 pairs.