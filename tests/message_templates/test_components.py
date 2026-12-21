"""Tests for template component models and their discriminated union."""

import pytest
from pydantic import TypeAdapter, ValidationError

from whatsapp_models.message_templates.components import (
    BodyComponent,
    BoletoPaymentSetting,
    ButtonsComponent,
    FooterComponent,
    HeaderComponent,
    OffsiteCardPayPaymentSetting,
    PaymentRequestButton,
    PixPaymentSetting,
    QuickReplyButton,
    TemplateComponent,
    UrlButton,
)
from whatsapp_models.message_templates.enums import HeaderFormat


class TestHeaderComponent:
    def test_text_header(self) -> None:
        """HeaderComponent accepts TEXT format with a text field."""
        comp = HeaderComponent(format=HeaderFormat.TEXT, text="Olá {{1}}!")
        assert comp.type == "HEADER"
        assert comp.format == HeaderFormat.TEXT
        assert comp.text == "Olá {{1}}!"

    def test_image_header(self) -> None:
        """HeaderComponent accepts IMAGE format with an example."""
        comp = HeaderComponent(
            format=HeaderFormat.IMAGE,
            example={"header_handle": ["https://example.com/img.jpg"]},
        )
        assert comp.format == HeaderFormat.IMAGE

    def test_requires_format(self) -> None:
        """HeaderComponent raises ValidationError when format is missing."""
        with pytest.raises(ValidationError):
            HeaderComponent.model_validate({})

    def test_serializes_type_as_string(self) -> None:
        """HeaderComponent serializes type as plain string 'HEADER'."""
        comp = HeaderComponent(format=HeaderFormat.TEXT, text="Hi")
        assert comp.model_dump()["type"] == "HEADER"


class TestBodyComponent:
    def test_basic(self) -> None:
        """BodyComponent stores text and optional example correctly."""
        comp = BodyComponent(text="Seu pedido {{1}} foi confirmado.")
        assert comp.type == "BODY"
        assert comp.text == "Seu pedido {{1}} foi confirmado."

    def test_with_example(self) -> None:
        """BodyComponent accepts optional text variable examples."""
        comp = BodyComponent(text="Olá {{1}}!", example={"body_text": [["João"]]})
        assert comp.example == {"body_text": [["João"]]}

    def test_requires_text(self) -> None:
        """BodyComponent raises ValidationError when text is missing."""
        with pytest.raises(ValidationError):
            BodyComponent.model_validate({})

    def test_serializes_type_as_string(self) -> None:
        """BodyComponent serializes type as plain string 'BODY'."""
        assert BodyComponent(text="hi").model_dump()["type"] == "BODY"


class TestFooterComponent:
    def test_basic(self) -> None:
        """FooterComponent stores text correctly."""
        comp = FooterComponent(text="Não responda esta mensagem.")
        assert comp.type == "FOOTER"
        assert comp.text == "Não responda esta mensagem."

    def test_requires_text(self) -> None:
        """FooterComponent raises ValidationError when text is missing."""
        with pytest.raises(ValidationError):
            FooterComponent.model_validate({})

    def test_serializes_type_as_string(self) -> None:
        """FooterComponent serializes type as plain string 'FOOTER'."""
        assert FooterComponent(text="footer").model_dump()["type"] == "FOOTER"


