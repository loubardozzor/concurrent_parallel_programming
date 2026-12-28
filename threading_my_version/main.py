import time
import threading

def calculate_sum_square(n):
    sum_square = 0
    for i in range(n):
        sum_square += i**2
    
    print(sum_square)


def sleep_a_little(seconds):
    time.sleep(seconds)

def main():

    calc_start_time = time.time()
    
    current_threads = []
    for i in range(5):
        maximum_value = (i+1)*1000000
        t = threading.Thread(target=calculate_sum_square, args= (maximum_value,), daemon=True)
        t.start()
        #t.join()
        current_threads.append(t)

    


    for i in range(len(current_threads)):
        current_threads[i].join()

    print("calculating sum of time took", round(time.time()- calc_start_time,1))


    
    

    current_threads = []

    sleep_start_time = time.time()
    for second in range(1, 6):
        t = threading.Thread(target= sleep_a_little, args=(second,),daemon=True)
        t.start()
        #t.join()
        #sleep_a_little(i)
        current_threads.append(t)


    for i in range(len(current_threads)-2):
        current_threads[i].join()

    
    print("sleep time :", round(time.time()- sleep_start_time,1))
 

    




if __name__ == "__main__":
    main()