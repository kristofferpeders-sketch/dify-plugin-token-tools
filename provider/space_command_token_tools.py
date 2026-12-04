from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError


class SpaceCommandTokenToolsProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        # The key is optional. Validation does not call a paid endpoint, so no credit is used.
        key = (credentials.get("api_key") or "").strip()
        if key and (len(key) < 16 or any(c.isspace() for c in key)):
            raise ToolProviderCredentialValidationError("X-API-Key looks malformed.")
