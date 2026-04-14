"""Класс для работы с информацией о самолете."""

from typing import Dict, Any, List


class Aeroplane:
    """Класс самолета."""

    __slots__ = ("_icao24", "_callsign", "_country", "_altitude", "_velocity")

    def __init__(
        self,
        icao24: str,
        callsign: str,
        country: str,
        altitude: float,
        velocity: float,
    ) -> None:
        self._icao24 = icao24 or "Неизвестно"
        self._callsign = callsign or "Неизвестно"
        self._country = country or "Неизвестно"
        self._altitude = max(0.0, altitude or 0.0)
        self._velocity = max(0.0, velocity or 0.0)

    @property
    def icao24(self) -> str:
        return self._icao24

    @property
    def callsign(self) -> str:
        return self._callsign

    @property
    def country(self) -> str:
        return self._country

    @property
    def altitude(self) -> float:
        return self._altitude

    @property
    def velocity(self) -> float:
        return self._velocity

    def __str__(self) -> str:
        return f"✈️ {self._callsign} | {self._country} | {self._altitude:.0f} м | {self._velocity:.1f} м/с"

    def __lt__(self, other: 'Aeroplane') -> bool:
        return self._altitude < other._altitude

    def __gt__(self, other: 'Aeroplane') -> bool:
        return self._altitude > other._altitude

    def to_dict(self) -> Dict[str, Any]:
        return {
            "icao24": self._icao24,
            "callsign": self._callsign,
            "country": self._country,
            "altitude": self._altitude,
            "velocity": self._velocity,
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Aeroplane':
        return cls(
            icao24=data.get("icao24", ""),
            callsign=data.get("callsign", ""),
            country=data.get("country", ""),
            altitude=data.get("altitude", 0),
            velocity=data.get("velocity", 0),
        )

    @classmethod
    def from_api_data(cls, api_data: List) -> List['Aeroplane']:
        """Преобразование данных из API в список объектов."""
        aeroplanes = []
        for item in api_data[:50]:
            plane = cls(
                icao24=item[0],
                callsign=item[1] or "Неизвестно",
                country=item[2],
                altitude=item[7] or 0,
                velocity=item[9] or 0,
            )
            aeroplanes.append(plane)
        return aeroplanes
