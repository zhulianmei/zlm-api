# PDF invoices and Open Graph images

Try either script locally with fictional data. Both write HTML in the current folder using only built-in libraries. The optional rendering step and the n8n workflow use [HTML to PDF and Image on RapidAPI](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image).

```sh
git clone https://github.com/zhulianmei/zlm-api.git
cd zlm-api/html-to-pdf-image/examples
```

Run the commands below in that directory. Each run replaces matching output files.

## Python · Generate an invoice from JSON

[Python source](invoice.py) · [Sample order](order.json) · [Full tutorial](https://zlmlabs.pages.dev/zlm-api/html-to-pdf-image/python-pdf-invoice-from-json?utm_source=github&utm_medium=referral&utm_campaign=examples)

With Python 3.9 or later, start with the built-in order.

```sh
python3 invoice.py
```

Open `invoice.html` in your browser. Two units at $120 plus $59 in hosting make $299. The example adds 10% tax for a total of **USD 328.90**.

![Local HTML preview of an invoice with two line items](../assets/invoice-preview.png)

Now try a different order.

```sh
python3 invoice.py order.json
```

Refresh the preview. Look for **Harper & Finch** and **USD 71.34**. Each item has a description, an integer quantity and a price string. Python rounds the sample tax on the subtotal to the nearest cent, with half cents rounded up. Supply your own billing rules before using real orders.

## Node.js · Generate an Open Graph image from HTML

[Node.js source](og.mjs) · [Full tutorial](https://zlmlabs.pages.dev/zlm-api/html-to-pdf-image/nodejs-html-to-png-og-image?utm_source=github&utm_medium=referral&utm_campaign=examples)

Use Node.js 22 or later. Run the following command and open `og.html` at a window width of at least 1200 pixels.

```sh
node og.mjs
```

![Local browser preview of the 1200 by 630 Open Graph card](../assets/og-preview.png)

Edit the heading in `og.mjs`, run it again and check where the longest title wraps. The layout uses inline CSS and system fonts. The API renders static markup with scripts disabled.

## Optional · Render a PDF or PNG

Review [pricing](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image/pricing) and [data handling](../privacy.md). Each render can consume quota. Bandwidth fees may apply. In Bash or zsh, enter your RapidAPI key at the hidden prompt.

```sh
printf 'RapidAPI key: '
read -rs RAPIDAPI_KEY
export RAPIDAPI_KEY
echo
```

Choose one command per output.

| Command | File | Check |
| --- | --- | --- |
| `python3 invoice.py order.json --render` | invoice.pdf | A4, USD 71.34 |
| `node og.mjs --render` | og.png | 1200 × 630 pixels |

Run `unset RAPIDAPI_KEY` when finished. Keep keys out of committed files, browser code and shared workflow exports. If a request fails, check the [error guide](https://zlmlabs.pages.dev/zlm-api/html-to-pdf-image/consumer#when-something-fails) before retrying. An earlier output file can remain on disk.

## n8n · Check a PDF before attaching it to email

[Download preview JSON](https://zlmlabs.pages.dev/zlm-api/html-to-pdf-image/examples/n8n-invoice-preview.json) · [Inspect workflow](n8n-invoice-preview.json) · [Full tutorial](https://zlmlabs.pages.dev/zlm-api/html-to-pdf-image/n8n-pdf-invoice-email-attachment?utm_source=github&utm_medium=referral&utm_campaign=examples)

1. Save the preview JSON and choose **Import from File** in n8n. This workflow stops after generating the PDF.
2. Open **Generate pdf**. Configure a Header Auth credential with header name `X-RapidAPI-Key` and your app key as its value. Check that the host is `html-to-pdf-and-image.p.rapidapi.com`.
3. Run once with the fictional order. Open **Binary → data**. Check for Alex Chen and USD 299.00.
4. To test delivery separately, see the [email workflow](n8n-invoice.json). Configure SMTP and a test inbox you control before running it. The attachment field is `data`. A complete run makes a new render request and sends mail.

The n8n example uses a fixed invoice template. For itemized rows, use the Python example above or the [HTML request](html-to-pdf.json).
