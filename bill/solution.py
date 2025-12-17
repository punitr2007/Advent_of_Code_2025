import sys
import random

class WordNumberSystem:
    def __init__(self):
        self.records = []
        self.pair_to_digit = {}
        self.digit_to_pairs = {}
        self.ambiguities = {}
        self.prefix_word = "omcjhlboc"
        self.prefix_number = "1540"

    def learn(self, word, number):
        """
        Ingests a word-number pair to learn the mapping patterns.
        """
        self.records.append({"word": word, "number": number})
        
        # Validate prefix
        if not word.startswith(self.prefix_word):
            print(f"Warning: Word {word} does not start with expected prefix {self.prefix_word}")
            return
        if not number.startswith(self.prefix_number):
            print(f"Warning: Number {number} does not start with expected prefix {self.prefix_number}")
            return

        # Analyze suffix pairs
        # Word suffix: chars after index 9. Number suffix: digits after index 4.
        # Actually, let's look at the alignment.
        # omcjhlboc (9 chars) -> 1540 (4 digits).
        # The remaining 9 chars (pairs?) map to remaining 5 digits?
        # 9 chars is 4.5 pairs. This suggests the split is different.
        # Let's use the Pair-to-Digit logic derived from analysis:
        # The word is treated as a sequence of pairs.
        # om cj hl bo c?
        # The pattern seems to be:
        # Pairs 1-4: om->1, cj->5, hl->4, bo->0.
        # Pairs 5-9: Map to the remaining 5 digits.
        # The 5th pair is formed by the 9th char 'c' and the 10th char.
        
        pairs = [word[i:i+2] for i in range(0, len(word), 2)]
        digits = list(number)
        
        if len(pairs) != len(digits):
            # Try to handle the offset if pairs are overlapping or different
            # But based on analysis, 9 pairs -> 9 digits fits best.
            print(f"Length mismatch: {word} ({len(pairs)} pairs) vs {number} ({len(digits)} digits)")
            return

        for i, (p, d) in enumerate(zip(pairs, digits)):
            d = int(d)
            
            # Store mapping
            if p in self.pair_to_digit:
                if self.pair_to_digit[p] != d:
                    if p not in self.ambiguities:
                        self.ambiguities[p] = set()
                    self.ambiguities[p].add(self.pair_to_digit[p])
                    self.ambiguities[p].add(d)
            else:
                self.pair_to_digit[p] = d
            
            if d not in self.digit_to_pairs:
                self.digit_to_pairs[d] = set()
            self.digit_to_pairs[d].add(p)

    def add_data(self, data_list):
        for word, number in data_list:
            self.learn(word, number)

    def identify(self, input_number):
        """
        Identifies the word for a number. If exact match exists, returns it.
        Otherwise, generates a valid word using learned patterns.
        """
        input_str = str(input_number).strip()
        
        # 1. Exact Match
        for record in self.records:
            if record["number"] == input_str:
                return f"Exact Match Found: {record['word']}"
        
        # 2. Suffix Match (if input is short)
        if len(input_str) <= 3:
            matches = []
            for record in self.records:
                if record["number"].endswith(input_str):
                    matches.append(record['word'])
            if matches:
                return f"Suffix Match(es) Found: {', '.join(matches)}"
            else:
                return "No suffix match found."

        # 3. Generate Word
        # Check if we can generate the word
        if not input_str.startswith(self.prefix_number):
             # If it's a full number but wrong prefix, we can't guarantee the standard prefix word.
             # But we can try to generate purely from pairs.
             pass
        
        generated_word = self.generate_word(input_str)
        if generated_word:
            return f"Generated Word: {generated_word}"
        else:
            return "Could not generate word (missing mappings for some digits)."

    def generate_word(self, number_str):
        """
        Generates a word from a number string using learned pair mappings.
        """
        word_pairs = []
        
        # If it starts with 1540, we can enforce the standard prefix pairs if we want,
        # or just let the generator pick.
        # The standard prefix 'omcjhlboc' implies pairs: om, cj, hl, bo, c[next].
        # This 'c' overlap is tricky.
        # Let's assume the standard non-overlapping pairs model for generation.
        
        for d in number_str:
            d = int(d)
            if d in self.digit_to_pairs:
                # Pick a pair. To be robust, we could prefer pairs that fit the context (e.g. 'om' for 1 at start)
                # For now, just pick the first available one.
                # Improvements:
                # 1. If it's the 5th digit (index 4), it must start with 'c' if we want to match 'omcjhlboc'.
                #    The 5th pair corresponds to the 5th digit.
                #    In 'omcjhlboc...', the 5th pair is 'c' + char.
                #    So for the 5th digit, we should look for a pair starting with 'c'.
                
                options = list(self.digit_to_pairs[d])
                selected_pair = options[0]
                
                # Context-aware selection
                if len(word_pairs) == 4: # 5th pair
                    c_starters = [p for p in options if p.startswith('c')]
                    if c_starters:
                        selected_pair = c_starters[0]
                
                word_pairs.append(selected_pair)
            else:
                return None # Cannot map this digit
        
        return "".join(word_pairs)

    def report_limitations(self):
        print("\n--- System Limitations & Pattern Report ---")
        if self.ambiguities:
            print("Ambiguities Detected (Context-Dependent Pairs):")
            for p, values in self.ambiguities.items():
                print(f"  - Pair '{p}' maps to multiple digits: {sorted(list(values))}")
                if p == 'cn' and 6 in values and 5 in values:
                     print("    Note: 'cn' maps to 6 in '154068...' and 5 in '154056...'. This suggests a non-local dependency or data anomaly.")
        
        print("\nScalability:")
        print("  - The system can generate words for new numbers by reversing the digit-to-pair mapping.")
        print("  - Multiple words can represent the same number due to one-to-many mappings.")
        print("-------------------------------------------\n")

def main():
    system = WordNumberSystem()
    
    # Full Dataset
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
    ]
    
    print("Initializing system and learning from data...")
    system.add_data(data)
    system.report_limitations()
    
    print("System ready. Enter a number to identify or generate a word.")
    print("Type 'exit' to quit.")
    
    while True:
        try:
            user_input = input("\nInput Number: ")
            if user_input.lower() == 'exit':
                break
            
            if not user_input.isdigit():
                print("Please enter a valid numeric string.")
                continue
                
            result = system.identify(user_input)
            print(result)
                
        except KeyboardInterrupt:
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
