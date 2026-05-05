import threading
import multiprocessing
import time

def thread_func(thread_id):
    print(f"Thread {thread_id} ishga tushdi")
    time.sleep(2)
    print(f"Thread {thread_id} tugadi")

def process_func(process_id):
    print(f"Process {process_id} ishga tushdi")
    time.sleep(2)
    print(f"Process {process_id} tugadi")

threads = []
for i in range(5):
    thread = threading.Thread(target=thread_func, args=(i,))
    threads.append(thread)
    thread.start()

for thread in threads:
    thread.join()

processes = []
for i in range(5):
    process = multiprocessing.Process(target=process_func, args=(i,))
    processes.append(process)
    process.start()

for process in processes:
    process.join()

def test_threading():
    start_time = time.time()
    threads = []
    for i in range(10):
        thread = threading.Thread(target=thread_func, args=(i,))
        threads.append(thread)
        thread.start()
    for thread in threads:
        thread.join()
    end_time = time.time()
    print(f"Threading: {end_time - start_time} sekund")

def test_multiprocessing():
    start_time = time.time()
    processes = []
    for i in range(10):
        process = multiprocessing.Process(target=process_func, args=(i,))
        processes.append(process)
        process.start()
    for process in processes:
        process.join()
    end_time = time.time()
    print(f"Multiprocessing: {end_time - start_time} sekund")

test_threading()
test_multiprocessing()

class MyThread(threading.Thread):
    def __init__(self, thread_id):
        super().__init__()
        self.thread_id = thread_id

    def run(self):
        print(f"Thread {self.thread_id} ishga tushdi")
        time.sleep(2)
        print(f"Thread {self.thread_id} tugadi")

class MyProcess(multiprocessing.Process):
    def __init__(self, process_id):
        super().__init__()
        self.process_id = process_id

    def run(self):
        print(f"Process {self.process_id} ishga tushdi")
        time.sleep(2)
        print(f"Process {self.process_id} tugadi")

my_threads = []
for i in range(5):
    thread = MyThread(i)
    my_threads.append(thread)
    thread.start()

for thread in my_threads:
    thread.join()

my_processes = []
for i in range(5):
    process = MyProcess(i)
    my_processes.append(process)
    process.start()

for process in my_processes:
    process.join()