"""End-to-end handshake and capability checks without starting any game task."""
import asyncio
from pathlib import Path
import sys
import unittest

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

ROOT = Path(__file__).resolve().parents[1]


class LocalStdioTests(unittest.IsolatedAsyncioTestCase):
    async def test_local_session(self):
        for control in (False, True):
            args = [str(ROOT / 'local_mcp.py')] + (['--control'] if control else [])
            params = StdioServerParameters(command=sys.executable, args=args)
            async with asyncio.timeout(40), stdio_client(params) as streams, ClientSession(*streams) as client:
                await client.initialize()
                names = {item.name for item in (await client.list_tools()).tools}
                self.assertEqual('azurpilot_run_task' in names, control)
                self.assertEqual('azurpilot_click' in names, control)
                self.assertNotIn('azurpilot_update_application', names)
                self.assertNotIn('azurpilot_adb_shell', names)
                self.assertIn('azurpilot_observe_device', names)
                self.assertFalse((await client.call_tool('azurpilot_list_instances', {})).isError)
                self.assertTrue((await client.call_tool('azurpilot_adb_shell', {})).isError)
