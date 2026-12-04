"""Zepto cart-prep agent package.

Importing this package exposes ``root_agent`` so ADK (``adk web`` / ``adk run``)
can discover the agent automatically when this directory is passed as the
agents directory.
"""

from .agent import root_agent

__all__ = ["root_agent"]
