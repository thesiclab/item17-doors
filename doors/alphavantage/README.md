# Alpha Vantage market data

Create the `alphavantage-market-data` seal with an [Alpha Vantage API key](https://www.alphavantage.co/support/#api-key). Item 17 adds it as the `apikey` query parameter. Do not include that parameter in your request.

| Row | Request | Tier | Access |
| --- | --- | --- | --- |
| `alphavantage-query` | `GET /query` | `free` | Request market data available to the key. |

For a sample quote, run `item17-door alphavantage GET '/query?function=GLOBAL_QUOTE&symbol=IBM'`.

The row does not restrict `function` or `symbol`. Use `window` if requests should only run during an approved window. A function or symbol allowlist requires an adapter. An HTTP 200 alone does not prove a quote was returned. Check the JSON body for quota or entitlement messages.
