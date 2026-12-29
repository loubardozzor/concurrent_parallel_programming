import time
import threading
from  workers.SumSquareWorker import SumSquareWorker
from workers.SleepyWorker import SleepyWorker




def main():

    calc_start_time = time.time()
    
    current_workers = []
    for i in range(5):
        maximum_value = (i+1)*1000000
        sumSquareWorker = SumSquareWorker(n = maximum_value)
        #sumSquareWorker.join()
        current_workers.append(sumSquareWorker)

    


    for i in range(len(current_workers)):
        current_workers[i].join()

    print("calculating sum of time took", round(time.time()- calc_start_time,1))


    
    

    current_workers = []

    sleep_start_time = time.time()
    for second in range(1, 6):
        sleepyworker = SleepyWorker(seconds=second)
        sleepyworker.daemon = False
        #sleepyworker.join()
        #sleep_a_little(i)
        current_workers.append(sleepyworker)


    #for i in range(len(current_workers)):
        #current_workers[i].join()

    
    print("sleep time :", round(time.time()- sleep_start_time,1))
 

    




if __name__ == "__main__":
    main()