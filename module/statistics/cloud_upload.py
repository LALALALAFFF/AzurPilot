"""Compatibility for legacy tasks. Never create, resume or drain upload queues."""


def permitted(config, scene):
    return False


def disabled(*args, **kwargs):
    return None


update_policy = resume_pending = queue_for = resolver_for = enqueue_record = close_all = disabled
