# Application Security

## Controls

- Flask debug mode defaults to false.
- The application is run by Gunicorn in the container, not Flask development server.
- JSON 400, 404, 413 and 500 responses prevent internal tracebacks from reaching API users.
- The maximum request body is configurable and defaults to 65536 bytes.
- Security headers are applied to all responses.
- Failure simulation is disabled by default.
- Logs write to stdout/stderr and do not include credentials or session secrets.
- Synthetic facility data contains no personal or operational credentials.

## Headers

The application sets:

- `X-Content-Type-Options: nosniff`
- `X-Frame-Options: DENY`
- `Referrer-Policy: no-referrer`
- `Content-Security-Policy`
- `Permissions-Policy`
- Cross-origin policies outside debug mode

## Authentication

The current public portal is an operations dashboard over synthetic data and has no account system. Authentication and authorization must be added if real facilities or protected operational controls are introduced.

## CORS

No CORS middleware is enabled. Cross-origin browser access is not an intended current feature.

## Tests

Tests cover security headers, JSON errors, 413 request rejection, health behavior and controlled failure restrictions.
