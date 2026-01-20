s1 = "listen"
s2 = "silent"
if sorted(s1) == sorted(s2):
    print("They are Anagrams")
s = "Hello World"
print(s[0])   
print(s[-1])  
s = "Hello"
# print(s.upper())      
# print(s.lower())      
# print(s.swapcase())   
def manual_toggle(s):
    result = ""
    for char in s:
        if 'a' <= char <= 'z':
            result += chr(ord(char) - 32)   #Lowercase to Uppercase conversion As A = 65 , a = 97
        elif 'A' <= char <= 'Z':
            result += chr(ord(char) + 32)   #Uppercase to Lowercase conversion
        else:
            result += char
    return result
    s = "  Hello   World  "
s = "  Hello   World  "
v_count = 0
c_count = 0
l_count = 0

for i in range(len(s)):
    ascii_val = ord(s[i])
    if (65 <= ascii_val <= 90) or (97 <= ascii_val <= 122):
        l_count += 1  
        if (ascii_val == 65 or ascii_val == 69 or ascii_val == 73 or 
            ascii_val == 79 or ascii_val == 85 or ascii_val == 97 or 
            ascii_val == 101 or ascii_val == 105 or ascii_val == 111 or 
            ascii_val == 117):
            v_count += 1
        else:
            c_count += 1

print(f"Vowels: {v_count}, Consonants: {c_count}, Letters: {l_count}")

s = "Python3"
is_valid = True

for char in s:
    ascii_val = ord(char)
    if not ((65 <= ascii_val <= 90) or (97 <= ascii_val <= 122) or (48 <= ascii_val <= 57)):
        is_valid = False
        break

if is_valid:
    print("String is valid")
else:
    print("String is invalid")
def main():
    A = "python"
    B = [None] * len(A)    
    i = 0
    while i < len(A):
        i += 1
    i = i - 1
    j = 0
    while i >= 0:
        B[j] = A[i]
        i -= 1
        j += 1
    result = "".join(B)
    print(result)

main()

# s_list = list("Python")
# left, right = 0, len(s_list) - 1

# while left < right:
#     s_list[left], s_list[right] = s_list[right], s_list[left]
#     left += 1
#     right -= 1

# print("".join(s_list))

# def main():
#     A = list("liril") 
#     j = len(A) - 1     
#     i = 0
#     for i in range(len(A)):
#         c = "".join(i)
#     # for(i=0; i<j; i++, j--)
#     while i < j:
#         t = A[i]
#         A[i] = A[j]
#         A[j] = t
#         i += 1
#         j -= 1
#     if A == c:
#         print(f"{A} is an palindrome.")
#     print("".join(A))
#     print(c)
    

if __name__ == "__main__":
    main()

def main():
    A = "Painter"
    B = "Painting"
    i = 0
    j = 0

    while i < len(A) and j < len(B):
        if A[i] != B[j]:
            break
        i += 1
        j += 1

    val_A = ord(A[i]) if i < len(A) else 0
    val_B = ord(B[j]) if j < len(B) else 0

    if val_A == val_B:
        print("equal")
    elif val_A < val_B:
        print("smaller")
    else:
        print("greater")

if __name__ == "__main__":
    main()

def main():
    A = "finding"
    H = [0] * 26  #Create an array of 26 zeros

    for char in A:      
        H[ord(char) - 97] += 1  #ord(char) - 97 is the index of the character in the array

    for i in range(26):
        if H[i] > 1: 
            print(chr(i + 97)) #chr(i + 97) is the character at the index i
            print(H[i])

if __name__ == "__main__":    
    main()
def main():
    A = "finding"
    H = 0  # Variable acting as the bitwise hash table (00000000000000000000000000)
    x = 0 # Variable acting as the bitmask (00000000000000000000000000)

    for char in A:
        x = 1 # Set x to 1 to start with a single bit set
        shift_amount = ord(char) - 97
        x = x << shift_amount
        if (x & H) > 0:
            print(f"{char} is Duplicate")
        else:
            H = x | H # Set the bit at that position to 1
            
if __name__ == "__main__":
    main()

def main():
    A = "decimal"
    B = "medical"
    H = [0] * 26

    for char in A:
        H[ord(char) - 97] += 1 #ord(char) - 97 is the index of the character in the array

    flag = 0 # Flag to check if the strings are anagrams
    for char in B:
        H[ord(char) - 97] -= 1
        if H[ord(char) - 97] < 0: # If the character is not in the string, the value will be negative
            print("not Anagram")
            flag = 1 # Set the flag to 1 to indicate that the strings are not anagrams
            break
    
    if flag == 0: # If the flag is 0, the strings are anagrams
        print("Anagram")

if __name__ == "__main__":
    main()

def perm(S, k, A, Res):
    if k == len(S): # If the index is equal to the length of the string, print the result
        print("".join(Res)) # Print the result
    else:
        for i in range(len(S)):
            if A[i] == 0:
                Res[k] = S[i]    #store the character at the index i in the result array
                A[i] = 1        #set the character at the index i in the array A to 1 to indicate that it has been used
                perm(S, k + 1, A, Res) #recursive call to the function with the next index
                A[i] = 0 #set the character at the index i in the array A to 0 to indicate that it has not been used
# permutation using backtracking and brute force method
def main():
    S = "ABC"
    n = len(S)
    A = [0] * n # Array to keep track of the characters that have been used , here it is empty array of size n with each element set to 0
    Res = [""] * n # Array to store the result
    perm(S, 0, A, Res) #call the function with the initial index 0, the array A, and the result array Res

if __name__ == "__main__":
    main()
# swapping method for permutation
def perm(s, l, h): #s is the string of array, l is the starting index, h is the ending index of the string, l is 0 and h is 2 for the string "ABC" and h is n-1 for any string of
    if l == h: # If the starting index is equal to the ending index, print the result
        print("".join(s))
    else:
        for i in range(l, h + 1): #loop through the string from the starting index to the ending index
            s[l], s[i] = s[i], s[l] #swap the characters at the starting index and the current index
            perm(s, l + 1, h)        #recursive call to the function with the next index
            s[l], s[i] = s[i], s[l] #swap the characters at the starting index and the current index back to the original position

def main():
    s_str = "ABC"
    n = len(s_str)
    s = list[str](s_str) 
    perm(s, 0, n - 1) #call the function with the initial index 0, the string s, and the ending index n-1

if __name__ == "__main__":
    main()