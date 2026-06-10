from utils.json_reader import JsonReader


class DataReader:
    def __init__(self, file_path):
        self.data = JsonReader.load_json(file_path)

    def get_data(self, key):
        return self.data[key]