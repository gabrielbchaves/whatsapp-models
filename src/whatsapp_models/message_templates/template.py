"""Template creation request, API response and listing models.

docs:
  create: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-management#create-templates
  list: https://developers.facebook.com/docs/graph-api/reference/whats-app-business-account/message_templates/
  manage: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-management
"""

from collections.abc import Sequence
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field

from whatsapp_models.message_templates.components import TemplateComponent
from whatsapp_models.message_templates.enums import TemplateCategory, TemplateStatus


class CreateTemplateRequest(BaseModel):
    """Payload for creating a new WhatsApp message template via the API."""

    model_config = ConfigDict(validate_by_name=True, validate_by_alias=True)

    name: Annotated[
        str,
        Field(description="Template name. Only lowercase alphanumeric characters and underscores allowed."),
    ]
    language: Annotated[str, Field(description="BCP-47 language code for the template (e.g. 'pt_BR').")]
    category: Annotated[
        TemplateCategory,
        Field(description="Template category that determines pricing and policy rules."),
    ]
    components: Annotated[
        Sequence[TemplateComponent],
        Field(description="List of template components: HEADER, BODY, FOOTER, BUTTONS."),
    ] = []
    allow_category_change: Annotated[
        bool,
        Field(description="When True, Meta may re-categorize the template if the chosen category is incorrect."),
    ] = False


class TemplateResponse(BaseModel):
    """API response returned after creating or updating a template."""

    model_config = ConfigDict(validate_by_name=True, validate_by_alias=True)

    id: Annotated[str, Field(description="Unique identifier of the created or updated template.")]
    status: Annotated[TemplateStatus, Field(description="Current review status of the template.")]
    category: Annotated[TemplateCategory, Field(description="Category assigned to the template after creation.")]


class MessageTemplate(BaseModel):
    """A message template of a WABA, as the Graph API lists it."""

    model_config = ConfigDict(validate_by_name=True, validate_by_alias=True)

    id: Annotated[str, Field(description="Unique identifier of the template.")]
    name: Annotated[str, Field(description="Template name.")]
    language: Annotated[str, Field(description="BCP-47 language code of the template (e.g. 'pt_BR').")]
    status: Annotated[TemplateStatus, Field(description="Current review status of the template.")]
    category: Annotated[TemplateCategory, Field(description="Template category.")]
    components: Annotated[
        Sequence[TemplateComponent],
        Field(description="Template components: HEADER, BODY, FOOTER, BUTTONS."),
    ] = []


class TemplateCursors(BaseModel):
    """Cursors to the neighbouring pages of a template listing."""

    before: Annotated[str | None, Field(description="Cursor to the previous page.")] = None
    after: Annotated[str | None, Field(description="Cursor to the next page.")] = None


class TemplatePaging(BaseModel):
    """Pagination of a template listing."""

    cursors: Annotated[TemplateCursors, Field(description="Cursors to the neighbouring pages.")] = TemplateCursors()
    next: Annotated[str | None, Field(description="URL of the next page, absent on the last one.")] = None
    previous: Annotated[str | None, Field(description="URL of the previous page, absent on the first one.")] = None


class TemplateList(BaseModel):
    """A page of a WABA's message templates, as the Graph API lists them."""

    data: Annotated[list[MessageTemplate], Field(description="Templates in the current page.")]
    paging: Annotated[TemplatePaging | None, Field(description="Pagination, absent when the listing is empty.")] = None
