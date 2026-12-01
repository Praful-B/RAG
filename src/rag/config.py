from pathlib import Path

# Path Variables
ROOT = Path(__file__).parent
UPLOAD = Path(__file__).parent.parent.parent.joinpath("uploads")

print(UPLOAD)