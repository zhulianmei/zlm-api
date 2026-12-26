# Template gallery

![Eight sample outputs](overview.png)

These are outputs from the API using the linked JSON examples. PDF thumbnails show the first page. Each sample uses synthetic data.

[Customization guide](../consumer.md#customize-a-template) · [Interactive gallery](https://zlmlabs.pages.dev/zlm-api/html-to-pdf-image/#gallery)

Use **Template JSON** with the template endpoint. For layout changes, edit the standalone HTML and put its contents in the `html` field of **HTML request**. Send that request to `/v1/html-to-pdf` for documents or `/v1/html-to-image` for cards.

## Simple invoice

Show a customer and total due. For line items, use the HTML invoice example.

`POST /v1/template-to-pdf` · [Template JSON](invoice-01.json) · [Editable HTML](invoice-01.html) · [HTML request](invoice-01.html.json) · [Original PDF](invoice-01.pdf)

![Simple invoice](invoice-01.png)

## Payment receipt

Confirm a single payment with the payer, currency and amount.

`POST /v1/template-to-pdf` · [Template JSON](receipt-01.json) · [Editable HTML](receipt-01.html) · [HTML request](receipt-01.html.json) · [Original PDF](receipt-01.pdf)

![Payment receipt](receipt-01.png)

## Certificate of completion

Recognize a course completion with the recipient, course and date.

`POST /v1/template-to-pdf` · [Template JSON](certificate-01.json) · [Editable HTML](certificate-01.html) · [HTML request](certificate-01.html.json) · [Original PDF](certificate-01.pdf)

![Certificate of completion](certificate-01.png)

## Executive report

Summarize a reporting period with a title and a short narrative.

`POST /v1/template-to-pdf` · [Template JSON](report-01.json) · [Editable HTML](report-01.html) · [HTML request](report-01.html.json) · [Original PDF](report-01.pdf)

![Executive report](report-01.png)

## Social card

Share a headline and subtitle on a gradient card.

`POST /v1/template-to-image` · [Template JSON](social-01.json) · [Editable HTML](social-01.html) · [HTML request](social-01.html.json) · [Original WEBP](social-01.webp)

![Social card](social-01.webp)

## Quote card

Display a quotation with its author.

`POST /v1/template-to-image` · [Template JSON](quote-01.json) · [Editable HTML](quote-01.html) · [HTML request](quote-01.html.json) · [Original WEBP](quote-01.webp)

![Quote card](quote-01.webp)

## Product card

Use a direct public HTTPS image URL up to 4,096 characters or a data:image/ URI up to 64 KiB including the prefix.

`POST /v1/template-to-image` · [Template JSON](product-01.json) · [Editable HTML](product-01.html) · [HTML request](product-01.html.json) · [Original WEBP](product-01.webp)

![Product card](product-01.webp)

## Notification card

Announce a status with a title and message.

`POST /v1/template-to-image` · [Template JSON](notification-01.json) · [Editable HTML](notification-01.html) · [HTML request](notification-01.html.json) · [Original WEBP](notification-01.webp)

![Notification card](notification-01.webp)
