"""Command-line interface.

Usage:
    python -m app.cli set-password     Set or reset the household password
    python -m app.cli run              Run the app (dev server)
    python -m app.cli init-db          Create tables (normally automatic)
"""
import argparse
import getpass
import sys

from app import create_app
from app.auth import set_password


def main():
    parser = argparse.ArgumentParser(description="Family Meal Planner")
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("init-db", help="Create database tables")
    sub.add_parser("run", help="Run the development server")

    sub.add_parser("set-password", help="Set or reset the household password")

    args = parser.parse_args()

    app = create_app()

    if args.command == "set-password":
        password = getpass.getpass("New household password: ")
        confirm = getpass.getpass("Confirm password: ")
        if password != confirm:
            print("Passwords do not match.", file=sys.stderr)
            sys.exit(1)
        if len(password) < 8:
            print("Password must be at least 8 characters.", file=sys.stderr)
            sys.exit(1)
        set_password(password)
        print("Password set.")
        return

    if args.command == "run":
        import os
        app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5001")), debug=False)
        return

    if args.command == "init-db":
        print("Database ready.")
        return

    parser.print_help()


if __name__ == "__main__":
    main()
