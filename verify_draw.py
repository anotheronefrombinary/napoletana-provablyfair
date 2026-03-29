#!/usr/bin/env python3
"""
Napoletana.ge — Provably Fair Giveaway Draw Verifier

This script independently verifies that a giveaway draw was conducted fairly
using the Fisher-Yates shuffle algorithm with the published random seed.

How it works:
1. The draw uses a cryptographically random seed (256-bit hex string)
2. Python's random.Random is seeded with this value
3. A Fisher-Yates shuffle is performed on participant indices [0, 1, ..., N-1]
4. The first K indices from the shuffled array are the winners

You can verify any draw by running this script with the published seed,
participant count, and number of winners. The output should match the
published winner indices exactly.

Usage:
    python3 verify_draw.py

    # Or non-interactive:
    python3 verify_draw.py --seed <hex_seed> --participants <N> --winners <K>

Source: https://github.com/anotheronefrombinary/napoletana-provablyfair
Website: https://napoletana.ge/giveaways
"""

import argparse
import random
import sys


def fisher_yates_shuffle(seed: str, n: int) -> list[int]:
    """Perform Fisher-Yates shuffle with the given seed.

    This is the exact same algorithm used by Napoletana.ge's draw system.

    Args:
        seed: Hex string used to seed the PRNG
        n: Number of participants (indices 0 to n-1)

    Returns:
        Shuffled list of indices
    """
    rng = random.Random(seed)
    indices = list(range(n))
    for i in range(len(indices) - 1, 0, -1):
        j = rng.randint(0, i)
        indices[i], indices[j] = indices[j], indices[i]
    return indices


def verify_draw(seed: str, participants: int, num_winners: int) -> list[int]:
    """Verify a draw and return the winner indices.

    Args:
        seed: The published random seed (hex string)
        participants: Total number of participants
        num_winners: Number of winners drawn

    Returns:
        List of winner indices (0-indexed)
    """
    shuffled = fisher_yates_shuffle(seed, participants)
    return shuffled[:num_winners]


def main():
    parser = argparse.ArgumentParser(
        description="Verify a Napoletana.ge provably fair giveaway draw"
    )
    parser.add_argument("--seed", type=str, help="Random seed (hex string)")
    parser.add_argument("--participants", type=int, help="Total participants")
    parser.add_argument("--winners", type=int, help="Number of winners")
    args = parser.parse_args()

    # Interactive mode if no args
    if not args.seed:
        print("=" * 60)
        print("  Napoletana.ge — Provably Fair Draw Verifier")
        print("=" * 60)
        print()
        seed = input("Random Seed (hex): ").strip()
        participants = int(input("Total Participants: ").strip())
        num_winners = int(input("Number of Winners: ").strip())
    else:
        seed = args.seed
        participants = args.participants
        num_winners = args.winners

    if not seed:
        print("Error: Seed is required", file=sys.stderr)
        sys.exit(1)
    if participants < 1:
        print("Error: Must have at least 1 participant", file=sys.stderr)
        sys.exit(1)
    if num_winners < 1 or num_winners > participants:
        print("Error: Invalid number of winners", file=sys.stderr)
        sys.exit(1)

    winner_indices = verify_draw(seed, participants, num_winners)

    print()
    print("=" * 60)
    print("  VERIFICATION RESULT")
    print("=" * 60)
    print(f"  Seed:         {seed[:32]}...")
    print(f"  Participants: {participants}")
    print(f"  Winners:      {num_winners}")
    print(f"  Algorithm:    Fisher-Yates shuffle")
    print(f"  PRNG:         Python random.Random (Mersenne Twister)")
    print()
    print(f"  Winner Indices: {winner_indices}")
    print()
    print("  Compare these indices with the published draw record.")
    print("  If they match, the draw was provably fair.")
    print("=" * 60)


if __name__ == "__main__":
    main()
