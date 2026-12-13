import asyncio
import logging
import os

import nest_asyncio
from openai import AsyncOpenAI
from pydantic import BaseModel, Field

nest_asyncio.apply()

# Set up logging configuration
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
model = "gpt-4o"

# Step 1: Define validation models


class CalendarValidation(BaseModel):
    """Check if input is a valid calendar request"""

    is_calendar_request: bool = Field(description="Whether this is a calendar request")
    confidence_score: float = Field(description="Confidence score between 0 and 1")


class SecurityCheck(BaseModel):
    """Check for prompt injection or system manipulation attempts"""

    is_safe: bool = Field(description="Whether the input appears safe")
    risk_flags: list[str] = Field(description="List of potential security concerns")

#step2 : 


