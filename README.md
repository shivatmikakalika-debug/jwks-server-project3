# JWKS Server: Project 3 (CSCE 3550)

A JWKS server in Python/Flask backed by SQLite (`totally_not_my_privateKeys.db`). It includes:

- **AES-encrypted private keys.** RSA keys are stored in the `keys` table encrypted with AES-256-GCM. A random 96-bit IV (nonce) is used for every encryption and stored in front of the ciphertext. The AES key is the SHA-256 of the `NOT_MY_KEY` environment variable, and it is never stored or committed.
- **User registration.** `POST /register` generates a UUIDv4 password and stores an Argon2id hash in the `users` table. Settings: time=3, memory=64 MiB, parallelism=4, hash length=32, salt length=16.
- **Auth logging.** Every successful `POST /auth` writes the request IP, the timestamp and the user ID to `auth_logs`.
- **Rate limiting.** `POST /auth` allows 10 requests per second per IP (sliding window). Extra requests get `429 Too Many Requests` and are not logged.

## Endpoints

| Method | Path | Description |
|---|---|---|
| GET | `/.well-known/jwks.json` | Public JWKs for all unexpired keys |
| POST | `/auth` | Returns a signed RS256 JWT; `?expired` signs with an expired key |
| POST | `/register` | Body `{"username": "...", "email": "..."}` → `201 {"password": "<uuid4>"}` |

`/auth` accepts credentials as HTTP Basic auth or as a JSON body `{"username", "password"}`. As in Projects 1 and 2, authentication is mocked: a token is issued for any credentials. The password is not Argon2-verified on `/auth` because one verification takes about 130 ms, which would stop the endpoint from serving 10 requests per second.

## Running

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export NOT_MY_KEY='some-long-random-secret'   # never commit this
python main.py                                  # serves on http://localhost:8080
```

On Windows PowerShell, set the variable with `$env:NOT_MY_KEY = 'some-long-random-secret'`.

Keep `NOT_MY_KEY` the same between runs, or delete the `.db` file. Keys encrypted under one secret can't be decrypted with another.

## Tests and linting

```bash
pytest --cov=jwks_server --cov-report=term-missing
flake8 .
```

## Layout

```
main.py                  entry point (port 8080)
jwks_server/app.py       Flask routes
jwks_server/db.py        SQLite schema and queries (parameterized)
jwks_server/crypto.py    AES-GCM encryption using NOT_MY_KEY
jwks_server/ratelimit.py sliding-window rate limiter
tests/test_server.py     pytest suite
screenshots/             Gradebot and coverage screenshots
```
