# Umami Cloud analytics

Create the `umami-cloud-read` seal with an [Umami Cloud API key](https://docs.umami.is/docs/cloud/api-key). Item 17 sends it as a bearer credential. This template uses Umami Cloud's public API, not a self-hosted service.

| Row | Request | Tier | Access |
| --- | --- | --- | --- |
| `umami-websites` | `GET /v1/websites` | `free` | List websites visible to the API key. Also used as the enrollment probe. |

Run `item17-door umami GET /v1/websites` to list websites. To read analytics for one site, add exact GET rows to your private copy using the site ID and the endpoints you need. Use `window` or `touch` for sensitive analytics. No write methods are allowed.
