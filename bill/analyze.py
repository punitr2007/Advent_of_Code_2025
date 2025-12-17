
data = [
    ("omcjhlbocnjmclejko", "154068733"),
    ("omcjhlbocopclgphgl", "154056620"),
    ("omcjhlbocmkbcljbbh", "154073569"),
    ("omcjhlbocopclgpbdi", "154056647"),
]

def get_pairs(s):
    return [s[i:i+2] for i in range(0, len(s), 2)]

print("Analyzing pairs...")
pair_map = {}
collisions = []

for word, number in data:
    pairs = get_pairs(word)
    digits = list(number)
    
    if len(pairs) != len(digits):
        print(f"Length mismatch: {word} ({len(pairs)}) vs {number} ({len(digits)})")
        continue
        
    for i, (p, d) in enumerate(zip(pairs, digits)):
        d = int(d)
        if p in pair_map:
            if pair_map[p] != d:
                print(f"Collision for {p} at index {i}: {pair_map[p]} vs {d}")
                collisions.append((p, pair_map[p], d, i))
        else:
            pair_map[p] = d

print("\nPair Map:")
for k, v in pair_map.items():
    print(f"{k}: {v}")

print("\nCollisions:", collisions)

# Try to find a function
# d = (a * ord(c1) + b * ord(c2) + c) % 10
print("\nSearching for linear function...")
best_score = 0
best_params = None

for a in range(10):
    for b in range(10):
        for c in range(10):
            score = 0
            total = 0
            for word, number in data:
                pairs = get_pairs(word)
                digits = list(number)
                for i, (p, d) in enumerate(zip(pairs, digits)):
                    # Skip the collision pair 'cl' for now to see if we can fit the rest
                    if p == 'cl': continue
                    
                    val = (a * (ord(p[0]) - 96) + b * (ord(p[1]) - 96) + c) % 10
                    if val == int(d):
                        score += 1
                    total += 1
            
            if score > best_score:
                best_score = score
                best_params = (a, b, c)

print(f"Best linear params (a,b,c): {best_params} Score: {best_score}/{total}")

# Check if the collision can be resolved by previous char
print("\nAnalyzing 'cl' context:")
for word, number in data:
    if 'cl' in word:
        idx = word.index('cl')
        prev_char = word[idx-1] if idx > 0 else None
        pairs = get_pairs(word)
        pair_idx = idx // 2
        digit = number[pair_idx]
        print(f"Word: {word}, cl at {idx}, prev: {prev_char}, digit: {digit}")

