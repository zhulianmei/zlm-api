# ZLM API · HTML to PDF and Image

Turn HTML and CSS or JSON data into PDFs, PNGs, JPEGs and WebP images without hosting headless Chrome.

**[100 renders per month on the $0 BASIC plan](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image/pricing)** · RapidAPI bills bandwidth overages separately.

## Try it without signing up

**[HTML to PDF](https://zlmlabs.com/tools/html-to-pdf?utm_source=github&utm_medium=referral&utm_campaign=examples&utm_content=html)** · [Markdown to PDF](https://zlmlabs.com/tools/markdown-to-pdf?utm_source=github&utm_medium=referral&utm_campaign=examples&utm_content=markdown) · [Invoice generator](https://zlmlabs.com/tools/invoice-generator?utm_source=github&utm_medium=referral&utm_campaign=examples&utm_content=invoice) · [Social Card Studio](https://zlmlabs.com/tools/social-card?design=studio-wave-01&utm_source=github&utm_medium=referral&utm_campaign=examples&utm_content=wave)

<table>
<tr>
<td width="35%" align="center"><a href="https://zlmlabs.com/tools/invoice-generator?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=examples&amp;utm_content=invoice"><img src="html-to-pdf-image/assets/itemized-invoice.png" alt="Create an invoice. Sample A4 invoice with two items, tax and a total of USD 328.90."></a></td>
<td width="65%" align="center"><a href="https://zlmlabs.com/tools/social-card?design=studio-wave-01&amp;utm_source=github&amp;utm_medium=referral&amp;utm_campaign=examples&amp;utm_content=wave"><img src="html-to-pdf-image/gallery/studio-wave-01.webp" alt="Edit the Wave social card in Studio"></a></td>
</tr>
<tr>
<td align="center"><strong>Invoice</strong><br><a href="html-to-pdf-image/assets/itemized-invoice.pdf">PDF</a> · <a href="html-to-pdf-image/examples/html-to-pdf.json">JSON</a></td>
<td align="center"><strong>Wave social card</strong><br><a href="html-to-pdf-image/gallery/studio-wave-01.webp">WebP</a> · <a href="html-to-pdf-image/gallery/studio-wave-01.json">JSON</a></td>
</tr>
</table>

## Generate a PDF with curl

Choose a [RapidAPI plan](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image/pricing) and set `RAPIDAPI_KEY` in your shell. This request uses one render for a [simple invoice](html-to-pdf-image/gallery/invoice-01.pdf) with a single total of **USD 299.00**.

```sh
host=html-to-pdf-and-image.p.rapidapi.com
curl -fsS "https://$host/v1/template-to-pdf" \
  -H "X-RapidAPI-Key: ${RAPIDAPI_KEY:?Set RAPIDAPI_KEY first}" \
  -H "X-RapidAPI-Host: $host" \
  -H 'Content-Type: application/json' \
  -d '{"template":"invoice-01","data":{"customer":"David","amount":299,"currency":"USD"}}' \
  -o invoice.pdf
```

If curl reports an HTTP error, [look up the status code](html-to-pdf-image/consumer.md#when-something-fails) before retrying.

For line items and tax, send the [itemized invoice request](html-to-pdf-image/examples/html-to-pdf.json) to `/v1/html-to-pdf` instead.

[Python](html-to-pdf-image/examples/client.py) · [Node.js](html-to-pdf-image/examples/client.mjs) · [PHP](html-to-pdf-image/examples/client.php) · [Bash](html-to-pdf-image/examples/client.sh) · [n8n](html-to-pdf-image/workflows.md#n8n) · [Make](html-to-pdf-image/workflows.md#save-a-png-in-make)

## [Explore 32 templates](html-to-pdf-image/gallery/README.md)

Start with a receipt, certificate or report. For social posts and product announcements, use a card template or convert your own HTML to PNG or WebP.

[![PDF invoice, receipt, certificate and report above quote, social, product and notification cards](html-to-pdf-image/gallery/overview.png)](html-to-pdf-image/gallery/README.md)

## Run locally without an API key

Both examples write HTML using built-in libraries. [Follow the setup guide](html-to-pdf-image/examples/README.md) and open the output in your browser.

- **[Python invoice](html-to-pdf-image/examples/invoice.py)** — Run `python3 invoice.py order.json` with the [sample order](html-to-pdf-image/examples/order.json). Check that `invoice.html` shows **USD 71.34**.
- **[Node.js Open Graph image](html-to-pdf-image/examples/og.mjs)** — Run `node og.mjs` and open `og.html` to check how the headline fits a 1200 × 630 card.

## Automate with n8n or Make

Save the **[n8n preview workflow](https://raw.githubusercontent.com/zhulianmei/zlm-api/main/html-to-pdf-image/examples/n8n-invoice-preview.json)** as a JSON file. If it opens in your browser, right-click the link and choose **Save Link As**.

In n8n, choose **Import from File** and select the saved workflow. Add your RapidAPI key as a Header Auth credential. Run once to inspect the PDF attachment without sending an email.

[View workflow JSON](html-to-pdf-image/examples/n8n-invoice-preview.json) · [Send an invoice with n8n](html-to-pdf-image/workflows.md#invoice-email) · [Save a PNG in Make](html-to-pdf-image/workflows.md#save-a-png-in-make)

## Docs and support

[API guide](html-to-pdf-image/consumer.md) · [OpenAPI](html-to-pdf-image/openapi.json) · [Pricing and limits](html-to-pdf-image/consumer.md#limits-per-plan) · [Data handling](html-to-pdf-image/privacy.md) · [Terms of use](html-to-pdf-image/terms.md)

[ZLM Labs](https://zlmlabs.com/zlm-api/?utm_source=github&utm_medium=referral&utm_campaign=examples) · [Changelog](CHANGELOG.md) · [Report an issue](https://github.com/zhulianmei/zlm-api/issues)

Maintained by [@zhulianmei](https://github.com/zhulianmei). Use fictional data in public issues. Keep credentials, private links and customer documents out of posts.
