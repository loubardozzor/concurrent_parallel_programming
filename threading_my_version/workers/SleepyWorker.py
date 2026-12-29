import threading
import time

class SleepyWorker(threading.Thread):
    def __init__(self, seconds, **args):
        super(SleepyWorker, self).__init__(**args)
        self.seconds = seconds
        self.start()

    def _sleep_a_little(self):
        time.sleep(self.seconds)

    def run(self):
        self._sleep_a_little()