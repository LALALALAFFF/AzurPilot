"""Disabled legacy service. Existing local files are left untouched."""
from module.api.protocol import ApiError


class StockExchangeService:
    def __init__(self, configs):
        self.configs = configs

    def start(self):
        return False

    def close(self):
        pass

    def disabled(self, *args, **kwargs):
        raise ApiError('FEATURE_DISABLED', '本地版已禁用模拟炒股')

    register = status = rebuild = sync_once = disabled
