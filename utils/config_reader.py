import json


class ConfigReader:
    def __init__(self, env="qa"):
        self.env = env
        self.data = self._load_config()

    def _load_config(self):
        with open(f"config/{self.env}.json") as file:
            return json.load(file)

    def get_base_url(self):
        return self.data["base_url"]

    def get_browser(self):
        return self.data["browser"]

    def is_headless(self):
        return self.data["headless"]

    def get_api_base_url(self):
        return self.data["base_api_url"]