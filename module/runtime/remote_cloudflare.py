"""Offline compatibility for legacy remote-access status calls."""


class RemoteRegistryError(ValueError):
    code = 'FEATURE_DISABLED'


class CloudflareRemoteAccessProvider:
    _direct_server = None

    def start(self):
        return False

    def stop(self):
        return True

    def is_alive(self):
        return False

    def get_connection_state(self):
        return 'disabled'

    def create_pairing(self):
        raise RemoteRegistryError('远程配对已禁用')

    async def request(self, *args, **kwargs):
        raise RemoteRegistryError('远程访问已禁用')


cloudflare = CloudflareRemoteAccessProvider()
