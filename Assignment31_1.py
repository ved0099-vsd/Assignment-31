import schedule
import time

def Display(Message):

    print(Message)

def main():

    Message = input("Enter Message : ")
    Interval = int(input("Enter Interval in Seconds : "))

    if Interval > 0:

        schedule.every(Interval).seconds.do(Display, Message)

        while True:
            schedule.run_pending()
            time.sleep(1)

    else:
        print("Interval should be greater than zero.")

if __name__ == "__main__":
    main()