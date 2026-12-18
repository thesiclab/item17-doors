# Slack Web API

Create the `slack-web-bot` seal with a [Slack bot token](https://docs.slack.dev/authentication/tokens/). Use an app installed in the workspace you intend to access and grant only the scopes for the rows you keep. This template does not refresh tokens.

| Row | Request | Tier | Access |
| --- | --- | --- | --- |
| `slack-web-auth-test` | `POST /api/auth.test` | `free` | Verify the token and identify its workspace and bot. |
| `slack-web-conversations-info` | `GET /api/conversations.info` | `free` | Read one conversation's metadata. |
| `slack-web-conversations-list` | `GET /api/conversations.list` | `free` | List conversations visible to the bot. |
| `slack-web-chat-get-permalink` | `GET /api/chat.getPermalink` | `free` | Read the link to a message. |
| `slack-web-conversations-history` | `GET /api/conversations.history` | `window` | Read messages in a conversation. |
| `slack-web-conversations-replies` | `GET /api/conversations.replies` | `window` | Read thread replies where Slack permits the token. |
| `slack-web-chat-post` | `POST /api/chat.postMessage` | `window` | Post a message as the bot. |
| `slack-web-chat-update` | `POST /api/chat.update` | `window` | Update a message the bot can edit. |
| `slack-web-chat-delete` | `POST /api/chat.delete` | `touch` | Delete a message the bot can delete. |
| `slack-web-reactions-add` | `POST /api/reactions.add` | `window` | Add a reaction as the bot. |
| `slack-web-reactions-remove` | `POST /api/reactions.remove` | `window` | Remove a reaction added by the bot. |

free-writes: slack-web-auth-test - Slack's auth.test uses POST but only checks authentication and returns identity information.

Call `item17-door slack-web POST /api/auth.test </dev/null` and look for `"ok": true` in the response. HTTP 200 alone is not success. Use `touch` for any action you want approved individually. Remove the write rows for a read-only door. This template does not enforce channel, topic, or message-body restrictions beyond Slack's own permissions.
