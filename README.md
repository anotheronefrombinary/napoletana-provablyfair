# Napoletana.ge — Provably Fair Giveaway Verifier

Independently verify that giveaway draws on [Napoletana.ge](https://napoletana.ge/giveaways) are conducted fairly.

## How It Works

Every giveaway draw on Napoletana.ge uses:

1. **Cryptographic randomness**: A 256-bit random seed generated via `secrets.token_hex(32)`
2. **Fisher-Yates shuffle**: The standard unbiased shuffling algorithm
3. **Deterministic replay**: Anyone can reproduce the exact same shuffle with the published seed

After a draw, the following data is published on the giveaway page:

| Field | Description |
|-------|-------------|
| Random Seed | 64-character hex string (256 bits of entropy) |
| Algorithm | Fisher-Yates shuffle |
| Total Participants | Number of entries in the draw |
| Winner Indices | Positions in the shuffled array |

## Verify a Draw

### Option 1: Run the Script

```bash
python3 verify_draw.py
```

Enter the seed, participant count, and winner count when prompted. Compare the output with the published winner indices.

### Option 2: Command Line

```bash
python3 verify_draw.py \
  --seed "8e08cfe76281bdb8741f6e3b2a18d5aba0a900f83ceed0a1fda34db851b0d706" \
  --participants 100 \
  --winners 3
```

### Option 3: Verify Manually

```python
import random

seed = "YOUR_SEED_HERE"
n = 100  # participants
k = 3    # winners

rng = random.Random(seed)
indices = list(range(n))
for i in range(len(indices) - 1, 0, -1):
    j = rng.randint(0, i)
    indices[i], indices[j] = indices[j], indices[i]

print("Winner indices:", indices[:k])
```

## Requirements

- Python 3.8+ (no external dependencies)

## License

MIT
