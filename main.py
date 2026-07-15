from modules.config_manager import ConfigManager

config = ConfigManager()
setting  = config.load()

print("Project: ", setting["project"]["name"])
print("Version: ", setting["project"]["version"])
print("Organism: ", setting["organism"]["species"])
