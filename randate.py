import random
import time

def ran(start, end):
    print(f"generating random date between {start} and {end}")
    gen=random.random()
    format= '%m/%d/%Y'

    start=time.mktime(time.strptime(start, format))
    end=time.mktime(time.strptime(end, format))

    rantime= start + gen *(end-start)
    randate= time.strftime(format, time.localtime(rantime))
    return randate
print("Random date = " ,ran('1/2/2205', '2/4/2276'))