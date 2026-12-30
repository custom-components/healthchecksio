"""Constants for blueprint."""

from __future__ import annotations

from datetime import timedelta

from homeassistant.const import Platform

DOMAIN = "healthchecksio"
ENTRY_TITLE = "Healthchecks.io"
MIN_TIME_BETWEEN_UPDATES = timedelta(seconds=300)
PLATFORMS = [
    Platform.BINARY_SENSOR,
    Platform.SENSOR,
]

ISSUE_URL = "https://github.com/custom-components/healthchecksio/issues"
ATTRIBUTION = "Data from this is provided by healthchecks.io."

BINARY_SENSOR_DEVICE_CLASS = "connectivity"

# The possible values of "status" in the Healthchecks.io Management API v1.
CHECK_STATUSES = ["new", "started", "up", "grace", "down", "paused"]

OFFICIAL_SITE_ROOT = "https://healthchecks.io"
