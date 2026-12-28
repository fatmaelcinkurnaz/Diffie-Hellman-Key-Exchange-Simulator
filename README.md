# Diffie-Hellman Key Exchange Simulator

A Python implementation of the Diffie-Hellman key exchange protocol, exploring how modular arithmetic and primitive roots enable two parties to establish a shared secret over a public channel.

## Research Background

This project originated from a mathematical research study on the computational and cryptographic impact of mathematical algorithms in simulating the Diffie-Hellman key exchange.

The implementation translates the mathematical principles behind the protocol into an interactive Python program. It demonstrates how two participants can independently calculate an identical shared secret without directly exchanging their private keys.

## The Mathematics Behind the Simulation

The Diffie-Hellman protocol relies on modular exponentiation.

Given:
- A prime number \(p\)
- A primitive root \(g\) modulo \(p\)
- Alice's private key \(a\)
- Bob's private key \(b\)

The participants calculate their public keys:

\[
A = g^a \bmod p
\]

\[
B = g^b \bmod p
\]

They then independently derive the shared secret:

\[
S_A = B^a \bmod p
\]

\[
S_B = A^b \bmod p
\]

Both calculations produce the same result:

\[
S_A = S_B = g^{ab} \bmod p
\]

This mathematical property allows both parties to establish a common secret without transmitting their private keys.

## Implementation

The simulator is developed entirely in Python using built-in functionality, without requiring external libraries.

Its main components include:

- **Primality Testing:** Checks whether the input number is prime using trial division.
- **Primitive Root Generation:** Searches for a primitive root modulo the selected prime.
- **Private Key Validation:** Ensures that Alice's and Bob's private key inputs fall within the accepted range.
- **Modular Exponentiation:** Calculates public keys and shared secrets using Python's built-in `pow()` function.
- **Secret Verification:** Compares both independently calculated shared secrets.

## Example Simulation

Using the following input values:

| Parameter | Value |
|---|---:|
| Prime number (\(p\)) | 17 |
| Primitive root (\(g\)) | 3 |
| Alice's private key (\(a\)) | 6 |
| Bob's private key (\(b\)) | 13 |

The program produces:

```text
KEY EXCHANGE RESULTS
----------------------------------------
Alice's Public Key: 15
Bob's Public Key: 12
Alice's Shared Secret: 2
Bob's Shared Secret: 2

VERIFICATION
----------------------------------------
Both shared secrets match.
Diffie-Hellman key agreement demonstrated!
```

The matching results demonstrate the mathematical consistency of the key exchange process.

## Running the Project

**Requirements:** Python 3.8 or later.

1. Clone the repository:

```bash
git clone https://github.com/fatmaelcinkurnaz/Diffie-Hellman-Key-Exchange-Simulator.git
```

2. Navigate to the project directory:

```bash
cd Diffie-Hellman-Key-Exchange-Simulator
```

3. Run the simulator:

```bash
python diffie_hellman.py
```

4. Enter a prime number and the private keys requested by the program.

No additional package installation is required.

## Computational Considerations and Limitations

The implementation is intended for mathematical exploration and educational simulation.

The primitive root search uses a straightforward computational approach, while primality testing relies on trial division. These methods are suitable for demonstrating the underlying mathematics with small prime numbers but become inefficient for larger inputs.

The simulator does not implement the security requirements of a production cryptographic system. In particular, it does not use cryptographically secure parameter generation or private key handling.

## Future Improvements

Potential extensions include:

- Implementing probabilistic primality testing, such as the Miller-Rabin test.
- Improving primitive root search efficiency.
- Evaluating computational performance across different prime sizes.
- Extending the simulator to explore larger parameter sets.

## Research Paper

The original research paper accompanying this implementation is included in the repository:

`research_paper.pdf`

## Technologies

- Python
- Modular Arithmetic
- Number Theory
- Diffie-Hellman Key Exchange
- Cryptographic Algorithms