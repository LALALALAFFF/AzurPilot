"""The local build does not listen on any additional interface."""


def public_addresses():
    return []


class DirectAccessServer:
    def __init__(self, *args, **kwargs):
        raise RuntimeError('本地版已禁用远程直连')
