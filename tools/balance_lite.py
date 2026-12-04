from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from tools._client import call_route

URL = "https://bal-check.restockalarm.workers.dev/v1/balance-lite"


class BalanceLiteTool(Tool):
    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage, None, None]:
        key = (self.runtime.credentials or {}).get("api_key") if self.runtime else None
        yield self.create_json_message(call_route(URL, tool_parameters.get("address", ""), key))
