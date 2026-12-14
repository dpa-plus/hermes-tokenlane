"""Tokenlane provider for Hermes Agent."""

from urllib.error import URLError
from urllib.request import Request

from hermes_cli.urllib_security import open_credentialed_url
from providers import register_provider
from providers.base import ProviderProfile


class TokenlaneProfile(ProviderProfile):
    """Leave defaults to the selected route unless the user chooses an effort."""

    def validate_setup_api_key(self, api_key, *, base_url=""):
        # The public model list also succeeds for invalid credentials.
        if not api_key or (base_url and base_url.rstrip("/") != self.base_url):
            return False
        request = Request(self.base_url + "/key", headers={"Authorization": f"Bearer {api_key}"})
        try:
            with open_credentialed_url(request, timeout=8) as response:
                return response.status == 200
        except (URLError, OSError, ValueError):
            return False

    def build_api_kwargs_extras(self, *, reasoning_config=None, **context):
        if not reasoning_config:
            return {}, {}
        if reasoning_config.get("enabled") is False:
            return {"reasoning": {"enabled": False}}, {}
        effort = reasoning_config.get("effort")
        if effort:
            return {"reasoning": {"effort": effort}}, {}
        return {}, {}


register_provider(
    TokenlaneProfile(
        name="tokenlane",
        display_name="Tokenlane",
        description="European inference for business accounts",
        signup_url="https://tokenlane.de/",
        base_url="https://api.tokenlane.de/v1",
        models_url="https://api.tokenlane.de/v1/models?endpoints=/v1/chat/completions&supported_parameters=tools",
        env_vars=("TOKENLANE_API_KEY",),
        auth_type="api_key",
        api_mode="chat_completions",
        fallback_models=(
            "deepseek/deepseek-v4.1-flash-1017",
            "z-ai/glm-5.3-flash",
            "moonshotai/kimi-k3.1-pro",
        ),
    )
)
