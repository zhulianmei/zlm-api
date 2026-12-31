# Template gallery

![Eight sample outputs](overview.png)

These are outputs from the API using the linked JSON examples. PDF thumbnails show the first page. Each sample uses synthetic data.

[Customization guide](../consumer.md#customize-a-template) · [Interactive gallery](https://zlmlabs.com/zlm-api/html-to-pdf-image/#gallery)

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

## Studio designs

| Design | Request | Result | Editable HTML | HTML request |
|---|---|---|---|---|
| Wave | [studio-wave-01](studio-wave-01.json) | [WebP](studio-wave-01.webp) | [HTML](studio-wave-01.html) | [JSON](studio-wave-01.html.json) |
| Editorial | [studio-editorial-01](studio-editorial-01.json) | [WebP](studio-editorial-01.webp) | [HTML](studio-editorial-01.html) | [JSON](studio-editorial-01.html.json) |
| Orbit | [studio-orbit-01](studio-orbit-01.json) | [WebP](studio-orbit-01.webp) | [HTML](studio-orbit-01.html) | [JSON](studio-orbit-01.html.json) |
| Bloom | [studio-bloom-01](studio-bloom-01.json) | [WebP](studio-bloom-01.webp) | [HTML](studio-bloom-01.html) | [JSON](studio-bloom-01.html.json) |
| Signal | [studio-signal-01](studio-signal-01.json) | [WebP](studio-signal-01.webp) | [HTML](studio-signal-01.html) | [JSON](studio-signal-01.html.json) |
| Spotlight | [studio-spotlight-01](studio-spotlight-01.json) | [WebP](studio-spotlight-01.webp) | [HTML](studio-spotlight-01.html) | [JSON](studio-spotlight-01.html.json) |
| Journal | [studio-journal-01](studio-journal-01.json) | [WebP](studio-journal-01.webp) | [HTML](studio-journal-01.html) | [JSON](studio-journal-01.html.json) |
| Steps | [studio-steps-01](studio-steps-01.json) | [WebP](studio-steps-01.webp) | [HTML](studio-steps-01.html) | [JSON](studio-steps-01.html.json) |
| Eclipse | [studio-eclipse-01](studio-eclipse-01.json) | [WebP](studio-eclipse-01.webp) | [HTML](studio-eclipse-01.html) | [JSON](studio-eclipse-01.html.json) |
| Poster | [studio-poster-01](studio-poster-01.json) | [WebP](studio-poster-01.webp) | [HTML](studio-poster-01.html) | [JSON](studio-poster-01.html.json) |
| Stack | [studio-stack-01](studio-stack-01.json) | [WebP](studio-stack-01.webp) | [HTML](studio-stack-01.html) | [JSON](studio-stack-01.html.json) |
| Focus | [studio-focus-01](studio-focus-01.json) | [WebP](studio-focus-01.webp) | [HTML](studio-focus-01.html) | [JSON](studio-focus-01.html.json) |
| Sunrise | [studio-sunrise-01](studio-sunrise-01.json) | [WebP](studio-sunrise-01.webp) | [HTML](studio-sunrise-01.html) | [JSON](studio-sunrise-01.html.json) |
| Contours | [studio-contours-01](studio-contours-01.json) | [WebP](studio-contours-01.webp) | [HTML](studio-contours-01.html) | [JSON](studio-contours-01.html.json) |
| Mosaic | [studio-mosaic-01](studio-mosaic-01.json) | [WebP](studio-mosaic-01.webp) | [HTML](studio-mosaic-01.html) | [JSON](studio-mosaic-01.html.json) |
| Pulse | [studio-pulse-01](studio-pulse-01.json) | [WebP](studio-pulse-01.webp) | [HTML](studio-pulse-01.html) | [JSON](studio-pulse-01.html.json) |
| Petals | [studio-petals-01](studio-petals-01.json) | [WebP](studio-petals-01.webp) | [HTML](studio-petals-01.html) | [JSON](studio-petals-01.html.json) |
| Prism | [studio-prism-01](studio-prism-01.json) | [WebP](studio-prism-01.webp) | [HTML](studio-prism-01.html) | [JSON](studio-prism-01.html.json) |
| Terrace | [studio-terrace-01](studio-terrace-01.json) | [WebP](studio-terrace-01.webp) | [HTML](studio-terrace-01.html) | [JSON](studio-terrace-01.html.json) |
| Arch | [studio-arch-01](studio-arch-01.json) | [WebP](studio-arch-01.webp) | [HTML](studio-arch-01.html) | [JSON](studio-arch-01.html.json) |
| Swirl | [studio-swirl-01](studio-swirl-01.json) | [WebP](studio-swirl-01.webp) | [HTML](studio-swirl-01.html) | [JSON](studio-swirl-01.html.json) |
| Spectrum | [studio-spectrum-01](studio-spectrum-01.json) | [WebP](studio-spectrum-01.webp) | [HTML](studio-spectrum-01.html) | [JSON](studio-spectrum-01.html.json) |
| Horizon | [studio-horizon-01](studio-horizon-01.json) | [WebP](studio-horizon-01.webp) | [HTML](studio-horizon-01.html) | [JSON](studio-horizon-01.html.json) |
| Dispatch | [studio-dispatch-01](studio-dispatch-01.json) | [WebP](studio-dispatch-01.webp) | [HTML](studio-dispatch-01.html) | [JSON](studio-dispatch-01.html.json) |
