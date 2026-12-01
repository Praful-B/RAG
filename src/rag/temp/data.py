from pathlib import Path
def load_data(name):
    parent_path = Path(__file__).parent
    """Reads the data from text file and returns it as a string

    Args:
        name (String): ["bee"] -> returns bee movie script

    Returns:
        String: large text used for ingestion
    """
    
    if name == "bee":
        with open(parent_path.joinpath("bee_movie_script.txt") , "r") as file:
            return file.read()
    
