"""Peer-to-peer control is unavailable in the local build."""


class PeerServer:
    def __init__(self, *args, **kwargs):
        raise RuntimeError('本地版已禁用 P2P 控制')
