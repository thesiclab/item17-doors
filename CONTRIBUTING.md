# Contributing a door

1. Open an issue describing the service and the operations the door should allow. Link to the service's public API documentation.
2. Add `doors/<name>/door.json` and `doors/<name>/README.md`. Use a public HTTPS origin and the [Item 17 v2 door format](https://github.com/thesiclab/item17/blob/3a6c2bca517c57b6d0b0268795dba3ef8ed86c9a/docs/doors.md). Use exact paths where possible and name rows `<name>-<operation>`.
3. Document every row, its tier, and the seal name and type of credential to provide. Explain what provider permissions are needed and what the door cannot constrain. Use `free` for the reads and normal writes the door exists for, and `touch` for destructive actions such as deletes. Add a separate unindented `free-writes: row-id - reason` line for each `free` row with a write HTTP method, saying what it changes.
4. Remove secrets and installation-specific details. Do not include private hosts, private IP addresses, home paths, emails, account or chat IDs, or existing vault item names. The seal name is a new public label, not a credential value. If the API returns errors in a successful HTTP response, document how to check the response body.
5. Run the checks below. Open a pull request with `Closes #<issue number>` in the description.

## Local checks

With Python 3.11 or newer, run this from the root of the catalog checkout. Use the same Item 17 commit as [CI](.github/workflows/ci.yml).

```sh
git clone https://github.com/thesiclab/item17.git ../item17-parser
git -C ../item17-parser checkout --detach 3a6c2bca517c57b6d0b0268795dba3ef8ed86c9a
PYTHONPATH=../item17-parser python3 -B -m unittest discover -s tests
PYTHONPATH=../item17-parser python3 -B tools/validate.py
```

CI checks schema, the catalog layout, `free-writes:` justifications, and common signs of private data. Gitleaks scans the Git history. These checks do not contact the upstream or prove that its hostname is public or its permissions are narrow.

## Adapter doors

This path accepts declarative templates, not adapter code. If the service needs a local adapter for token refresh, signing, request inspection, or another protocol, open an issue first. An adapter needs maintainer approval and a separate review of its code and credential handling before submission.
