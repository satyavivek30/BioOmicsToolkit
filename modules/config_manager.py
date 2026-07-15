import yaml
from pathlib import Path


class ConfigManager:
    """
    Reads and stores the BioOmicsToolkit configuration.
    """

    def __init__(self, config_path="config/biomics.yaml"):
        self.config_path = Path(config_path)
        self.config = None

    def load(self):
        """Load YAML configuration."""

        if not self.config_path.exists():
            raise FileNotFoundError(
                f"Configuration file not found: {self.config_path}"
            )

        with open(self.config_path, "r") as file:
            self.config = yaml.safe_load(file)

        return self.config
