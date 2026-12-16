"""本地启动器通知。保留旧任务调用接口，但不加载外部推送提供商。"""


def handle_notify(_config=None, **kwargs) -> bool:
    return False


def notify_webui(instance: str, title: str, content: str, **kwargs) -> bool:
    """推送通知到 WebUI 本地端口，供启动器接收。

    向本地 WebUI 服务发送 HTTP POST 请求，传递实例名、标题和内容。
    默认端口为 25548，可通过配置自定义。

    Args:
        instance (str): 触发通知的实例名称。
        title (str): 通知标题。
        content (str): 通知正文内容。
        **kwargs: 其他附加字段，合并到请求体中。

    Returns:
        bool: 推送成功返回 True，失败返回 False。
    """
    import requests
    try:
        from module.runtime.setting import State
        port = int(State.deploy_config.WebuiPort) or 25548
    except Exception:
        port = 25548
    try:
        payload = {"instance": instance, "title": title, "content": content}
        # IPC 的通知协议只接收这三个字段；第三方推送参数不进入本机通道。
        response = requests.post(
            f"http://127.0.0.1:{port}/api/v2/internal/notifications",
            json=payload,
            timeout=2,
        )
        return response.ok
    except Exception:
        return False
