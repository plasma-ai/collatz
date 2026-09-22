#!/bin/bash
# Run a command with the libmalloc debugging variables removed from its
# environment (MallocStackLogging and its relatives multiply memory and slow
# every process that inherits them), recording what was removed
# (campaign/guides/captain.md "Each launch").
# Usage: launch_clean.sh <command> [<args>...]
set -uo pipefail
REMOVED=""
for name in $(env | sed -n 's/^\(Malloc[A-Za-z]*\)=.*/\1/p'); do
    REMOVED="$REMOVED $name"
    unset "$name"
done
if [ -n "$REMOVED" ]; then
    echo "launch_clean: removed$REMOVED" >&2
else
    echo "launch_clean: no Malloc variable was set" >&2
fi
exec "$@"
