#!/bin/bash
cat >/dev/null
if ! make test >/tmp/factory-test.log 2>&1; then
  echo '{"followup_message":"Tests are failing (see /tmp/factory-test.log). Fix them before finishing."}'
else
  echo '{}'
fi
