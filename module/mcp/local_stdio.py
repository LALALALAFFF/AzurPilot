"""Local parent/child MCP transport. No HTTP listener or remote tunnel."""
from contextvars import ContextVar
from types import SimpleNamespace

from module.mcp.tools import Tools

READ = frozenset('''list_instances get_context search_config get_config get_logs diagnose
get_statistics get_resource_flows get_statistics_schema observe_device get_operation'''.split())
CONTROL = frozenset('''patch_config set_task_schedule run_task acquire_device_control release_device_control
click swipe long_press input_text press_key start_instance stop_instance restart_instance'''.split())
active_tools = ContextVar('active_tools')
control_enabled = ContextVar('control_enabled', default=False)


def allowed(name):
    names = READ | CONTROL if control_enabled.get() else READ
    return name.startswith('azurpilot_') and name.removeprefix("azurpilot_") in names


async def list_tools():
    return [item for item in active_tools.get().definitions() if allowed(item.name)]


async def call_tool(name, arguments):
    tools = active_tools.get()
    if not allowed(name):
        return tools.error_result(tools.error_payload('UNKNOWN_TOOL', '此工具未在当前本地会话中启用'))
    return await tools.call(name, arguments)


async def serve(output, control=False):
    import anyio
    from mcp.server import Server
    from mcp.server.stdio import stdio_server
    from module.mcp.lifecycle import lifespan

    tools = Tools()
    app = SimpleNamespace(state=SimpleNamespace(tools=tools))
    server = Server('AzurPilot-local')
    server.list_tools()(list_tools)
    server.call_tool(validate_input=False)(call_tool)
    token = active_tools.set(tools)
    permission = control_enabled.set(control)
    try:
        async with lifespan(app), stdio_server(stdout=anyio.wrap_file(output)) as (reader, writer):
            await server.run(reader, writer, server.create_initialization_options())
    finally:
        control_enabled.reset(permission)
        active_tools.reset(token)
