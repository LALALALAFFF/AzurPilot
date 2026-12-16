"""Item validation for legacy data. The local build has no cloud transport."""
import re


ITEM_ID = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_. -]{0,127}$')


class CloudError(Exception):
    """A response could not safely be used; durable jobs remain queued."""

    def __init__(self, message, retry_after=30):
        super().__init__(message)
        self.retry_after = min(max(float(retry_after), 1), 86400)


class PublicAPI:
    def __init__(self, *args, **kwargs):
        raise CloudError('本地版已禁用云端统计和截图上传')
