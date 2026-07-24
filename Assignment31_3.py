import schedule
import time
import os
import datetime

def ScanDirectory(Path):

    Files = 0
    Directories = 0

    for Name in os.listdir(Path):

        FullPath = os.path.join(Path, Name)

        if os.path.isfile(FullPath):
            Files = Files + 1

        elif os.path.isdir(FullPath):
            Directories = Directories + 1

    Current = datetime.datetime.now()

    print("Directory Scanned :", Path)
    print("Total Files :", Files)
    print("Total Subdirectories :", Directories)
    print("Scan Time :", Current)
    print()

def main():

    Path = input("Enter Directory Path : ")

    schedule.every(1).minutes.do(ScanDirectory, Path)

    while True:
        schedule.run_pending()
        time.sleep(1)

if __name__ == "__main__":
    main()