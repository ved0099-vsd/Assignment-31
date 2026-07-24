import os
import schedule
import time
from datetime import datetime

def CountFiles(dirname):

    count = 0

    for name in os.listdir(dirname):
        if os.path.isfile(os.path.join(dirname, name)):
            count += 1

    fobj = open("DirectoryCountLog.txt", "a")

    fobj.write("Directory : " + dirname + "\n")
    fobj.write("Number of Files : " + str(count) + "\n")
    fobj.write("Date and Time : " + datetime.now().strftime("%d-%m-%Y %I:%M:%S %p") + "\n")
    fobj.write("----------------------------------\n")

    fobj.close()

    print("Log Updated")

def main():

    dirname = input("Enter directory name : ")

    schedule.every(5).minutes.do(CountFiles, dirname)

    while True:
        schedule.run_pending()
        time.sleep(1)

        

if __name__ == "__main__":
    main()