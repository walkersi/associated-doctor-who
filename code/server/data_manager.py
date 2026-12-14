# manages access to the preprocessed state
# e.g. for switching between datasets at runtime after preprocessor discovers changes
# and to avoid ever calling load(...) more than once

from game.processed import Processed

class DataManager:
    __processed_state = None

    def __init__(self):
        print("[server] Generating data manager.")
        if DataManager.__processed_state == None:
            DataManager.__processed_state = Processed()

    def get_processed_state():
        return DataManager.__processed_state