def get_val(char):
    """Converts a letter to its number (a=1, z=26)."""
    return ord(char.lower()) - 96

def get_char(val):
    """Converts a number back to a letter (1=a, ...)."""
    if 1 <= val <= 26:
        return chr(val + 96)
    return '?'

def find_best_reference(target_num, dataset):
    """Finds the dataset entry that shares the most leading digits with the target."""
    best_match = None
    max_score = -1

    for word, num in dataset:
        # Calculate matching prefix length
        score = 0
        for i in range(min(len(num), len(target_num))):
            if num[i] == target_num[i]:
                score += 1
            else:
                break
        
        if score > max_score:
            max_score = score
            best_match = (word, num)
            
    return best_match

def main():
    # --- EMBEDDED KNOWLEDGE BASE ---
    data = [
        ("omcjhlbocnjmclejko", "154068733"),
        ("omcjhlbocopclgphgl", "154056620"),
        ("omcjhlbocmkbcljbbh", "154073569"),
        ("omcjhlbocopclgpbdi", "154056647"),
        ("omcjhlbocopclgpbdh", "154056648"),
        ("omcjhlbocopclgpbdg", "154056649"),
        ("omcjhlbocopclgpbdn", "154056642"),
        ("omcjhlbocopclgpbdp", "154056640"),
        ("omcjhlbocopclgpbdo", "154056641"),
        ("omcjhlbocnjmclejkj", "154056734"),
        ("omcjhlbocnjmclejke", "154056739"),
        ("omcjhlbocnjmclejkn", "154056730"),
        ("omcjhlbocnjmclejkp", "154056732"),
        ("omcjhlbocopclgphgk", "154056621"),
    ]

    print(f"--- Logic Solver Loaded ---")
    print(f"Dataset Size: {len(data)} entries")
    print("System ready. Enter a number to generate its word.")
    print("--------------------------------------------------")

    while True:
        target_num = input("\nEnter Target Number (or 'exit'): ").strip().replace(" ", "")
        
        if target_num.lower() == 'exit':
            break

        if len(target_num) != 9:
            print("[!] Error: Please enter exactly 9 digits.")
            continue

        # 1. FIND BEST REFERENCE
        # We look for the number in our list that is closest to the user's input
        ref_word, ref_num = find_best_reference(target_num, data)
        
        # print(f"    (Using Reference: {ref_num})") # Optional: Un-comment to see which logic it picked

        generated_word = ""

        # 2. GENERATE NEW WORD
        for i in range(9):
            # Get Reference Data for this position
            r_char1 = ref_word[i*2]
            r_char2 = ref_word[i*2 + 1]
            r_digit = int(ref_num[i])
            
            # Calculate the Hidden Constant for this specific position/context
            # Logic: Sum + Digit = Constant
            ref_sum = get_val(r_char1) + get_val(r_char2)
            constant = ref_sum + r_digit
            
            # Calculate needed Sum for Target
            # Logic: Constant - TargetDigit = NewSum
            t_digit = int(target_num[i])
            needed_sum = constant - t_digit
            
            # Generate Letters
            # Strategy: Keep the first letter identical to the reference if possible
            val1 = get_val(r_char1)
            val2 = needed_sum - val1
            
            # Adjust if the resulting second letter is mathematically impossible (not a-z)
            if not (1 <= val2 <= 26):
                # Fallback: Split the sum evenly
                val1 = needed_sum // 2
                val2 = needed_sum - val1
            
            generated_word += get_char(val1) + get_char(val2)

        print(f"Generated Word: {generated_word}")

if __name__ == "__main__":
    main()