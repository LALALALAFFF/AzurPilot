"""Retired uploader. Do not open queues or touch historical records."""


class CloudService:
    def __init__(self, *args, **kwargs):
        pass

    def disabled(self, *args, **kwargs):
        return False

    enabled = scene_enabled = start = drain_once = capture = enqueue = disabled

    def close(self):
        pass
