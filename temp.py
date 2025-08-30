#!/usr/bin/env python3

import sys

# messages:
# - ask (fuzzy name) => results (if several) or result (if unambiguous)
#   dir listing, file, dir
# - give (unsolicited)
#   dir listing, file, dir

VALID_CMDS = ["server", "ask", "give", "send"]
DEFAULT_CMD = "server"
assert DEFAULT_CMD in VALID_CMDS

VALID_CONF_KEYS = ['server']


def fail(msg, **kwargs):
    print(msg, file=sys.stderr, **kwargs)
    sys.exit(1)


if __name__ == "__main__":

    # get command
    cmd = DEFAULT_CMD
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        if cmd not in VALID_CMDS:
            fail(f"Invalid command: {cmd}")

    # read config
    config = {}
    with open("./config", "r") as f:
        for line in f.readlines():
            line = line.strip()
            if '=' not in line:
                fail(f"Invalid config line: {line}")
            kv = line.split('=')
            k = kv[0]
            v = kv[1]
            if k not in VALID_CONF_KEYS:
                fail(f"Invalid configuration key: {k}")
            config[k] = v

    # find keys
    # TODO
