import json


class JsonReader:
    @staticmethod
    def get_test_data():
        with open("resources/testdata.json") as file:
            data = json.load(file)
        return data