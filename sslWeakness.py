import time
from random import randrange
# Ethan Dykes
# Example of SSL key weakness
# CVE-2008-0166: PRNG produces only 65,536 unique keys.


# time measures number of seconds passed since jan 1, 1970
start = time.time()

key = randrange(65536)

rangeGuessTime = 0
randGuessTime = 0

# predicting via brute force 0 - 65536
print("Predicting key via brute force 0-max. ")
for x in range (65536):
    if(x==key):
        rangeGuessTime = time.time()-start
        print("Key predicted!")
        print("Key was predicted by loop from 0 to max value")
        print("Key: ", key)
        print("Took ", rangeGuessTime, " seconds and ", x, " guesses.\\n")

        break

start = time.time()
# predicting vs random numbers

print("Predicting key via random brute force. ")
y = 0
while True:
    y+=1
    guess = randrange(65536)
    if(y == guess):
        randGuessTime = time.time()-start
        print("\\nKey predicted!")
        print("Key was predicted by loop guessing random values")
        print("Key: ", key)
        print("Took ", randGuessTime, " seconds and ", y, " guesses. \\n")

        break

print("Comparison for how random numbers vs a range compare in breaking the key")
print("This provides no real benefit, only exists to show how sometimes a rand breaks faster than a range")
print("Statistically this should happen <50% of times in comparison to range based breaking.")
print("But should demonstrate how sometimes a key guess can get lucky. ")
if(randGuessTime < rangeGuessTime):
    diff = randGuessTime - rangeGuessTime
    print("Random Guess was faster at ", diff, " !")
else: 
    diff = randGuessTime - rangeGuessTime
    print("Range Guess was faster at ", diff, " !")

# And from here we can throw it into another loop, demonstrating which guess type gets luckier, and showing how sometimes you can get lucky immediately. 