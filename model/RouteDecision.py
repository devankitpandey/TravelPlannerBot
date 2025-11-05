from typing import Literal

from langchain_classic.chains.router.base import Route
from pydantic import BaseModel, Field


class RouteDecision(BaseModel):
    route: Literal["direct","web_search","weather","flights","hotels"] = Field(...)
    reason: str = Field(...)