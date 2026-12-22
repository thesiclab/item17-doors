# Slack Web API

Create the `slack-web-bot` seal with a [Slack bot token](https://docs.slack.dev/authentication/tokens/). Use an app installed in the workspace you intend to access and grant only the scopes for the rows you keep. This template does not refresh tokens.

| Row | Request | Tier | Access |
| --- | --- | --- | --- |
| `slack-web-auth-test` | `POST /api/auth.test` | `free` | Verify the token and identify its workspace and bot. |
| `slack-web-conversations-info` | `GET /api/conversations.info` | `free` | Read one conversation's metadata. |
| `slack-web-conversations-list` | `GET /api/conversations.list` | `free` | List conversations visible to the bot. |
| `slack-web-chat-get-permalink` | `GET /api/chat.getPermalink` | `free` | Read the link to a message. |
| `slack-web-conversations-history` | `GET /api/conversations.history` | `free` | Read messages in a conversation. |
| `slack-web-conversations-replies` | `GET /api/conversations.replies` | `free` | Read thread replies where Slack permits the token. |
| `slack-web-chat-post` | `POST /api/chat.postMessage` | `free` | Post a message as the bot. |
| `slack-web-chat-update` | `POST /api/chat.update` | `free` | Update a message the bot can edit. |
| `slack-web-chat-delete` | `POST /api/chat.delete` | `touch` | Delete a message the bot can delete. |
| `slack-web-reactions-add` | `POST /api/reactions.add` | `free` | Add a reaction as the bot. |
| `slack-web-reactions-remove` | `POST /api/reactions.remove` | `free` | Remove a reaction added by the bot. |

free-writes: slack-web-auth-test - Slack's auth.test uses POST but only checks authentication and returns identity information.
free-writes: slack-web-chat-post - Posting as the bot is the door's normal work; Item 17 holds the token.
free-writes: slack-web-chat-update - Editing the bot's own messages is normal work.
free-writes: slack-web-reactions-add - Reactions are normal work.
free-writes: slack-web-reactions-remove - Removing the bot's own reactions is normal work.

Call `item17-door slack-web POST /api/auth.test </dev/null` and look for `"ok": true` in the response. HTTP 200 alone is not success. Reads and normal writes need no approval. Deleting a message keeps `touch`. Set any row to `window` or `touch` in your copy to require approval. Remove the write rows for a read-only door. This template does not enforce channel, topic, or message-body restrictions beyond Slack's own permissions.
