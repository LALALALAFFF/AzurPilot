"""Inactive compatibility surface for local-only installations."""


def start_remote_access_service(**kwargs):
    return False


def remote_access_status():
    return {'enabled': False, 'state': 'disabled', 'address': '', 'error': ''}


class RemoteAccess:
    @staticmethod
    def keep_ssh_alive():
        return iter(())

    @staticmethod
    def kill_ssh_process():
        return True

    @staticmethod
    def get_state():
        return 0

    @staticmethod
    def get_connection_state():
        return 'disabled'

    @staticmethod
    def get_entry_point():
        return None

    @staticmethod
    def get_error():
        return ''
