import tkinter
import time
import numbers
import random
def decay_rate():
    return random.randint(5, 10)
decay = random.randint(5, 10)
fuel = 100 
fuel = fuel - decay

print (f"You Have {fuel}")
