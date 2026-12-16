"""Process-wide policy for the desktop runtime, including spawned Python workers."""
import ipaddress
import os
import sys

os.environ.update(AZURPILOT_NTP_DISABLE='1', UV_OFFLINE='1', UV_PYTHON_DOWNLOADS='never', PIP_NO_INDEX='1',
                  npm_config_offline='true', npm_config_audit='false',
                  npm_config_update_notifier='false', GIT_NO_LAZY_FETCH='1',
                  NO_PROXY='*', no_proxy='*', HF_HUB_OFFLINE='1')


def _audit(event, args):
    if event in ('socket.connect', 'socket.sendto', 'socket.sendmsg'):
        address = args[-1]
        if not isinstance(address, tuple):  # Unix domain socket
            return
        host = address[0]
    elif event in ('socket.getaddrinfo', 'socket.gethostbyname', 'socket.gethostbyaddr'):
        host = args[0]
    elif event == 'subprocess.Popen':
        name = os.path.basename(os.fsdecode(args[0])).lower().removesuffix('.exe')
        if name in {'ssh', 'cloudflared', 'curl', 'wget', 'scp', 'ngrok'}:
            raise PermissionError('External transport disabled: ' + name)
        return
    else:
        return
    if isinstance(host, bytes):
        host = host.decode('ascii')
    if host in (None, '', 'localhost', 'localhost.'):
        return
    try:
        ip = ipaddress.ip_address(host)
        if ip.is_loopback or getattr(ip, 'ipv4_mapped', None) and ip.ipv4_mapped.is_loopback:
            return
    except ValueError:
        pass
    raise PermissionError('Local mode: external network disabled')


sys.addaudithook(_audit)
