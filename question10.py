import time

max_retries= 5
wait_time= 1
attempts= 0


while attempts< max_retries:
    print("Attempt:-",attempts+1, ", wait time:-", wait_time, "sec")
    time.sleep(wait_time)
    wait_time *=2
    attempts +=1




