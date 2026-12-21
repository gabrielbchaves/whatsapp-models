"""Enums for template creation and management.

doc: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/overview
"""

from enum import StrEnum


class TemplateCategory(StrEnum):
    """Category that determines the pricing and policy rules for a template."""

    MARKETING = "MARKETING"
    UTILITY = "UTILITY"
    AUTHENTICATION = "AUTHENTICATION"


class TemplateStatus(StrEnum):
    """Review status of a message template."""

    APPROVED = "APPROVED"
    PENDING = "PENDING"
    REJECTED = "REJECTED"
    PAUSED = "PAUSED"
    DISABLED = "DISABLED"
    IN_APPEAL = "IN_APPEAL"
    PENDING_DELETION = "PENDING_DELETION"
    DELETED = "DELETED"
    ARCHIVED = "ARCHIVED"
    LIMIT_EXCEEDED = "LIMIT_EXCEEDED"


class TemplateQualityScore(StrEnum):
    """Quality score tier for a WhatsApp message template."""

    GREEN = "GREEN"
    YELLOW = "YELLOW"
    RED = "RED"
    UNKNOWN = "UNKNOWN"


class ComponentType(StrEnum):
    """Type of a template component."""

    HEADER = "HEADER"
    BODY = "BODY"
    FOOTER = "FOOTER"
    BUTTONS = "BUTTONS"


class HeaderFormat(StrEnum):
    """Media format for a HEADER component.

    doc: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components
    """

    TEXT = "TEXT"
    IMAGE = "IMAGE"
    VIDEO = "VIDEO"
    DOCUMENT = "DOCUMENT"
    LOCATION = "LOCATION"


class ButtonType(StrEnum):
    """Type of button within a BUTTONS component.

    doc: https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/components
    """

    QUICK_REPLY = "QUICK_REPLY"
    URL = "URL"
    PHONE_NUMBER = "PHONE_NUMBER"
    OTP = "OTP"
    FLOW = "FLOW"
    CATALOG = "CATALOG"
    MPM = "MPM"
    VOICE_CALL = "VOICE_CALL"
    PAYMENT_REQUEST = "PAYMENT_REQUEST"


class PaymentSettingType(StrEnum):
    """Payment method of a PAYMENT_REQUEST button.

    doc: https://developers.facebook.com/documentation/business-messaging/whatsapp/payments/payments-br/payment-request-cta
    """

    PIX_DYNAMIC_CODE = "pix_dynamic_code"
    PAYMENT_LINK = "payment_link"
    BOLETO = "boleto"
    OFFSITE_CARD_PAY = "offsite_card_pay"
