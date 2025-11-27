import itertools
import queue
import time


def generate_request(counter, request_queue):
    request_id = next(counter)
    request = {"id": request_id, "created_at": time.strftime("%H:%M:%S")}
    request_queue.put(request)
    print(f"New request #{request_id} added to the queue at {request['created_at']}.")
    return request


def process_request(request_queue):
    if request_queue.empty():
        print("Queue is empty, nothing to process.")
        return None
    request = request_queue.get()
    print(f"Processing request #{request['id']}... done.")
    return request


def main():
    request_queue = queue.Queue()
    counter = itertools.count(1)
    print("Service center simulation. Requests are generated and processed automatically. Press Ctrl+C to exit.")
    try:
        while True:
            generate_request(counter, request_queue)
            process_request(request_queue)
            time.sleep(1)  # pause to simulate time between requests
    except KeyboardInterrupt:
        print("\nExit.")


if __name__ == "__main__":
    main()
