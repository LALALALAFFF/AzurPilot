"""Compatibility entry points for old clients."""
from module.api.protocol import ApiError


def disabled(*args, **kwargs):
    raise ApiError('FEATURE_DISABLED', '本地版已禁用远程控制')


create_pairing = pairing_status = clients = revoke = disabled
