# Linear GraphQL API

Create the `linear-graphql-api` seal with a [Linear personal API key](https://linear.app/developers/graphql#personal-api-keys). Item 17 sends the key in the `Authorization` header without a `Bearer` prefix. Use a read-only key restricted to the teams you need if the door is for querying.

| Row | Request | Tier | Access |
| --- | --- | --- | --- |
| `linear-graphql` | `POST /graphql` | `touch` | Run GraphQL queries and any mutations the key permits. |

The door cannot distinguish a query from a mutation. Keep `touch` for keys with write permissions. This template does not provide the Linear MCP endpoint, OAuth refresh, or GraphQL operation filters.

Use a door client that can complete Item 17's `touch` approval. To check the identity, send `{"query":"{ viewer { id } }"}` as JSON. Check the GraphQL `errors` field even on HTTP 200.
