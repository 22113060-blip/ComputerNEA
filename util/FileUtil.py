import csv
import pickle

from pathlib import Path


class FileUtil:
    def save_pickle_file(filePath, objs: list):

        with open(filePath + ".pkl", mode='wb+') as file:
            pickle.dump(objs, file)

    def open_pickle_file(filePath, objs: list):
        try:
            with open(filePath + ".pkl", mode='rb') as file:
                objs.clear()
                objs.extend(pickle.load(file))
        except FileNotFoundError:
            print(f"No pickle file (${filePath}.pkl)")

    def import_csv_file(filePath, objs: list, obj: classmethod):
        with open(filePath + ".csv", mode='r', newline='', encoding='utf-8') as file:
            csv_reader = list(csv.reader(file))
        objs.clear()
        for row in range(len(csv_reader)):
            objs.append(obj(csv_reader[row]))

        ###
        # for i in range(len(objs)):
        #     print(objs[i].get_details())
        ###

        FileUtil.save_pickle_file(filePath, objs)
