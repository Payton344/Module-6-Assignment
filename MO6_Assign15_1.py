#  Payton Sales
#  4 / 24 / 2026
#  SDEV220
#  Module 6 Programming Assignment - Section 15.1
#
#  15.1 Use multiprocessing to create three separate processes. 
#  Make each one wait a random number of seconds between zero and one, 
#  print the current time, and then exit.

import multiprocessing
import os
import random
import time

# Function for each process
def sleeper():

    # Generate random number (0/1)
    wait = random.uniform(0, 1)

    # Pause per the random roll
    time.sleep(wait)

    # Print time
    print(time.ctime())

if __name__ == "__main__":

    # Initiate 3 separate processes for sleeper() 
    process1 = multiprocessing.Process(target=sleeper)
    process2 = multiprocessing.Process(target=sleeper)
    process3 = multiprocessing.Process(target=sleeper)

    # Start each process
    process1.start()
    process2.start()
    process3.start()

    # Process end checkpoint > program exit
    process1.join()
    process2.join()
    process3.join()

