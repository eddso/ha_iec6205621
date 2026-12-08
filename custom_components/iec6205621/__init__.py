"""The iec6205621 component."""
from __future__ import annotations

from datetime import timedelta
import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import CONF_DEVICE, Platform
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryNotReady
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import DOMAIN
from .iec6205621 import IEC6205621, iecError

PLATFORMS: list[Platform] = [Platform.SENSOR]

_LOGGER = logging.getLogger(__name__)

type IEC6205621ConfigEntry = ConfigEntry[DataUpdateCoordinator[IEC6205621]]


async def async_setup_entry(hass: HomeAssistant, entry: IEC6205621ConfigEntry) -> bool:
    """Set up iec6205621 from a config entry."""
    api = IEC6205621(entry.data[CONF_DEVICE], _LOGGER)

    try:
        await hass.async_add_executor_job(api.update)
    except iecError as exception:
        raise ConfigEntryNotReady from exception

    async def async_update_data() -> IEC6205621:
        """Fetch data from the meter."""
        try:
            await hass.async_add_executor_job(api.update)
        except iecError:
            pass
        return api

    coordinator = DataUpdateCoordinator(
        hass,
        _LOGGER,
        name=DOMAIN,
        update_method=async_update_data,
        update_interval=timedelta(seconds=300),
    )

    await coordinator.async_refresh()

    entry.runtime_data = coordinator

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    return True


async def async_unload_entry(hass: HomeAssistant, entry: IEC6205621ConfigEntry) -> bool:
    """Unload a config entry."""
    return await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
