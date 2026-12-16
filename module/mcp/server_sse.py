"""Retired control endpoint. Do not open a listener, even when run separately."""


async def app(scope, receive, send):
    if scope['type'] == 'http':
        await send({'type': 'http.response.start', 'status': 410, 'headers': []})
        await send({'type': 'http.response.body', 'body': b'MCP disabled'})
    elif scope['type'] == 'websocket':
        await send({'type': 'websocket.close', 'code': 1008})
    elif scope['type'] == 'lifespan':
        await receive()
        await send({'type': 'lifespan.startup.failed', 'message': 'MCP disabled'})


def create_app(*args, **kwargs):
    return app


if __name__ == '__main__':
    raise SystemExit('本地版已禁用 MCP 远程控制')
