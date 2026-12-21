# Changelog

## v0.4.1

### Fixed

- `PaymentSetting` accepts the payment method in upper case (`PIX_DYNAMIC_CODE`, `BOLETO`), as the template listing returns it; it is still serialized in lower case, as template creation takes it

## v0.4.0

### Added

- `PaymentRequestButton`: the `PAYMENT_REQUEST` template button (Pix, boleto, payment link and card payment in Brazil)
- `PaymentSetting`: discriminated union of the button's payment settings (`PixPaymentSetting`, `PaymentLinkPaymentSetting`, `BoletoPaymentSetting`, `OffsiteCardPayPaymentSetting`), with `PixDynamicCode`, `PaymentLink` and `Boleto`
- `ButtonType.PAYMENT_REQUEST` and the `PaymentSettingType` enum

## v0.3.0

### Added

- `MessageTemplate`: a WABA's template as the Graph API lists it (`id`, `name`, `language`, `status`, `category`, `components`)
- `TemplateList`, `TemplatePaging` and `TemplateCursors`: a page of the template listing (`GET /{waba_id}/message_templates`) with its cursors
- `TemplateStatus` values `PENDING_DELETION`, `DELETED`, `ARCHIVED` and `LIMIT_EXCEEDED`, which the listing also returns

### Changed

- Refresh locked dependencies in `uv.lock` (pydantic 2.14, mypy 2.4, ruff 0.17, pytest 9.2) and the ruff pre-commit hook; ruff 0.17 also formats the code blocks in `README.md`
- Ignore ruff `CPY001`: the license lives in `LICENSE`, not in a header on every file

## v0.2.8

### Fixed

- `IncomingReactionObject.emoji` is now optional, since it is absent from the payload when a reaction is removed

## v0.2.7

### Added

- `ReferralObject.ref` field for the reference ID sent in click-to-WhatsApp referrals
- `referral` is now available on every incoming message type via `IncomingMessageBase` (previously only on `IncomingTextMessage`)

### Changed

- Removed no-op `model_config` from incoming webhook models that have no aliased fields

### Fixed

- `ReferralObject.ctwa_clid` is now optional (`str | None = None`), since it is omitted for messages originating from an ad in WhatsApp Status

## v0.2.6

### Added

- `TemplateQualityScore`, `TemplateStatusUpdateValue`, `TemplateQualityUpdateValue` models for `message_template_status_update` and `message_template_quality_update` webhook change fields
- New `ChangeField` values: `message_template_status_update`, `message_template_quality_update`
- `Change.value` now automatically coerces to the correct value type based on the `field` discriminator

### Fixed

- `IncomingContext.id` is now optional (`str | None = None`) to handle forwarded messages where the `context` object is present but has no `id` field

## v0.2.5

### Added

- All previously unexported public models and enums are now accessible from the top-level `whatsapp_models` package and their respective sub-package `__init__.py` files
- Common enums (`AddressType`, `Currency`, `EmailType`, `Language`, `MessageType`, `PhoneType`, `UrlType`) exported from top-level
- All interactive sub-types (`InteractiveBody`, `InteractiveHeader`, `InteractiveFooter`, `ReplyButton`, `ReplyButtonsAction`, `ListRow`, `ListSection`, `ListAction`, `CtaUrlParameters`, `CtaUrlAction`, `FlowParameters`, `FlowAction`, `LocationRequestAction`, `CallPermissionRequestAction`, `CallPermissionRequestInteractive`, `ProductSection`, `ProductAction`, `ProductInteractive`, `ProductListAction`, `ProductListInteractive`)
- Outgoing media hierarchy (`OutgoingMediaObject`, `CaptionedMediaObject`, `DocumentObject`) exported; `messages/media.py::MediaObject` renamed to `OutgoingMediaObject` to distinguish from `media/media.py::MediaObject`
- Template parameter and component types (`TemplateParameter`, `TemplateSendComponent`, `DocumentParameter`, `ImageParameter`, `VideoParameter`, `TextParameter`, `CurrencyParameter`, `CurrencyObject`, `DateTimeParameter`, `DateTimeObject`, `ButtonParameter`, `ButtonPayloadParameter`, `ButtonTextParameter`)
- All incoming webhook payload types (`IncomingMediaObject`, `IncomingAudioObject`, `IncomingImageObject`, `IncomingVideoObject`, `IncomingDocumentObject`, `IncomingStickerObject`, `IncomingLocationObject`, `IncomingReactionObject`, `IncomingContactEntry`, `IncomingTextObject`, `IncomingMessageBase`, `IncomingContext`, `InteractiveReplyType`, `ButtonReply`, `ListReply`, `IncomingInteractivePayload`, `IncomingButtonObject`, `IncomingErrorData`, `IncomingError`, `ReferralWelcomeMessage`, `ReferralObject`, `OrderProductItem`, `OrderObject`, `SystemObject`)
- Additional webhook message types (`IncomingOrderMessage`, `IncomingSystemMessage`, `IncomingUnknownMessage`) and group message variants (`GroupMixin`, `IncomingGroupTextMessage`, `IncomingGroupAudioMessage`, `IncomingGroupImageMessage`, `IncomingGroupVideoMessage`, `IncomingGroupDocumentMessage`, `IncomingGroupStickerMessage`, `IncomingGroupLocationMessage`, `IncomingGroupReactionMessage`, `IncomingGroupInteractiveMessage`)
- Status sub-models (`ConversationOrigin`, `Conversation`, `Pricing`) and notification sub-models (`ChangeField`, `GroupParticipant`, `GroupEventType`, `GroupEvent`, `NotificationContactProfile`, `NotificationContact`)
- `MessageContext` (outgoing reply context) and `MessageContext` exported from `messages` package

