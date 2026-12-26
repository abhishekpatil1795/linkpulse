# Configuration Caveats

`SECRET_KEY` should be set to a private random value outside local development. Because configuration is read at import time, restart the API after changing environment variables. Set `BASE_URL` to the public proxy origin before distributing generated QR codes.
