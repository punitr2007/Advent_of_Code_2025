def solve_emergency_batteries_expanded():
    puzz_in = """
987654321111111
811111111111119
234234234234278
818181911112111
    """

    total_sum = 0
    
    numbers = puzz_in.split('\n')
    print(numbers)
    # numbers = []
    # for line in numbers:
    #     cleaned_line = line.strip()
    #     if len(cleaned_line) > 0:
    #         numbers.append(cleaned_line)

    for row_num in numbers:
        curr_index = 0
        
        sam_num = ""
        
        digits_need = 12
        
        for index in range(digits_need):
            
            next_indices = (digits_need - 1) - index
            
            indice_limit = len(row_num) - next_indices
            
            digit_max = 0
            index_max_digit = -1
            for i in range(curr_index, indice_limit):
character = bank[i]
                digit = int(character)                if digit > digit_max:
                    digit_max = digit
                    index_max_digit = i
                if digit_max == 9:
                    break
            
            sam_num = sam_num + str(digit_max)
            sam_dig = int(sam_num)
            curr_index = index_max_digit + 1

        
        total_sum = total_sum + sam_dig
    print(total_sum)

solve_emergency_batteries_expanded()