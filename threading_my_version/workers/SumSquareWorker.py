import threading

class SumSquareWorker(threading.Thread):
    def __init__(self, n, **args):
        self.n = n
        super(SumSquareWorker, self).__init__(**args)
        self.start()
    def _calculate_sum_square(self):
        sum_square = 0
        for i in range(self.n):
            sum_square += i**2
    
        print(sum_square)
    
    def run(self):
        self._calculate_sum_square()