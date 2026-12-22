# Anthropic Messages API

Run `item17 doors add anthropic` and enter an account label and seal name. Enter the Anthropic API key only at the hidden prompt. Item 17 verifies the connection by listing models once. Use the base URL and `anthropic_messages` API mode reported by `item17 doors list --json` in a client on the same host. Keep the upstream key out of client configuration.

free-writes: anthropic-messages - The operator opts into interactive model inference on this one endpoint; requests may incur provider charges.
free-writes: anthropic-count - This endpoint only counts prompt tokens; it does not generate a response or change provider resources.
