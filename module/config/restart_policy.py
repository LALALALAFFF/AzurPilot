"""One opt-in for automatic game and emulator recovery, including watchdog threads."""


def auto_restart_allowed(config):
    """A disabled in-memory or saved switch vetoes a restart, even mid-task."""
    enabled = getattr(config, 'is_task_enabled', None)
    if not callable(enabled) or not enabled('Restart'):
        return False
    from module.config.watcher import ConfigWatcher
    if not isinstance(config, ConfigWatcher) or config.is_template_config:
        return True
    # Do not reload/rebind a live worker's config from its watchdog thread.
    from module.config.utils import filepath_config, read_file
    try:
        return read_file(filepath_config(config.config_name))['Restart']['Scheduler']['Enable'] is True
    except (OSError, KeyError, TypeError, ValueError):
        return False


def require_auto_restart(config):
    if not auto_restart_allowed(config):
        from module.exception import RequestHumanTakeover
        raise RequestHumanTakeover('自动重启已关闭，保留游戏和模拟器现场')
