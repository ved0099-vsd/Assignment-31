import schedule
import time
from datetime import datetime

def CreateLog():
    filename = "MarvellousLog_" + datetime.now().strftime("%d_%m_%Y_%H_%M_%S") + ".txt"

    fobj = open(filename, "w")
    fobj.write("Log file created successfully.\n")
    fobj.write("Creation Time : " + datetime.now().strftime("%d-%m-%Y %I:%M:%S %p"))
    fobj.close()

    print(filename, "created")

def main():

    schedule.every(10).minutes.do(CreateLog)

    while True:
        schedule.run_pending()
        time.sleep(1)

        

if __name__ == "__main__":
    main()