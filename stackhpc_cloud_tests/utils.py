# Copyright (c) 2024 StackHPC Ltd.

# Licensed under the Apache License, Version 2.0 (the "License"); you may
# not use this file except in compliance with the License. You may obtain
# a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
# License for the specific language governing permissions and limitations
# under the License.

"""Helpers shared by all of the test suites.

The tests take their configuration from environment variables, so most of
these read a value the deployment has supplied.
"""

import json
import os


def str_to_bool(v):
    """Convert a boolean true/false string to a bool."""
    return v.lower() == "true"


def should_skip(test_tag):
    """Return whether tests with the given tag should be skipped.
    Tests are skipped by listing their tag in the SKIP_SCT environment
    variable, e.g. SKIP_SCT=ceph-health,ntp.
    """
    return test_tag in os.environ.get("SKIP_SCT", "")


def count_from_env(env_var):
    """Return a count from the environment, or None if it is unset.
    """
    value = os.environ.get(env_var)
    # Ansible renders a variable with no value to an empty string rather
    # than leaving it unset, so treat both the same way.
    if not value:
        return None
    return int(value)


def list_from_env(env_var):
    """Return a comma separated environment variable as a list of strings.
    """
    value = os.environ.get(env_var)
    if not value:
        return []

    items = []
    for item in value.split(","):
        item = item.strip()
        if item:
            items.append(item)
    return items


def json_from_env(env_var):
    """Return a JSON encoded environment variable as Python data.
    Returns None when unset, so callers can skip checks the deployment
    has not supplied expectations for.
    """
    value = os.environ.get(env_var)
    if not value:
        return None
    return json.loads(value)
