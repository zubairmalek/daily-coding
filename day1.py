# Daily Code 1: Greeting builder
# Level 1 (Warm-up) · skill: strings
# Task: Write greet(name) that returns Hello, NAME! using the name given.



def greet(name):
    # your code goes here
    return 'Hello, ' + name + '!'
    pass

greet("Zubair")
assert greet('Zubair') == 'Hello, Zubair!'
assert greet('cloud') == 'Hello, cloud!'
assert greet('') == 'Hello, !'
assert greet('Ann') == 'Hello, Ann!'
print('All tests passed')