### Fixed

- `TemplateSendComponent.index` type corrected from `str | None` to `int | None`

## v0.2.4

### Added

- `IncomingMediaObject` — base class for incoming media payload objects with shared fields `id`, `mime_type`, `sha256`, and `url`
- `url` required field on `IncomingAudioObject`, `IncomingImageObject`, `IncomingVideoObject`, `IncomingDocumentObject`, `IncomingStickerObject`

## v0.2.3

### Added

- `NotificationContactProfile` — model for the `profile` field inside a webhook contact entry (`name: str`)
- `NotificationContact` — typed model for entries in `Value.contacts` (`wa_id`, `user_id`, `profile`), replacing `dict[str, Any]`

## v0.2.2

### Changed

- Replace `list[...]` with `Sequence[...]` on all Pydantic model fields for covariance and immutability

## v0.2.1

### Added

- `parameter_name` optional field on all template send parameter types (`TextParameter`, `CurrencyParameter`, `DateTimeParameter`, `DocumentParameter`, `ImageParameter`, `VideoParameter`) — supports named-variable templates as documented by the WhatsApp Business API

## v0.2.0

### Added

- `AudioMediaObject` — subclass of `MediaObject` with `voice: bool = False` for sending WhatsApp PTT (push-to-talk) voice messages
- `ButtonType.VOICE_CALL` — new template button type for voice call actions
- `MessageStatusUpdate` — model for marking an incoming message as read (`status: "read"`)
- `TypingIndicatorContent` — optional typing indicator payload to include with a read receipt

## v0.1.0 — Initial Release

First public release of `whatsapp-models`, a fully-typed Pydantic v2 library for the WhatsApp Business API (v23.0).

### Outgoing messages (`whatsapp_models.messages`)

- **Text** — plain text messages
- **Media** — audio, image, video, document, sticker (with `id` or `link`)
- **Location** — latitude/longitude with name and address
- **Reaction** — emoji reactions to existing messages
- **Contacts** — vCard-style contact sharing
- **Interactive** — reply buttons, list, CTA URL, flow, location request, call permission request, single product, product list
- **Template** — parameterised template messages with typed parameter union (`text`, `currency`, `date_time`, `document`, `image`, `video`) and button parameters (`payload`, `text`)
- `OutgoingMessage` — discriminated union of all outgoing types

### Incoming webhooks (`whatsapp_models.webhooks`)

- **Messages** — text, audio, image, video, document, sticker, location, reaction, contacts, interactive (button reply / list reply), button, order, system, unsupported, unknown
- **Group messages** — all direct message types extended with `group_id` via `GroupMixin`
- **Statuses** — delivery status updates with `Conversation` and `Pricing` metadata
- **Notification envelope** — `WebhookNotification → Entry → Change → Value` with group lifecycle events (`GroupEvent`)
- **Errors** — `WebhookError` with optional `href` documentation link

### Template management (`whatsapp_models.message_templates`)

- `CreateTemplateRequest` / `TemplateResponse` — create and inspect templates
- Components — `HeaderComponent`, `BodyComponent`, `FooterComponent`, `ButtonsComponent`
- Buttons — `QuickReplyButton`, `UrlButton`, `PhoneNumberButton`, `OtpButton`

### Phone numbers (`whatsapp_models.phone_numbers`)

- `PhoneNumber` with `QualityRating`, `ThroughputLevel`, `MessagingLimitTier`

### Media upload (`whatsapp_models.media`)

- `MediaObject` / `MediaUploadResponse`
