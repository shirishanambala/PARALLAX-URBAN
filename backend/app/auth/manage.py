"""Account management command line.

Run from the backend folder (with the virtual environment active):

    python -m app.auth.manage init
    python -m app.auth.manage bootstrap          # creates the four manager accounts
    python -m app.auth.manage list
    python -m app.auth.manage create --manager-id TRAFFIC-02 --role traffic_manager --display-name "Traffic Manager 2"
    python -m app.auth.manage reset-password --manager-id FLOOD-01
    python -m app.auth.manage disable --manager-id FLOOD-01

Passwords are never stored in plain text and are never written to a file. `bootstrap`
prints freshly generated passwords ONCE to the terminal.
"""

from __future__ import annotations

import argparse
import getpass
import sys
from datetime import datetime, timezone

from ..core import security
from ..core.config import get_settings
from .service import AuthService

DEFAULT_ACCOUNTS = [
    ("WEATHER-01", "weather_manager", "Weather Manager"),
    ("FLOOD-01", "flood_manager", "Flood Manager"),
    ("TRAFFIC-01", "traffic_manager", "Traffic Manager"),
    ("PARKING-01", "parking_manager", "Parking Manager"),
]


def _service() -> AuthService:
    settings = get_settings()
    return AuthService(settings.db_path, settings)


def _prompt_password(label: str) -> str:
    while True:
        first = getpass.getpass(f"New password for {label}: ")
        if first != getpass.getpass("Repeat password: "):
            print("Passwords do not match. Try again.")
            continue
        problems = security.password_policy_errors(first, label)
        if problems:
            print("  " + " ".join(problems))
            continue
        return first


def cmd_init(args) -> int:
    service = _service()
    print(f"Database ready at: {service.db_path}")
    return 0


def cmd_bootstrap(args) -> int:
    service = _service()
    existing = {m["manager_id"].lower() for m in service.list_managers()}
    created = []
    for manager_id, role, display in DEFAULT_ACCOUNTS:
        if manager_id.lower() in existing:
            print(f"  skipped {manager_id} (already exists)")
            continue
        password = _prompt_password(manager_id) if args.prompt else security.generate_password()
        service.create_manager(manager_id, role, display, password)
        created.append((manager_id, role, password))
    if created:
        print("\nINITIAL CREDENTIALS - shown once, store them in a password manager:\n")
        print(f"  {'Manager ID':<12} {'Role':<17} Password")
        for manager_id, role, password in created:
            print(f"  {manager_id:<12} {role:<17} {password if not args.prompt else '(the one you entered)'}")
        print("\nUse 'python -m app.auth.manage reset-password --manager-id <ID>' to change a password later.")
    else:
        print("All default accounts already exist. Nothing to create.")
    return 0


def cmd_create(args) -> int:
    service = _service()
    password = _prompt_password(args.manager_id)
    service.create_manager(args.manager_id, args.role, args.display_name or args.manager_id, password)
    print(f"Created {args.manager_id} ({args.role}).")
    return 0


def cmd_reset(args) -> int:
    service = _service()
    password = _prompt_password(args.manager_id) if not args.generate else security.generate_password()
    service.reset_password(args.manager_id, password)
    print(f"Password reset for {args.manager_id}; existing sessions were ended.")
    if args.generate:
        print(f"New password (shown once): {password}")
    return 0


def cmd_list(args) -> int:
    service = _service()
    rows = service.list_managers()
    if not rows:
        print("No managers yet. Run: python -m app.auth.manage bootstrap")
        return 0
    print(f"{'Manager ID':<14}{'Role':<18}{'Active':<8}Last login (UTC)")
    for m in rows:
        last = (datetime.fromtimestamp(m["last_login_at"], tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
                if m["last_login_at"] else "never")
        print(f"{m['manager_id']:<14}{m['role']:<18}{'yes' if m['is_active'] else 'no':<8}{last}")
    return 0


def cmd_set_active(active: bool):
    def run(args) -> int:
        _service().set_active(args.manager_id, active)
        print(f"{args.manager_id} {'enabled' if active else 'disabled'}.")
        return 0
    return run


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="python -m app.auth.manage", description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("init", help="create the database").set_defaults(func=cmd_init)
    p = sub.add_parser("bootstrap", help="create the four default manager accounts")
    p.add_argument("--prompt", action="store_true", help="type passwords yourself instead of generating them")
    p.set_defaults(func=cmd_bootstrap)
    p = sub.add_parser("create", help="create one manager account")
    p.add_argument("--manager-id", required=True)
    p.add_argument("--role", required=True, choices=[r for _, r, _ in DEFAULT_ACCOUNTS])
    p.add_argument("--display-name")
    p.set_defaults(func=cmd_create)
    p = sub.add_parser("reset-password", help="set a new password and end the account's sessions")
    p.add_argument("--manager-id", required=True)
    p.add_argument("--generate", action="store_true", help="generate a random password and print it once")
    p.set_defaults(func=cmd_reset)
    sub.add_parser("list", help="list manager accounts").set_defaults(func=cmd_list)
    for name, flag in (("disable", False), ("enable", True)):
        p = sub.add_parser(name, help=f"{name} a manager account")
        p.add_argument("--manager-id", required=True)
        p.set_defaults(func=cmd_set_active(flag))
    args = parser.parse_args(argv)
    try:
        return args.func(args)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
