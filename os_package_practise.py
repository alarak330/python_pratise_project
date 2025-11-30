import os
from datetime import datetime
from math import pow
from re import sub, search
from time import time
from typing import Dict, AnyStr, Tuple


# "D:\University"
class Scanner:
    total_files: int = 0
    total_size: int = 0
    file_types: Dict[str, str] = {}
    largest_file: Tuple[str, int] = ("", 0)
    oldest_file: Tuple[str, float] = ("", float('inf'))

    def __init__(self, base_path: AnyStr = "."):
        self.base_path = os.path.abspath(base_path)

    def scan_dic(self) -> None:
        """
        traversal dic, get basic_information of files in dic
        basic_information include:
        total files : count of total files
        total size : size of total files
        file_types : file types
        largest_file : largest size of file
        oldest_file : oldest size of file
        :return:None
        """
        start_time = time()
        for file in os.listdir(self.base_path):
            curr_file_path = fix_to_path(os.path.abspath(self.base_path+'/'+file))
            if os.path.isfile(curr_file_path):
                print(f"f_name:\t{file}")
                stat_info = os.lstat(curr_file_path)
                # count total files
                self.total_files += 1
                # record largest file
                if stat_info.st_size > self.largest_file[1]:
                    self.largest_file = (file, stat_info.st_size)
                # count total size
                self.total_size += stat_info.st_size
                # record oldest file
                if stat_info.st_mtime < self.oldest_file[1]:
                    self.oldest_file = (file, stat_info.st_mtime)
                # record file type
                self.file_types[file] = str(search(r"\w+$", file).group())
                print(f"file type:{self.file_types[file]}")
                print(f"file size:{round(stat_info.st_size/ pow(1024,2),2)}MB" ,end = "\n")
                print(f"used time:{datetime.fromtimestamp(stat_info.st_mtime).strftime('%Y-%m-%d %H:%M')}")

        # for file in os.listdir(self.base_path):
        #     curr_file_path= fix_to_path(os.path.abspath(self.base_path + '/' + file))
        #     if os.path.isdir(curr_file_path):
        #         print(f"d_name:\t\t{file}")
        print("=" * 100)
        print(f"use:{round(time() - start_time, 2)} seconds")
    def scan_report(self):
        self.scan_dic()
        print(f"total_files:{self.total_files}\n"
              f"total_size:\t{round(self.total_size / pow(1024,2),2)}MB\n")


def fix_to_path(path: str) -> str:
    path = sub(r"\\", "/", path)
    path = sub(r"\"", "", path)
    return path


def main():
    path = fix_to_path(input("input your directory to scan:"))
    if os.path.isdir(path):
        scan = Scanner(path)
    else:
        print("\nerror, use default path (D:/)")
        scan = Scanner("D:/")
    scan.scan_report()


if __name__ == "__main__":
    main()
