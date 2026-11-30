import yaml


class ConfigReader:

    DEFAULT_CONFIG_PATH = "config.yaml"

    _instances: dict[str, "ConfigReader"] = {}

    def __new__(cls, config_path: str = DEFAULT_CONFIG_PATH):
        if config_path not in cls._instances:
            instance = super().__new__(cls)
            instance._load_config(config_path)
            cls._instances[config_path] = instance
        return cls._instances[config_path]

    def _load_config(self, config_path: str):
        with open(config_path, "r", encoding="utf-8") as file:
            self.config = yaml.safe_load(file)

    def get(self, key_path: str, default=None):
        value = self.config
        for key in key_path.split("."):
            if isinstance(value, dict) and key in value:
                value = value[key]
            else:
                return default
        return value