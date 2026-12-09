
import time
import numbers
import random
from PyQt6.QtWidgets import QApplication, QWidget

import sys

app = QApplication(sys.argv)

window=QWidget()
window.show()
app.exec()
def decay_rate():
    return random.randint(5, 10)

fuel = 100 

while fuel > 0:
    decay = random.randint(5, 10)
    fuel = fuel - decay
    print (f"You Have {fuel}")
    if fuel < 0:
        fuel = 0
        print(fuel)
    time.sleep(.5)



