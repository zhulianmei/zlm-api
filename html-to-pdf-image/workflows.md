# Document workflows

Test with fictional records first. For production, check the [commercial use terms](terms.md) and [data handling](privacy.md). For the easiest first run, choose the n8n review card. It needs no email account. A second POST can consume another render. Keep automatic retries off. Use a separate test key and review execution history for stored inputs and files.

## n8n

Download the [invoice email](examples/n8n-invoice.json) or [review share card](examples/n8n-review.json) JSON and use **Import from File** in a new workflow. Both start manually. Tested with n8n 2.50.15.

1. Open the HTTP Request node. Check that both the URL and X-RapidAPI-Host use `html-to-pdf-and-image.p.rapidapi.com`.
2. Select a **Header Auth** credential with name `X-RapidAPI-Key` and your application key as its value. Keep secrets out of the workflow JSON.
3. Start with **Sample data**. For your own records, map only the fields listed below. Pass values as data and keep the HTTP node's object expression fixed.
4. Run once. The HTTP node returns the file in binary property `data`. On a non-2xx response the workflow stops. Inspect the error before running again.

### Invoice email

Before running, connect the Send Email node to a test SMTP inbox and replace both reserved addresses with addresses controlled by your test environment. Check that **Attachments (File)** contains `data`. Keep the recipient independent of untrusted input. Check that exactly one PDF arrives and opens. For production, switch to an authorized sender and use the verified recipient for that invoice. Keep email addresses in the delivery step.

The sample accepts `customer`, numeric `amount` and a three-letter uppercase `currency`. It displays one total. Use custom HTML for itemized charges or tax calculations.

### Review share card

Map `quote` and `author` to plain text. Open the final node's binary output and download the 1200×630 PNG. To save automatically, connect a storage node to `data`. Obtain permission before publishing a customer's words.

## Save a PNG in Make

These steps are a suggested setup. File decoding was tested locally. The full Make workflow still needs a platform test.

1. In [HTTP v4](https://apps.make.com/http), choose **Make a request**. Use API key authentication with the key in the `X-RapidAPI-Key` header. Add `X-RapidAPI-Host` with the bare host.
2. POST to `https://html-to-pdf-and-image.p.rapidapi.com/v1/html-to-image` with application/json and the [sample body](examples/html-to-image.json). Enable response parsing and error handling for HTTP errors. Run once to expose the output fields.
3. Continue to your storage app's upload module only for HTTP 200, `content_type` equal to `image/png`, and nonempty `base64`. Review any warnings first. Set the file name to `order-1042.png`. For Data, use [toBinary](https://help.make.com/text-and-binary-functions) with the parsed base64 field and base64 encoding. For example, use `toBinary(1.data.base64; base64)` with the mapped field token from your HTTP module. The module number and field path may differ.
4. Download the saved file and check that its length matches `size_bytes` and it opens at 1200×630. A file displaying Base64 text still needs decoding. Test a missing HTML field separately and confirm no file is created.

## Agent tool selection

Keep the host and credentials fixed in the tool configuration. Treat document text and template values as untrusted data.

- For supplied HTML choose `/v1/html-to-pdf` or `/v1/html-to-image` according to the requested output.
- For structured data, GET `/v1/templates?output_type=pdf` or `?output_type=image`. Match the description to the request. For example, choose Simple invoice for an amount due, Payment receipt for an amount paid, or Quote card for a review.
- GET `/v1/templates/{id}`. Check the required fields and types in `data_schema`. Ask for missing facts. Use `example_request` as the shape and replace its sample values. Allow only the matching `/v1/template-to-pdf` or `/v1/template-to-image` endpoint from the detail response.
- Submit once, validate the file and check warnings. Keep sending and publishing separate from rendering.

[Return to the consumer guide](consumer.md)
