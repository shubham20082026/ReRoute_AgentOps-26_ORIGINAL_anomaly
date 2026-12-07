"""Print only a password hash for environment variables or hosted Secrets."""
import sys
from getpass import getpass
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from reroute.auth import password_hash
if __name__ == '__main__':
    password = getpass('Choose a dispatcher password (12+ characters): ')
    if password != getpass('Confirm password: '):
        raise SystemExit('Passwords did not match.')
    print('REROUTE_LOGIN_HASH = "'+password_hash(password)+'"')
