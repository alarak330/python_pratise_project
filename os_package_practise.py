import os
from re import sub, search
from math import pow
from time import time
from datetime import datetime
from typing import Dict, AnyStr, Tuple


# "D:\University"

class Scanner:
    def __init__(self, base_path: AnyStr = "."):
        self.base_path = os.path.abspath(base_path)
        self.total_files: int = 0
        self.total_size: int = 0
        self.file_types: Dict[str, str] = {}
        self.largest_file: Tuple[str, int] = ("", 0)
        self.oldest_file: Tuple[str, float] = ("", float('inf'))
        self.file_error_count: int = 0

    def __scan_dir_file(self) -> None:
        """
        traversal dir, get basic_information of files in dir and
        :return:None
        """
        start_time = time()
        for file in os.listdir(self.base_path):
            curr_file_path = fix_to_path(os.path.abspath(self.base_path + '/' + file))
            stat_info = os.lstat(curr_file_path)
            try:
                if os.path.isfile(curr_file_path):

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
                    self.__scan_files_report(file, stat_info)
            except OSError:
                self.file_error_count += 1
                continue

        print("=" * 100)
        print(f"use:{round(time() - start_time, 2)} seconds")

    def __scan_files_report(self, file: str, stat_info) -> None:
        """
        generate file information which is scanning,file information include:
        f_name : filename
        file_size : file_size
        :param file: the filename which is scanning
        :param stat_info: the information about file
        :return: None
        """
        print(f"f_name:\t{file}")
        print(f"file type:{self.file_types[file]}")
        if stat_info.st_size < 1073741824:
            print(f"file size:{round(stat_info.st_size / pow(1024, 2), 2)}MB", end="\n")
        else:
            print(f"file size:{round(stat_info.st_size / pow(1024, 3), 2)}GB", end="\n")
        print(f"used time:{datetime.fromtimestamp(stat_info.st_mtime).strftime('%Y-%m-%d %H:%M')}\n")

    def __scan_sec_level_dir(self):
        """
        scan second level directory
        :return:None
        """
        start_time = time()
        for dir in os.listdir(self.base_path):
            curr_file_path = fix_to_path(os.path.abspath(self.base_path + '/' + dir))
            if os.path.isdir(curr_file_path):
                print(f"dir_name:\t{dir}")
        print(f"use:{round(time() - start_time, 2)} seconds")

    def generate_scan_report(self) -> None:
        """
        generate scan report from directory
        basic_information include:
        total files : count of total files
        total size : size of total files
        file_types : file types
        largest_file : largest size of file
        oldest_file : oldest size of file
        :return:None
        """
        self.__scan_dir_file()
        print(f"total_files:{self.total_files}")
        if self.total_size < 1073741824:
            print(f"file size:{round(self.total_size / pow(1024, 2), 2)}MB")
        else:
            print(f"file size:{round(self.total_size / pow(1024, 3), 2)}GB")
        if self.largest_file[1] < 1073741824:
            print(f"largest_file:{self.largest_file[0]} : {round(self.largest_file[1] / pow(1024, 2), 2)}MB\n")
        else:
            print(f"largest_file:{self.largest_file[0]} : {round(self.largest_file[1] / pow(1024, 3), 2)}GB\n"
                  f"oldest_file:{self.oldest_file[0]} : {datetime.fromtimestamp(self.oldest_file[1]).strftime('%Y-%m-%d %H:%M')}")
        print(f"Numbers of Error:{self.file_error_count}")
        print("=" * 100)
        self.__scan_sec_level_dir()


def fix_to_path(path: str) -> str:
    """
    make correct path
    :param path: because of path in Windows OS use '\' to split which Python using by Escape Character. So change it to '/'
    :return: corrected path
    """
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
    scan.generate_scan_report()


if __name__ == "__main__":
    main()
