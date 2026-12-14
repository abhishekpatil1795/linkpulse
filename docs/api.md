# Try the LinkPulse API

Start the server using the [setup guide](../README.md#run). In a second
Bash terminal with curl and jq installed, create a guest session.

```bash
api=http://localhost:8000
token=$(curl -fsS -X POST "$api/auth/demo" | jq -er '.access_token')
```

Keep this terminal open. The token identifies the owner of the link.
Let the server choose a code so that repeated runs avoid alias conflicts.

```bash
link=$(curl -fsS "$api/links" \
  -H "Authorization: Bearer $token" \
  -H 'Content-Type: application/json' \
  -d '{"target_url":"https://example.org/","expires_in_days":1}')
code=$(jq -er '.code' <<< "$link")
jq '{short_url, expires_at}' <<< "$link"
```

Check that the code is present before continuing. Send one GET request
without following the redirect. Expect a 307 response and a Location
header pointing to the destination.

```bash
curl -sS -D - -o /dev/null "$api/${code:?missing link code}"
curl -fsS -H "Authorization: Bearer $token" "$api/links/$code/stats" | jq
```

The redirect records a click. If you get a 404 from the stats endpoint,
check the code and confirm you are using the original guest token.

To remove the example link, run the following command. Success returns
204 with no response body.

```bash
curl -i -X DELETE -H "Authorization: Bearer $token" "$api/links/${code:?missing link code}"
unset token
```
