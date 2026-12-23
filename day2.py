# Daily Code 2: Even or odd
# Level 1 (Warm-up) · skill: if and the % sign
# Task: Write even_or_odd(n) that returns 'even' or 'odd'.



def even_or_odd(n):
    # your code goes here
    #Use divisible by 2 and if its equal to 0 its even, if not its odd 
    if n % 2 == 0 :
        return 'even'
    else : 
        return 'odd'
    pass


assert even_or_odd(4) == 'even'
assert even_or_odd(7) == 'odd'
assert even_or_odd(0) == 'even'
assert even_or_odd(-3) == 'odd'
assert even_or_odd(100) == 'even'
print('All tests passed')