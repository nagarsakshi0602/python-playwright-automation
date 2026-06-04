from utils.json_reader import JsonReader


class TestDataReader:

    @staticmethod
    def get_valid_user():
        data = JsonReader.get_test_data()

        return data["valid_user"]