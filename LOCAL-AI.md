# AzurPilot 本机 AI 控制

本机版通过 MCP 标准输入输出连接。由支持 MCP 的客户端启动子进程，无需开放网络端口、输入云端密钥或连接第三方更新服务。核心不会自行调用模型。客户端如使用在线模型，交给客户端的画面、日志和配置可能随请求发给模型服务。

## 启动方式

先退出使用同一份核心的 WebUI 和脚本进程。独立 MCP 与 WebUI 使用同一份进程登记，不能同时管理这份核心。无需退出模拟器。

将下面三项填写到 MCP 客户端的本地进程设置。

| 项目 | 本机设置 |
| --- | --- |
| 程序 | 核心目录下的 .venv/bin/python，Windows 用 .venv/Scripts/python.exe |
| 第一个参数 | 核心目录下 local_mcp.py 的绝对路径 |
| 可选第二个参数 | --control |

不带第二个参数时只允许查询和观察。加入 --control 后，可编辑脚本设置、调度任务、启停实例和操作游戏。两种模式都不会开放任意 ADB 命令、应用更新、ADB 或模拟器重启工具。不要将此接口暴露给不受信任的客户端。

## 操作顺序

1. 用 azurpilot_list_instances 查找实例，再用 azurpilot_get_context 核对运行状态。
2. 执行现成脚本时，用 azurpilot_run_task 指定实例和任务。活动图 1、2、3 分别为 Event、Event2、Event3。排队成功后，通过上下文和日志核对实际执行结果。任务可能被设为启用并立即调度。
3. 手动点击时，先确认调度器已停止，再用 azurpilot_acquire_device_control 取得 lease_id。用 azurpilot_observe_device 获取实时画面和 frame_id，再调用 azurpilot_click 或 azurpilot_swipe。画面变化后重新获取。操作结束用 azurpilot_release_device_control 释放控制权。
4. 在同一连接中完成以上操作。断开会话将清理该服务管理的任务进程。需要长时间运行时保持客户端连接。

普通启动器仍使用本机 WebUI，不会自动启用 AI。上游的 EasyTier、远程画面串流和 HTTP MCP 均未接入。
