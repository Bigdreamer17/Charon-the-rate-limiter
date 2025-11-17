import time

from token_bucket import charon

bucket = charon(capacity=5, fillrate=3)


def burst_phase():
    for _ in range(20):
        print(bucket.tokens)
        print("-----------------")
        if bucket.checktoken():
            print("200 OK")
        else:
            print("429 Too Many Requests")


def sleep_phase():
    for _ in range(20):
        print(bucket.tokens)
        print("-----------------")
        if bucket.checktoken():
            print("200 OK")
        else:
            print("429 Too Many Requests")
        time.sleep(2)


def steady_phase():
    for _ in range(20):
        print(bucket.tokens)
        print("-----------------")
        if bucket.checktoken():
            print("200 OK")
        else:
            print("429 Too Many Requests")
        time.sleep(0.2)


def overload_phase():
    for _ in range(3):
        for _ in range(100):
            print(bucket.tokens)
            print("-----------------")
            if bucket.checktoken():
                print("200 OK")
            else:
                print("429 Too Many Requests")
            time.sleep(0.1)


# burst_phase()
sleep_phase()
# steady_phase()
# overload_phase()
