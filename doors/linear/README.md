# Linear GraphQL API

Create the `linear-graphql-api` seal with a [Linear personal API key](https://linear.app/developers/graphql#personal-api-keys). Item 17 sends the key in the `Authorization` header without a `Bearer` prefix. The key's own permissions decide what the door can do: use a read-only key, or one restricted to the teams you need, to limit it.

| Row | Request | Tier | Access |
| --- | --- | --- | --- |
| `linear-graphql` | `POST /graphql` | `free` | Run GraphQL queries and any mutations the key permits. |

free-writes: linear-graphql - GraphQL reads and writes share this endpoint; the agent reads and updates tickets without a separate approval. Item 17 still holds the key. Set the row to `window` or `touch` in your copy to require approval.

The door cannot distinguish a query from a mutation. This template does not provide the Linear MCP endpoint, OAuth refresh, or GraphQL operation filters.

To check the identity, run `item17-door linear POST /graphql` with `{"query":"{ viewer { id } }"}` as the JSON body. Check the GraphQL `errors` field even on HTTP 200.
