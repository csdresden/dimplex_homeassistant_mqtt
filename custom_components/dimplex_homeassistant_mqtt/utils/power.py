"""Experimental power register conversion and conservative energy accumulation."""
from math import isfinite

POWER_REGISTER_KEYS = frozenset(("2666i", "2667i", "2668i"))
POWER_SCALE = 0.01
MAX_SAMPLE_AGE = 300.0
MAX_INTERVAL = 120.0


def finite_number(value):
    """Reject missing, boolean and nonfinite values."""
    if isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (ValueError, TypeError, OverflowError):
        return None
    return number if isfinite(number) else None


def electrical_power(raw):
    """Return estimated electrical power in kW, or None for invalid input."""
    value = finite_number(raw)
    return value * POWER_SCALE if value is not None and value >= 0 else None


def calculate_cop(thermal_raw, electrical_raw):
    """COP is not meaningful when stopped or delivering negative heat."""
    thermal = finite_number(thermal_raw)
    electrical = finite_number(electrical_raw)
    if thermal is None or electrical is None or thermal <= 0 or electrical <= 0:
        return None
    return round(thermal / electrical, 2)


class EnergyAccumulator:
    """Left-rule integration, excluding unavailable periods and long gaps."""

    def __init__(self):
        self.total = 0.0
        self._previous_time = None
        self._previous_power = None

    def restore(self, value):
        value = finite_number(value)
        if value is not None and value >= 0:
            self.total = value

    def update(self, now, power):
        if self._previous_time is not None:
            elapsed = now - self._previous_time
            if (power is not None and self._previous_power is not None
                    and 0 < elapsed <= MAX_INTERVAL):
                self.total += self._previous_power * elapsed / 3600.0
        self._previous_time = now
        self._previous_power = power
        return self.total
