<p align="center">
  <a href="https://tokenlane.de/"><img src="https://raw.githubusercontent.com/dpa-plus/hermes-tokenlane/main/.github/assets/tokenlane.png" width="100%" alt="Tokenlane for Hermes Agent" /></a>
</p>

<p align="center">
  <a href="#install"><strong>Install</strong></a> &nbsp;·&nbsp; <a href="#choose-a-model"><strong>Model selection</strong></a> &nbsp;·&nbsp; <a href="#data-flow"><strong>Data flow</strong></a> &nbsp;·&nbsp; <a href="https://tokenlane.de/docs/guides/hermes-agent"><strong>Tokenlane docs</strong></a>
</p>

Use Tokenlane as a model provider in Hermes Agent. Discover chat models that support tools, then pin a specific version or follow an alias.

## Install

Install the community provider from the [Hermes plugin catalog](https://github.com/NousResearch/hermes-agent/blob/main/plugin-catalog/tokenlane.yaml).

```sh
hermes plugins install tokenlane
```

If your local catalog does not list Tokenlane yet, use `hermes plugins install dpa-plus/hermes-tokenlane` instead.

1. Create a dedicated Tokenlane inference key with a spending limit.
2. Restart Hermes, run `/model` and select **Tokenlane**. Enter the key at the credential prompt.
3. Choose an available model. Try a short request with synthetic data before connecting tools.

For unattended runs, supply `TOKENLANE_API_KEY` through the agent’s secret store. Keep keys out of project files and chat. Setup checks `GET /v1/key` without generating tokens.

## Choose a model

| Use case | Model ID |
| --- | --- |
| Pin a version for a repeatable workflow | `deepseek/deepseek-v4.1-flash-1017` |
| Follow the current version of an alias | `deepseek/deepseek-v4.1-flash` |

Switch with `/model`. Hermes can display three fallback IDs if discovery fails. Check connectivity, credentials and quota if setup fails. Workspace and key policies still apply when you send a request.

Use Hermes' reasoning control to request an effort. Leaving it unset uses the model default. Some models require reasoning. To restrict providers, regions or costs, set [workspace and key rules](https://tokenlane.de/docs/guides/routing-and-fallbacks) before use. The plugin never switches to a different model on its own.

## Data flow

Hermes sends your key, chat context, tool definitions and results to `https://api.tokenlane.de/v1`. Tokenlane routes requests according to your policies. The plugin adds no credential storage or analytics. Other Hermes tools and external services have their own data flows. Tokenlane's [tool call and JSON repair](https://tokenlane.de/docs/guides/plugins) use the gateway defaults. This plugin does not turn on web search or PII detection.

## Uninstall

Switch providers before running `hermes plugins remove tokenlane`. Revoke the key in Tokenlane when no longer needed.

---

[Tokenlane](https://tokenlane.de/) · [Integration examples](https://github.com/dpa-plus/tokenlane-examples) · [Report an issue](https://github.com/dpa-plus/hermes-tokenlane/issues)

Keep keys, prompts and customer data out of public issues.
