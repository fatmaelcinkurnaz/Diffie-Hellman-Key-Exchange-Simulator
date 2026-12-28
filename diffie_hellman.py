
def is_prime(num):
    """Check whether a number is prime."""
    if num < 2:
        return False

    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False

    return True


def generate_primitive_root(prime):
    """Find a primitive root modulo a prime number."""
    for root in range(2, prime):
        remainders = set()

        for power in range(1, prime):
            remainder = pow(root, power, prime)

            if remainder in remainders:
                break

            remainders.add(remainder)
        else:
            if len(remainders) == prime - 1:
                return root

    return None


def get_private_key(name, prime):
    """Get a valid private key from the user."""
    while True:
        try:
            key = int(input(
                f"Enter {name}'s private key "
                f"(between 1 and {prime - 2}): "
            ))

            if 1 <= key <= prime - 2:
                return key

            print("Invalid key. Please try again.")

        except ValueError:
            print("Please enter an integer.")


def main():
    print("DIFFIE-HELLMAN KEY EXCHANGE SIMULATOR")
    print("-" * 40)

    # Get a valid prime number
    while True:
        try:
            prime = int(input("Enter a prime number (minimum 3): "))

            if prime >= 3 and is_prime(prime):
                break

            print("The number must be a prime greater than or equal to 3.")

        except ValueError:
            print("Please enter an integer.")

    # Generate a primitive root
    primitive_root = generate_primitive_root(prime)

    if primitive_root is None:
        print("No primitive root found.")
        return

    print(f"\nPrime number (p): {prime}")
    print(f"Primitive root (g): {primitive_root}")

    # Get private keys
    alice_private_key = get_private_key("Alice", prime)
    bob_private_key = get_private_key("Bob", prime)

    # Calculate public keys
    alice_public_key = pow(
        primitive_root, alice_private_key, prime
    )

    bob_public_key = pow(
        primitive_root, bob_private_key, prime
    )

    # Calculate shared secrets
    alice_shared_secret = pow(
        bob_public_key, alice_private_key, prime
    )

    bob_shared_secret = pow(
        alice_public_key, bob_private_key, prime
    )

    # Display public keys and shared secrets
    print("\nKEY EXCHANGE RESULTS")
    print("-" * 40)

    print("Alice's Public Key:", alice_public_key)
    print("Bob's Public Key:", bob_public_key)

    print("Alice's Shared Secret:", alice_shared_secret)
    print("Bob's Shared Secret:", bob_shared_secret)

    # Verify the shared secrets
    print("\nVERIFICATION")
    print("-" * 40)

    if alice_shared_secret == bob_shared_secret:
        print("Both shared secrets match.")
        print("Diffie-Hellman key agreement demonstrated!")
    else:
        print("The shared secrets do not match.")


if __name__ == "__main__":
    main()
