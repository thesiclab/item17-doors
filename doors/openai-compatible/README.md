# OpenAI-compatible API

Run `item17 doors add openai-compatible` and enter the trusted API hostname, a label for the account, and a seal name. Enter the API key only at the hidden prompt. This template uses chat completions and model listing on the provider's `/v1` API. Copy the base URL and API mode returned by `item17 doors list --json` into a client on the Item 17 host; do not put the upstream API key in that client.

There is no universal test call for compatible providers. The first real request is the test. The chat route can send model prompts and incur charges; use a narrowly scoped provider key.

free-writes: openai-compatible-chat - The operator opts into interactive model inference on this one endpoint; each request is sent without a separate approval.
