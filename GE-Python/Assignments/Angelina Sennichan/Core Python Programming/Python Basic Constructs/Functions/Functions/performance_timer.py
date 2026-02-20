import time

def measure_time(func):
    start = time.time() # record the start time
    func() # execute the function
    end = time.time()

    duration = (end - start) * 1000 # convert to milliseconds
    print(f"Execution time: {duration} milliseconds")

measure_time(lambda: sum(range(100000)))
