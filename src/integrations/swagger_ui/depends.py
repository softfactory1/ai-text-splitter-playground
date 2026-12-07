from typing import Annotated

from fastapi import Depends, Header

from src.integrations.swagger_ui.settings import Settings


def _get_tab_id(tab_id: Annotated[str, Header(include_in_schema=False, alias=Settings.TAB_ID_HEADER)]) -> str:
    return tab_id


TAB_ID_DEPENDENCY = Annotated[str, Depends(_get_tab_id)]
