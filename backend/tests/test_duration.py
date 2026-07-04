"""Tests for duration parsing utility."""

import pytest

from app.utils.duration import format_duration, parse_duration


class TestParseDuration:
    """Tests for parse_duration function."""

    def test_parse_minutes(self):
        """Parse simple minutes format."""
        assert parse_duration("25m") == 1500
        assert parse_duration("5m") == 300
        assert parse_duration("90min") == 5400

    def test_parse_hours(self):
        """Parse hours format."""
        assert parse_duration("1h") == 3600
        assert parse_duration("1.5h") == 5400
        assert parse_duration("2h") == 7200

    def test_parse_hours_and_minutes(self):
        """Parse combined hours and minutes format."""
        assert parse_duration("2h30m") == 9000
        assert parse_duration("1h15m") == 4500

    def test_parse_seconds(self):
        """Parse seconds format."""
        assert parse_duration("45s") == 45
        assert parse_duration("30s") == 30

    def test_parse_complex(self):
        """Parse complex format with hours, minutes, and seconds."""
        assert parse_duration("1h15m30s") == 4530
        assert parse_duration("2h30m45s") == 9045

    def test_parse_with_spaces(self):
        """Parse format with spaces."""
        assert parse_duration("1h 30m") == 5400
        assert parse_duration("2h 30m 15s") == 9015

    def test_parse_invalid(self):
        """Parse invalid formats return None."""
        assert parse_duration("") is None
        assert parse_duration("invalid") is None
        assert parse_duration("abc") is None
        assert parse_duration(None) is None
        assert parse_duration("0m") is None
        assert parse_duration("0h") is None

    def test_parse_whitespace(self):
        """Parse with leading/trailing whitespace."""
        assert parse_duration("  25m  ") == 1500
        assert parse_duration("\t1h\t") == 3600


class TestFormatDuration:
    """Tests for format_duration function."""

    def test_format_seconds_only(self):
        """Format seconds only."""
        assert format_duration(45) == "45s"
        assert format_duration(30) == "30s"

    def test_format_minutes_and_seconds(self):
        """Format minutes and seconds."""
        assert format_duration(90) == "1m 30s"
        assert format_duration(1500) == "25m 0s"

    def test_format_hours_minutes_seconds(self):
        """Format hours, minutes, and seconds."""
        assert format_duration(3661) == "1h 1m 1s"
        assert format_duration(4530) == "1h 15m 30s"

    def test_format_hours_only(self):
        """Format hours only."""
        assert format_duration(3600) == "1h 0s"
        assert format_duration(7200) == "2h 0s"

    def test_format_zero(self):
        """Format zero seconds."""
        assert format_duration(0) == "0s"

    def test_format_negative(self):
        """Format negative seconds returns 0s."""
        assert format_duration(-10) == "0s"