class TestButtonsComponent:
    def test_quick_reply_button(self) -> None:
        """ButtonsComponent accepts QUICK_REPLY buttons."""
        comp = ButtonsComponent.model_validate({"buttons": [{"type": "QUICK_REPLY", "text": "Cancelar"}]})
        assert comp.type == "BUTTONS"
        assert isinstance(comp.buttons[0], QuickReplyButton)
        assert comp.buttons[0].text == "Cancelar"

    def test_url_button(self) -> None:
        """ButtonsComponent accepts URL buttons."""
        comp = ButtonsComponent.model_validate(
            {"buttons": [{"type": "URL", "text": "Ver pedido", "url": "https://example.com/{{1}}"}]}
        )
        assert isinstance(comp.buttons[0], UrlButton)
        assert comp.buttons[0].url == "https://example.com/{{1}}"

    def test_payment_request_pix_button(self) -> None:
        """ButtonsComponent accepts PAYMENT_REQUEST buttons with a dynamic Pix code."""
        comp = ButtonsComponent.model_validate(
            {
                "buttons": [
                    {
                        "type": "PAYMENT_REQUEST",
                        "text": "Copy Pix code",
                        "payment_setting": {
                            "type": "pix_dynamic_code",
                            "pix_dynamic_code": {"code": "00020101021226700014br.gov.bcb.pix"},
                        },
                    }
                ]
            }
        )
        button = comp.buttons[0]
        assert isinstance(button, PaymentRequestButton)
        assert isinstance(button.payment_setting, PixPaymentSetting)
        assert button.payment_setting.pix_dynamic_code.code == "00020101021226700014br.gov.bcb.pix"

    def test_payment_request_offsite_card_button(self) -> None:
        """PAYMENT_REQUEST buttons for offsite card payment carry no method details."""
        comp = ButtonsComponent.model_validate(
            {
                "buttons": [
                    {
                        "type": "PAYMENT_REQUEST",
                        "text": "Review payment",
                        "payment_setting": {"type": "offsite_card_pay"},
                    }
                ]
            }
        )
        button = comp.buttons[0]
        assert isinstance(button, PaymentRequestButton)
        assert isinstance(button.payment_setting, OffsiteCardPayPaymentSetting)

    @pytest.mark.parametrize("kind", ["BOLETO", "boleto"])
    def test_payment_request_accepts_method_in_any_case(self, kind: str) -> None:
        """PAYMENT_REQUEST buttons accept the payment method in upper case, as the template listing returns it."""
        comp = ButtonsComponent.model_validate(
            {
                "buttons": [
                    {
                        "type": "PAYMENT_REQUEST",
                        "text": "Copy Boleto code",
                        "payment_setting": {
                            "type": kind,
                            "boleto": {"digitable_line": "03399026944140000002628346101018898510000008848"},
                        },
                    }
                ]
            }
        )
        button = comp.buttons[0]
        assert isinstance(button, PaymentRequestButton)
        assert isinstance(button.payment_setting, BoletoPaymentSetting)
        assert button.model_dump(mode="json")["payment_setting"]["type"] == "boleto"

    def test_payment_request_requires_method_details(self) -> None:
        """PAYMENT_REQUEST buttons raise ValidationError when the method details are missing."""
        with pytest.raises(ValidationError):
            ButtonsComponent.model_validate(
                {
                    "buttons": [
                        {
                            "type": "PAYMENT_REQUEST",
                            "text": "Copy Pix code",
                            "payment_setting": {"type": "pix_dynamic_code"},
                        }
                    ]
                }
            )

    def test_mixed_buttons(self) -> None:
        """ButtonsComponent accepts a mix of button types."""
        comp = ButtonsComponent.model_validate(
            {
                "buttons": [
                    {"type": "QUICK_REPLY", "text": "Sim"},
                    {"type": "URL", "text": "Ver", "url": "https://example.com"},
                ]
            }
        )
        assert len(comp.buttons) == 2

    def test_requires_at_least_one_button(self) -> None:
        """ButtonsComponent raises ValidationError when buttons list is empty."""
        with pytest.raises(ValidationError):
            ButtonsComponent(buttons=[])

    def test_serializes_type_as_string(self) -> None:
        """ButtonsComponent serializes type as plain string 'BUTTONS'."""
        comp = ButtonsComponent.model_validate({"buttons": [{"type": "QUICK_REPLY", "text": "Ok"}]})
        assert comp.model_dump()["type"] == "BUTTONS"


class TestTemplateComponentUnion:
    adapter: TypeAdapter[TemplateComponent] = TypeAdapter(TemplateComponent)

    def test_resolves_header(self) -> None:
        """TemplateComponent discriminator resolves type='HEADER' to HeaderComponent."""
        comp = self.adapter.validate_python({"type": "HEADER", "format": "TEXT", "text": "Hi"})
        assert isinstance(comp, HeaderComponent)

    def test_resolves_body(self) -> None:
        """TemplateComponent discriminator resolves type='BODY' to BodyComponent."""
        comp = self.adapter.validate_python({"type": "BODY", "text": "Hello {{1}}"})
        assert isinstance(comp, BodyComponent)

    def test_resolves_footer(self) -> None:
        """TemplateComponent discriminator resolves type='FOOTER' to FooterComponent."""
        comp = self.adapter.validate_python({"type": "FOOTER", "text": "footer"})
        assert isinstance(comp, FooterComponent)

    def test_resolves_buttons(self) -> None:
        """TemplateComponent discriminator resolves type='BUTTONS' to ButtonsComponent."""
        comp = self.adapter.validate_python({"type": "BUTTONS", "buttons": [{"type": "QUICK_REPLY", "text": "Ok"}]})
        assert isinstance(comp, ButtonsComponent)

    def test_invalid_type_raises(self) -> None:
        """TemplateComponent raises ValidationError for unknown type values."""
        with pytest.raises(ValidationError):
            self.adapter.validate_python({"type": "UNKNOWN"})
