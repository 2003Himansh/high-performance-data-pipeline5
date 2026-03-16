from functools import lru_cache


class CacheService:

    @lru_cache(maxsize=128)
    def get_value(self, key):

        return f"cached_value_{key}"