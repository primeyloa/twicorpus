from importlib import resources
from functools import lru_cache

class CorpusReader:
    def __init__(self, filename: str):
        self._filename = filename

    @lru_cache(maxsize=None)
    def raw(self) -> str:
        with resources.files("twicorpus.data").joinpath(self._filename).open(
            "r", encoding="utf-8"
        ) as f:
            return f.read()

    def words(self) -> list[str]:
        return self.raw().splitlines()

    def __len__(self):
        return len(self.words())