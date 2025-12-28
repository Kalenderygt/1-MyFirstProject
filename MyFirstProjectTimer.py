import time

from timer import timer

my_time = int(input("Enter the time in seconds: "))

for x in range(0, my_time):
    print(x)
    time.sleep(1)

print("TİMES UPP!!")