# Generate your first document

## Generate your first image

[View the original eight examples](https://zlmlabs.com/zlm-api/html-to-pdf-image/#gallery) · [Pricing](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image/pricing)

In the Playground, select your subscribed app and open **IMAGE → template_to_image**. Choose JSON under Body, replace the entire body and click **Run** once.

```json
{
  "template": "social-01",
  "data": {
    "title": "Build better workflows",
    "subtitle": "Automation Lab"
  }
}
```

You get a WebP card reading **Build better workflows**. To save a PNG at exactly 1200 × 630 pixels, add `"format": "png"` and `"device_scale_factor": 1` at the top level before running.

## Generate a PDF invoice

Open **PDF → template_to_pdf** and submit this body.

```json
{
  "template": "invoice-01",
  "data": {
    "customer": "David",
    "amount": 299,
    "currency": "USD"
  }
}
```

Save the binary PDF and check the amount due, **USD 299.00**. Your app supplies the total. For line items or tax rows, use the HTML example below.

## Choose a template

| Template ID | Output | Use case | Required data fields |
|---|---|---|---|
| `invoice-01` | PDF | Simple invoice | `customer`, `amount`, `currency` |
| `receipt-01` | PDF | Payment receipt | `customer`, `amount`, `currency` |
| `certificate-01` | PDF | Certificate of completion | `name`, `course`, `date` |
| `report-01` | PDF | Executive report | `title`, `summary`, `period` |
| `social-01` | IMAGE | Social card | `title`, `subtitle` |
| `quote-01` | IMAGE | Quote card | `quote`, `author` |
| `product-01` | IMAGE | Product card | `title`, `price`, `currency`, `image` |
| `notification-01` | IMAGE | Notification card | `title`, `message`, `status` |

## Studio designs

Use `GET /v1/templates?output_type=image` to list the 24 Studio designs alongside the original four image templates. Get each design’s fields with `GET /v1/templates/studio-wave-01`. Send this example to `POST /v1/template-to-image`.

```json
{"template":"studio-wave-01","data":{"headline":"Meet **Forma**","detail":"Built for creative teams","brand":"Forma","url":"forma.studio"},"width":1080,"height":1080,"device_scale_factor":1,"format":"png"}
```

Only `headline` is required. Use `**words**` for the accent color. Pass optional colors (`bg`, `ink`, `accent`) as six-digit hex values starting with #. Pass `logo` and `photo` as inline base64 PNG, WebP or JPEG data URIs. Both count toward the expanded HTML limit. Use the [Social Card Maker](https://zlmlabs.com/tools/social-card) to export a request with its layout and brand settings. For repeated calls, keep the template ID and replace the text. Text size adapts to available space. Shorten the copy if the response reports TEXT_OVERFLOW. Font availability and line breaks can differ from the browser preview.

## Choose an endpoint

| What do you have? | To make a PDF | To make an image |
|---|---|---|
| Fields such as a customer and amount | `POST /v1/template-to-pdf` | `POST /v1/template-to-image` |
| A template that needs a new layout | Edit its HTML and use `POST /v1/html-to-pdf` | Edit its HTML and use `POST /v1/html-to-image` |
| Your own HTML and CSS | `POST /v1/html-to-pdf` | `POST /v1/html-to-image` |

[Browse all sample files and requests](gallery/README.md) · [Use n8n or Make](workflows.md) · [Check commercial use terms](terms.md)

For line items, see the [itemized HTML invoice](examples/html-to-pdf.json). Calculate totals in your app. The example prints two rows, 10% tax and a USD 328.90 total on A4 with 18 mm margins and no external assets.

## Save an invoice directly with Bash or zsh

Use Bash or zsh with curl 7.76 or later. The host is set for you. In the RapidAPI sample code, find `X-RapidAPI-Key`. Enter only its value when prompted. The key stays hidden as you type. Run in an empty folder. The command overwrites matching files and makes one new request. Skip it if you already have your PDF.

```bash
{
export RAPIDAPI_HOST=html-to-pdf-and-image.p.rapidapi.com
printf 'RapidAPI key: '
read -rs RAPIDAPI_KEY
export RAPIDAPI_KEY
echo
curl --fail-with-body -sS --max-time 35 \
  "https://$RAPIDAPI_HOST/v1/template-to-pdf" \
  -H "X-RapidAPI-Host: $RAPIDAPI_HOST" \
  -H "X-RapidAPI-Key: $RAPIDAPI_KEY" \
  -H 'Content-Type: application/json' \
  -d '{"template":"invoice-01","data":{"customer":"David","amount":299,"currency":"USD"}}' \
  -o invoice.response &&
  [ "$(head -c 5 invoice.response)" = '%PDF-' ] &&
  mv invoice.response invoice.pdf
}
```

This version omits `"output":"json"` so curl saves the PDF directly. Open `invoice.pdf` and check for David and USD 299.00. On HTTP errors inspect `invoice.response` for the message.

## Six operations in four languages

On macOS, if Python reports `CERTIFICATE_VERIFY_FAILED` because its default CA bundle is missing and `/etc/ssl/cert.pem` is available, run the example with `SSL_CERT_FILE=/etc/ssl/cert.pem python3 client.py templates`. Use the same prefix for the other Python commands. Keep certificate verification enabled.

Set the host and key using the read and export commands in the shell example above, one line at a time. In the same shell, open the **examples** directory and run one command from the table below. Each client reads the matching JSON file for POST operations, checks HTTP status, prints warnings and saves the decoded file. GET operations print JSON. Run one client per example to avoid requesting duplicate renders.

| Operation | [Python 3](examples/client.py) | [Node.js 20+](examples/client.mjs) | [PHP 8 with cURL](examples/client.php) | [Bash, curl, jq, OpenSSL](examples/client.sh) |
|---|---|---|---|---|
| GET /v1/templates | `python3 client.py templates` | `node client.mjs templates` | `php client.php templates` | `bash client.sh templates` |
| GET /v1/templates/invoice-01 | `python3 client.py templates/invoice-01` | `node client.mjs templates/invoice-01` | `php client.php templates/invoice-01` | `bash client.sh templates/invoice-01` |
| [POST /v1/html-to-pdf](examples/html-to-pdf.json) | `python3 client.py html-to-pdf` | `node client.mjs html-to-pdf` | `php client.php html-to-pdf` | `bash client.sh html-to-pdf` |
| [POST /v1/html-to-image](examples/html-to-image.json) | `python3 client.py html-to-image` | `node client.mjs html-to-image` | `php client.php html-to-image` | `bash client.sh html-to-image` |
| [POST /v1/template-to-pdf](examples/template-to-pdf.json) | `python3 client.py template-to-pdf` | `node client.mjs template-to-pdf` | `php client.php template-to-pdf` | `bash client.sh template-to-pdf` |
| [POST /v1/template-to-image](examples/template-to-image.json) | `python3 client.py template-to-image` | `node client.mjs template-to-image` | `php client.php template-to-image` | `bash client.sh template-to-image` |

## Customize a template

1. Call `GET /v1/templates?output_type=pdf` for documents or use `output_type=image` for cards. Choose an ID from the [gallery](gallery/README.md).
2. Call `GET /v1/templates/invoice-01?include_html=true`. Without this option the response contains the schema and standard example only.
3. **For data changes**, edit `example_request.data` and POST `example_request` to `endpoint`. For instance, replace David with Taylor and keep the amount numeric. Use exactly the fields listed in `data_schema`.
4. **For layout changes**, copy `html_example_request`. In its `html` string replace `Amount due` with `Balance due` and `#008377` with `#2455a4`. POST that object alone to `html_endpoint` (`/v1/html-to-pdf` for this invoice). Keep the paper and margin settings. Check the saved PDF for the new heading and blue accent.

The two POST options are independent. Choose one to generate a single file. HTML contains static sample values. Replace them in your app and HTML-escape dynamic text before serialization. Changing `example_request.data` does not update the HTML. Save your edited layout locally for repeat use.

For a social graphic, request `GET /v1/templates/social-01?include_html=true` and send the edited HTML request to `/v1/html-to-image`. Keep the 1200 × 630 viewport and set `device_scale_factor` to 1 for exactly 1200 × 630 output pixels. Only built-in cards automatically shrink long text. Check your custom layout for clipping.

### Try it with Python or Node.js

From **examples**, use the environment variables above. Run either `python3 client.py custom-invoice` or `node client.mjs custom-invoice`. Each command fetches the sample, changes the heading and accent, then generates and saves `custom-invoice.pdf`. A repeat overwrites the file and can use another Render.

To work offline, edit [invoice-01.html](gallery/invoice-01.html) in a text editor. Use the [HTML request JSON](gallery/invoice-01.html.json) as a starting point and replace its `html` field with the edited file contents using a JSON serializer. Browser previews can differ from printed pages.

**Optional AI prompt** — Use only synthetic data. “Edit this static HTML invoice. Add a company name above the heading and use navy accents. Keep the sample amounts unchanged. Return one complete HTML document with inline CSS, no scripts and no external dependencies.” Review the result before sending it.

[Import the n8n workflows, save a PNG in Make or select tools with an agent](workflows.md).

## Choosing settings

- **PDF** defaults to portrait A4, 12 mm margins and printed backgrounds. Use print CSS, including break-before and break-inside. Choose A3, A4, A5, Letter or Legal, or omit paper_format and specify both width_mm and height_mm. For page numbers use `"footer_html":"<span style='font-size:10px' class='pageNumber'></span>"`. Leave enough margin. Headers and footers support simple formatting without remote assets or scripts.
- **Images** default to WebP. Choose png for lossless text or jpeg for photos. Use quality only with JPEG and WebP. JPEG cannot be transparent. For exactly 1920×1080 use `"width":1920,"height":1080,"device_scale_factor":1`. Use full_page to capture scrollable content. CSS body margins affect the final size.
- **Layout** supports static HTML, CSS Grid, Flexbox, gradients, shadows and rounded corners. Use a language tag and dir="rtl" where appropriate. English, Chinese, Japanese, Korean, Arabic and emoji were tested on sample text. Glyph coverage depends on available fonts. Scripts do not run. Submit pre-rendered HTML for dynamic pages.
- **Templates** require exactly the data_schema fields. Prices and amounts are nonnegative JSON numbers up to 10¹² in increments of 0.01 for every currency. Format currencies as three uppercase letters. Text fields must be nonblank and at most 600 characters. Product images accept direct HTTPS URLs up to 4,096 characters or data:image/ URIs up to 64 KiB including the prefix. Card text can shrink to 65% before rejection. Custom HTML controls its own overflow.
- **Assets** default to public mode. Use direct HTTPS links on port 443 with public IPv4 addresses. No redirects, cookies from your browser or custom authentication. Up to five asset hostnames, 3 MiB per download and 15 MiB combined. An individual fetch has a 3-second timeout. Use resource_mode inline to block network fetches. Prefer embedded assets for predictable results. strict_resources detects failed requests, broken images, CSS background URLs and reported font failures. System font substitution can still occur.

## Limits per plan

BASIC includes 100 Renders per month for $0. PRO includes 5,000 for $6.99. Both have a hard render limit. Check the subscription page for current prices and limits.

Template lookups are outside the render quota. Requests can still count. A download interrupted after HTTP 200 and a subsequent retry can each use a Render. Check the result before retrying. RapidAPI tracks Requests separately. BASIC and PRO each include 10,240 MB of bandwidth per billing cycle. RapidAPI charges subscribers $0.001 per additional MB, even on BASIC. Hard limits on Renders and Requests do not cap bandwidth charges. Check Pricing before subscribing.

| Limit | BASIC | PRO |
|---|---:|---:|
| Generation requests per user per rolling minute | 5 | 30 |
| Generation requests per plan per rolling minute | 30 | 120 |
| User requests in progress, including waiting | 1 | 3 |
| Shared waiting places | 4 | 10 |
| Maximum wait in queue | 3 s | 5 s |
| Render timeout | 3 s | 10 s |
| UTF-8 HTML after template expansion | 128 KiB | 512 KiB |
| PDF pages | 3 | 10 |
| Final image pixels | 2,100,000 | 8,000,000 |
| Default image size in pixels | 1200×630 | 2400×1260 |
| External resource requests | 5 | 20 |

All four generation endpoints share a global admission limit of 120 per rolling minute. A request that enters the queue can count toward rate limits even if it later fails. Subscription quotas and gateway limits are separate. Check the plan page for billing terms.

Image pixels equal CSS width × CSS height × scale². When omitted, scale is 1 on BASIC. PRO tries 2 and falls back to 1 when needed. An explicit scale is respected or rejected. The maximum output edge is 16,000 pixels. The entire request is limited to 1 MiB. The entire response is limited to 5 MiB. Base64 adds about one third plus JSON metadata.

## Reading the result

Binary is the default. Use Content-Type to identify the file. Content-Disposition includes a template or document label and a short request identifier. Check X-Doc-Warnings, X-Asset-Count, X-Asset-Failed and X-Pages or X-Width and X-Height when forwarded by the gateway. With `"output":"json"`, decode base64 and check content_type, size_bytes, warnings, resources and pages or width and height. The size is the original file length. See the [OpenAPI contract](openapi.json).

## Optional Base64 output

Add `"output": "json"` at the top level for file metadata and Base64. To save a PDF from this response, put the JSON in `response.json` and run this locally with Python 3.

```python
import base64, json
from pathlib import Path

r = json.loads(Path("response.json").read_text(encoding="utf-8"))
if not r.get("success") or r.get("content_type") != "application/pdf":
    raise SystemExit("Check the status and file type.")
pdf = base64.b64decode(r["base64"], validate=True)
if len(pdf) != r["size_bytes"] or not pdf.startswith(b"%PDF-"):
    raise SystemExit("Copy the complete response again.")
with open("invoice.pdf", "xb") as f:
    f.write(pdf)
```

## When something fails

| Status | Action |
|---|---|
| 403 / 404 / 405 | Check subscription and host, then method, path and template ID. |
| 413 | Reduce the request or file. Switch from JSON to binary if only the Base64 wrapper is too large. |
| 415 / 422 | Use application/json and check field types. For pixel limits, reduce dimensions or set scale to 1. See template errors below. |
| 429 / 503 | Respect Retry-After, reduce concurrency and add a small random delay. |
| 500 / 502 / 504 | Save the request ID. Simplify large layouts and remove slow assets. Check retryable and retry_after before considering another request. |

### Template errors

Error codes are case-sensitive. In `INVALID_data.*`, the asterisk represents a field path such as `INVALID_data.amount.precision`.

| Error | What to change |
|---|---|
| UNKNOWN_TEMPLATE | Refresh the template list and copy the full ID including its suffix. |
| `INVALID_template` | Use the endpoint from the template detail. A PDF template cannot generate a card. |
| `INVALID_data` or `INVALID_data.*` | Compare the keys with data_schema. Remove extra fields, supply missing values and send amounts as numbers. Check text and image limits separately. |
| TEXT_OVERFLOW | Use the optional details.field and details.suggested_trim to suggest an edit. If omitted, shorten the text or change the layout. [Example](https://zlmlabs.com/zlm-api/html-to-pdf-image/text-overflow-quote-card?utm_source=github&utm_medium=referral&utm_campaign=examples) |
| PAGE_LIMIT | Shorten the content or adjust the layout. A long certificate name can push the PDF beyond three pages on BASIC. |
| RESOURCE_FAILED | Check resource_mode. Inline mode blocks remote images. Embed the asset or use an accessible HTTPS source in public mode. Check warnings even on successful responses when strict_resources is off. |

Template fields display plain text. Expressions such as `{{7*7}}` remain literal. Use HTML endpoints for markup.

Origin errors include success=false, error, message, request_id, retryable and retry_after in seconds or null. Gateway errors may differ.

### Interrupted downloads and retries

A timeout or dropped connection can occur after a render completed. If a download stops after HTTP 200, the render can already count against your quota. Submitting the same request again can use another render. V1 does not deduplicate retries. Avoid automatic retries of ambiguous POST failures.

[How data is processed](privacy.md)
