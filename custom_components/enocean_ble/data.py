"""Custom types for integration_blueprint."""

from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.loader import Integration

    from .api import EnOceanBleApiClient
    from .coordinator import EnOceanBleDataUpdateCoordinator


type EnOceanBleConfigEntry = ConfigEntry[EnOceanBleData]


@dataclass
class EnOceanBleData:
    """Data for the EnOcean BLE integration."""

    client: EnOceanBleApiClient
    coordinator: EnOceanBleDataUpdateCoordinator
    integration: Integration
