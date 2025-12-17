def solve_inventory(data):
    parts = data.strip().split('\n\n')    
    range_lines = parts[0].splitlines()
    id_lines = parts[1].splitlines()    
    fresh_ranges = []
    print("--- Processing Ranges ---")
    for line in range_lines:
        start_str, end_str = line.split('-')
        start, end = int(start_str), int(end_str)
        fresh_ranges.append((start, end))
        print(f"Range added: {start} to {end}")
        
    # 3. Parse the Available IDs to check
    ids_to_check = [int(line) for line in id_lines if line.strip()]
    
    # 4. Check for freshness
    fresh_count = 0
    print("\n--- Checking Ingredients ---")
    
    for ingredient_id in ids_to_check:
        is_fresh = False
        # Check this ID against every known fresh range
        for r_start, r_end in fresh_ranges:
            if r_start <= ingredient_id <= r_end:
                print(f"ID {ingredient_id}: Fresh (found in range {r_start}-{r_end})")
                is_fresh = True
                break 
        
        if is_fresh:
            fresh_count += 1
        else:
             print(f"ID {ingredient_id}: Spoiled (no matching range)")
            
    return fresh_count

# The Sample Data from the explanation
# Expected Result: 3 (IDs 5, 11, and 17 are fresh)
sample_input = """3-5
10-14
16-20
12-18

1
5
8
11
17
32
45
31
13
15
19"""

if __name__ == "__main__":
    result = solve_inventory(sample_input)
    print(f"\nTotal fresh ingredients: {result}")