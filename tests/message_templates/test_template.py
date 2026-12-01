"""Tests for the template creation, response and listing models."""

import pytest
from pydantic import ValidationError

from whatsapp_models.message_templates.components import BodyComponent, ButtonsComponent, HeaderComponent
from whatsapp_models.message_templates.enums import TemplateCategory, TemplateStatus
from whatsapp_models.message_templates.template import (
    CreateTemplateRequest,
    MessageTemplate,
    TemplateList,
    TemplateResponse,
)


class TestCreateTemplateRequest:
    def test_minimal(self) -> None:
        """CreateTemplateRequest accepts minimal required fields."""
        req = CreateTemplateRequest(
            name="hello_world",
            language="pt_BR",
            category=TemplateCategory.UTILITY,
        )
        assert req.name == "hello_world"
        assert req.language == "pt_BR"
        assert req.category == TemplateCategory.UTILITY
        assert req.components == []

    def test_with_components(self) -> None:
        """CreateTemplateRequest stores a list of template components."""
        req = CreateTemplateRequest.model_validate(
            {
                "name": "order_confirm",
                "language": "pt_BR",
                "category": TemplateCategory.UTILITY,
                "components": [
                    {"type": "BODY", "text": "Pedido {{1}} confirmado."},
                    {"type": "FOOTER", "text": "Dúvidas? Fale conosco."},
                ],
            }
        )
        assert len(req.components) == 2

    def test_requires_name(self) -> None:
        """CreateTemplateRequest raises ValidationError when name is missing."""
        with pytest.raises(ValidationError):
            CreateTemplateRequest.model_validate({"language": "pt_BR", "category": TemplateCategory.UTILITY})

    def test_requires_language(self) -> None:
        """CreateTemplateRequest raises ValidationError when language is missing."""
        with pytest.raises(ValidationError):
            CreateTemplateRequest.model_validate({"name": "hello", "category": TemplateCategory.UTILITY})

    def test_requires_category(self) -> None:
        """CreateTemplateRequest raises ValidationError when category is missing."""
        with pytest.raises(ValidationError):
            CreateTemplateRequest.model_validate({"name": "hello", "language": "pt_BR"})

    def test_serialization(self) -> None:
        """CreateTemplateRequest serializes category as plain string."""
        req = CreateTemplateRequest(name="t", language="pt_BR", category=TemplateCategory.MARKETING)
        assert req.model_dump()["category"] == "MARKETING"


class TestTemplateResponse:
    def test_basic(self) -> None:
        """TemplateResponse parses API creation response correctly."""
        resp = TemplateResponse(id="tpl_123", status=TemplateStatus.PENDING, category=TemplateCategory.UTILITY)
        assert resp.id == "tpl_123"
        assert resp.status == TemplateStatus.PENDING

    def test_requires_id_and_status(self) -> None:
        """TemplateResponse raises ValidationError when id or status is missing."""
        with pytest.raises(ValidationError):
            TemplateResponse.model_validate({"status": TemplateStatus.APPROVED})

    def test_serializes_status_as_string(self) -> None:
        """TemplateResponse serializes status as plain string."""
        resp = TemplateResponse(id="x", status=TemplateStatus.APPROVED, category=TemplateCategory.UTILITY)
        assert resp.model_dump()["status"] == "APPROVED"


class TestTemplateList:
    def test_parses_a_listing_page(self) -> None:
        """TemplateList parses a Graph API listing page with typed components and cursors."""
        page = TemplateList.model_validate(
            {
                "data": [
                    {
                        "id": "101",
                        "name": "retomar_conversa",
                        "language": "pt_BR",
                        "status": "APPROVED",
                        "category": "UTILITY",
                        "parameter_format": "POSITIONAL",
                        "components": [
                            {"type": "HEADER", "format": "TEXT", "text": "Olá"},
                            {"type": "BODY", "text": "Oi {{1}}, {{2}}", "example": {"body_text": [["Ana", "x"]]}},
                            {"type": "BUTTONS", "buttons": [{"type": "QUICK_REPLY", "text": "Sim"}]},
                        ],
                    },
                    {
                        "id": "102",
                        "name": "oferta",
                        "language": "pt_BR",
                        "status": "PENDING_DELETION",
                        "category": "MARKETING",
                    },
                ],
                "paging": {"cursors": {"before": "abc", "after": "def"}, "next": "https://graph.example.test/next"},
            }
        )

        template = page.data[0]
        assert isinstance(template, MessageTemplate)
        assert [type(c) for c in template.components] == [HeaderComponent, BodyComponent, ButtonsComponent]
        assert page.data[1].status == TemplateStatus.PENDING_DELETION
        assert page.data[1].components == []
        assert page.paging is not None
        assert page.paging.cursors.after == "def"
        assert page.paging.previous is None

    def test_empty_listing_has_no_paging(self) -> None:
        """TemplateList accepts an empty listing, which the Graph API returns without paging."""
        page = TemplateList.model_validate({"data": []})

        assert page.data == []
        assert page.paging is None

    def test_template_requires_name(self) -> None:
        """MessageTemplate raises ValidationError when name is missing."""
        with pytest.raises(ValidationError):
            MessageTemplate.model_validate(
                {"id": "1", "language": "pt_BR", "status": "APPROVED", "category": "UTILITY"}
            )
