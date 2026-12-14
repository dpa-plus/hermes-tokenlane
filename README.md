# Tokenlane for Hermes Agent

Use a [Tokenlane business workspace](https://tokenlane.de/) with Hermes. Create a dedicated inference key with a spending limit, then install the provider:

```sh
hermes plugins install dpa-plus/hermes-tokenlane
```

Restart Hermes, run `/model`, select Tokenlane and enter your key at the prompt. For unattended runs supply `TOKENLANE_API_KEY` through the agent's secret store. Keep keys out of project files and chat. The setup check calls `GET /v1/key` without generating tokens. If setup fails, check connectivity, the key and its quota.

## Choosing a model

Use `/model` to switch. Try `deepseek/deepseek-v4.1-flash-1017` for a pinned version or `deepseek/deepseek-v4.1-flash` to follow the current alias. The picker queries the catalog for chat models with tools. If discovery fails, Hermes can show three fallback IDs. Listing a model does not grant access. Workspace and key policies still apply when you send a request.

Use Hermes' reasoning control to request an effort. Leaving it unset uses the model default. Some models require reasoning. To restrict providers, regions or costs, set [workspace and key rules](https://tokenlane.de/docs/guides/routing-and-fallbacks) before use. The plugin never switches to a different model on its own.

## Data flow

Hermes sends your key, chat context, tool definitions and results to https://api.tokenlane.de/v1. Tokenlane routes requests according to your policies. The plugin adds no credential storage or analytics. Other Hermes tools and external services have their own data flows. Tokenlane's [tool call and JSON repair](https://tokenlane.de/docs/guides/plugins) use the gateway defaults. This plugin does not turn on web search or PII detection.

Switch providers before running `hermes plugins uninstall tokenlane`. Revoke the key in Tokenlane when no longer needed.
