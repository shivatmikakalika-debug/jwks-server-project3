"""Entry point: run the JWKS server on http://localhost:8080."""

from jwks_server.app import create_app

if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=8080, threaded=True)
