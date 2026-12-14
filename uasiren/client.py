from typing import Any, Dict, List, Optional

from aiohttp import ClientSession


class Client:
    """Class to make authenticated requests."""

    BASE_PATH = "https://siren.pp.ua/api/v3"
    REQUEST_TIMEOUT = 10

    def __init__(self, session: ClientSession):
        """Initialize the client."""
        self.session = session

    async def __request(self, method: str, path: str) -> Any:
        """Make a request."""

        headers = {
            "accept": "application/json"
        }

        r = await self.session.request(
            method,
            f"{Client.BASE_PATH}/{path}",
            headers=headers,
            timeout=Client.REQUEST_TIMEOUT
        )
        r.raise_for_status()
        return await r.json()

    async def get_alerts(self, region_id: Optional[str] = None) -> List[Dict[str, Any]]:
        """Get alerts."""
        return await self.__request("GET", "alerts" if region_id is None else f"alerts/{region_id}")

    async def get_region_history(self, region_id: str) -> List[Dict[str, Any]]:
        """Get region history."""
        return await self.__request("GET", f"alerts/regionHistory?regionId={region_id}")

    async def get_date_history(self, date: str) -> List[Dict[str, Any]]:
        """Get alert history for a single date.

        Args:
            date: the date in YYYYMMDD format, e.g. "20261125". The API
                returns HTTP 400 for any other format, including ISO 8601.
        """
        return await self.__request("GET", f"alerts/dateHistory?date={date}")

    async def get_last_alert_index(self) -> Dict[str, Any]:
        """Get last alert index."""
        return await self.__request("GET", "alerts/status")

    async def get_regions(self) -> Dict[str, Any]:
        """Get regions."""
        return await self.__request("GET", "regions")
