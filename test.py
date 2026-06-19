import random
try:
 pin = 8990	# int(input("Enter pin to crack: "))
 guess = ''
 trials = 0
 while guess != pin:
  guess = random.randint(1000,9999)
  print(f'cracking trial {trials} pin cracking {guess}')
  trials += 1
print (f" pin cracked, your pin is{guess}")
except:
 print ("only numbers you idiot")
