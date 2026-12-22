# Item 17 Doors

Opt-in v2 door templates for [Item 17](https://github.com/thesiclab/item17). A door limits which methods and paths a caller can use against one service. Item 17 attaches the upstream credential without handing it to the caller.

## Use a template

1. Install Item 17 with v2 door support.
2. Choose a template below. Read its README and review the allowed rows, caller list, and tiers in `door.json`. Edit a local copy if you need fewer rows or stricter tiers. The templates allow the operator session only unless you explicitly add a job audience and give that class a manifest grant.
3. Obtain the credential described in the template. Run one of the following from the catalog checkout, using Alpha Vantage as an example:

   ```sh
   trailcam item17 door add doors/alphavantage/door.json
   ```

   On a standalone installation, run `item17-native` with the configured operator login. Use the path for your installed profile:

   ```sh
   sudo /usr/local/lib/trailcam-fw/tools/item17-native door add doors/alphavantage/door.json --operator "$(id -un)"
   ```

4. Review the plan and confirm it. If the referenced seal does not exist, the installer prompts for the credential without echoing it. Do not put credentials in `door.json`.
5. Try the request in the template README. If you get a denial, check the method, path, caller, and tier. If the upstream refuses the call, check the credential and its provider permissions.

`free` needs no approval beyond the caller's grant. `window` needs an open approval window. `touch` requires an individual approval. Templates use `free` for the reads and normal writes the door exists for; Item 17 still holds the key. Raise a row to `window` or `touch` in your copy to require approval. A row controls the HTTP method and path, not the query or body. Keep provider credentials narrowly scoped.

## Templates

`catalog.json` provides the one-line descriptions shipped in Item 17's template picker.

| Template | What it allows |
| --- | --- |
| [Alpha Vantage](doors/alphavantage/) | Read market data. |
| [Anthropic](doors/anthropic/) | Run Anthropic Messages through the local provider relay. |
| [OpenAI-compatible](doors/openai-compatible/) | Run stock chat completions through the local provider relay. |
| [Linear GraphQL](doors/linear/) | Run workspace queries and mutations the key permits. |
| [Slack Web API](doors/slack-web/) | Read conversations and manage bot messages and reactions. |
| [Umami Cloud](doors/umami/) | List websites visible to an analytics API key. |

## Submit a template

Open an issue, then send a pull request with your `door.json` and its README. See [CONTRIBUTING.md](CONTRIBUTING.md) for the format and checks. Adapter code requires prior approval and a separate review.

[Apache-2.0 license](LICENSE).
