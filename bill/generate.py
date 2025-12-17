def get_val(char):
    """Converts a letter to its number (a=1, b=2, ...)."""
    return ord(char.lower()) - 96

def get_char(val):
    """Converts a number back to a letter (1=a, 2=b, ...)."""
    if 1 <= val <= 26:
        return chr(val + 96)
    return '?'

def main():
    print("--- Word-Number Logic Solver ---")
    print("Type 'exit' at any prompt to quit.")
    print("-" * 30)

    while True:
        try:
            # 1. Get User Input
            ref_word = input("\nEnter Reference Word (18 letters): ").strip().replace(" ", "")
            if ref_word.lower() == 'exit': break
            
            ref_num = input("Enter Reference Number (9 digits): ").strip().replace(" ", "")
            if ref_num.lower() == 'exit': break
            
            target_num = input("Enter Target Number (9 digits):    ").strip().replace(" ", "")
            if target_num.lower() == 'exit': break

            # 2. Validation
            if len(ref_word) != 18 or len(ref_num) != 9 or len(target_num) != 9:
                print("\n[!] ERROR: Length mismatch.")
                print(f"    Word must be 18 letters (You entered {len(ref_word)})")
                print(f"    Numbers must be 9 digits (You entered {len(ref_num)} and {len(target_num)})")
                continue

            generated_word = ""
            possible = True

            # 3. Calculation Loop
            for i in range(9):
                # Data for current position
                char1 = ref_word[i*2]
                char2 = ref_word[i*2 + 1]
                ref_digit = int(ref_num[i])
                target_digit = int(target_num[i])

                # Determine the hidden Constant for this position
                # Logic: Constant - Sum = Digit  =>  Constant = Sum + Digit
                current_sum = get_val(char1) + get_val(char2)
                constant = current_sum + ref_digit

                # Solve for new Sum
                # Logic: Constant - NewSum = TargetDigit => NewSum = Constant - TargetDigit
                needed_sum = constant - target_digit

                # Solve for Letters
                # Try to keep first letter same
                val1 = get_val(char1)
                val2 = needed_sum - val1

                # If keeping first letter makes second letter invalid (not a-z), adjust
                if not (1 <= val2 <= 26):
                    # Split sum roughly in half
                    val1 = needed_sum // 2
                    val2 = needed_sum - val1
                
                # Check if mathematically possible (Sum must be between 2 and 52)
                if needed_sum < 2 or needed_sum > 52:
                    generated_word += "??"
                    possible = False
                else:
                    generated_word += get_char(val1) + get_char(val2)

            # 4. Output Result
            print("\n" + "="*30)
            if possible:
                print(f"GENERATED WORD: {generated_word}")
            else:
                print(f"PARTIAL RESULT: {generated_word}")
                print("[!] Warning: Some digits required mathematically impossible letter combinations.")
            print("="*30)

        except ValueError:
            print("\n[!] Error: Please enter valid numbers for the digits.")
        except Exception as e:
            print(f"\n[!] An unexpected error occurred: {e}")

if __name__ == "__main__":
    main()