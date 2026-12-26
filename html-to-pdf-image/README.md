# HTML to PDF and Image API

Send static HTML and CSS or JSON data. Get a PDF, PNG, JPEG or WebP file in one response.

[Interactive gallery](https://zlmlabs.pages.dev/zlm-api/html-to-pdf-image/?utm_source=github&utm_medium=referral&utm_campaign=examples) · **[Try on RapidAPI](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image)** · [Pricing](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image/pricing) · [API guide](consumer.md) · [n8n & Make](workflows.md) · [OpenAPI](openapi.json)

[![Four PDF documents and four WebP cards generated with the API](gallery/overview.png)](gallery/README.md)

[Explore all eight requests and files](gallery/README.md) · [Open the invoice PDF](gallery/invoice-01.pdf) · [Edit its HTML](gallery/invoice-01.html)

[Try the Python invoice, Node.js Open Graph card and n8n PDF workflow](examples/README.md)

## Generate an invoice

Subscribe on RapidAPI and copy your app key. In an empty directory, run this with Bash or zsh and curl 7.76+. Paste the key at the hidden prompt. Keep it on your server and out of browser code and Git.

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

Open `invoice.pdf` and check for David and USD 299.00. On HTTP errors, inspect `invoice.response` before retrying. Another request may use another render.

### Use a client

After setting the environment variables above, open [examples](examples) in your local copy. Choose **one** command.

| Runtime | Command | Output |
|---|---|---|
| [Python 3](examples/client.py) | `python3 client.py html-to-pdf` | Itemized invoice PDF |
| [Node.js 20+](examples/client.mjs) | `node client.mjs template-to-image` | Social card WebP |
| [PHP 8 with cURL](examples/client.php) | `php client.php template-to-pdf` | Simple invoice PDF |
| [Bash with curl, jq and OpenSSL](examples/client.sh) | `bash client.sh html-to-image` | Order card PNG |

[All six operations](consumer.md#six-operations-in-four-languages) · [Import an n8n workflow](workflows.md#n8n) · [Customize a template](consumer.md#customize-a-template)

## Choose the input

| Input | PDF | Image |
|---|---|---|
| `html` with static CSS | [HTML to PDF](examples/html-to-pdf.json) | [HTML to image](examples/html-to-image.json) |
| `template` and matching `data` | [JSON to PDF](examples/template-to-pdf.json) | [JSON to image](examples/template-to-image.json) |

PDF defaults to A4 portrait. Images default to WebP. Use `"output":"json"` for Base64. Scripts are disabled. Render charts before submitting them. For private assets, embed images and use `"resource_mode":"inline"`.

Requests are limited to 1 MiB and responses to 5 MiB. Check [plan limits](consumer.md#limits-per-plan) for timeouts, HTML size and page counts. RapidAPI tracks Requests, Renders and bandwidth separately. Extra bandwidth may cost money even on BASIC.

## Troubleshooting and support

For 413 check the encoded size. For 422 compare the fields with the template JSON. For 429 check the plan and retry interval. For 504 simplify the layout and check external assets. [See error details](consumer.md#when-something-fails).

[Open an issue](https://github.com/zhulianmei/zlm-api/issues/new/choose) for bugs or feature requests. Include the endpoint, status and a minimal example using fictional data. Never post keys, private URLs or customer files. For private help, see [support and privacy](privacy.md).

[Terms of use](terms.md) · [Changelog](../CHANGELOG.md)
