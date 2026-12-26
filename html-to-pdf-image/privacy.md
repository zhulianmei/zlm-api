# How document data is handled

Requests pass through RapidAPI. Our service processes documents in the United States and returns the result in the response. Save the file when you receive it. There is no document library or download history. RapidAPI and external asset hosts may process data in other countries.

## Customer data

Send only the information you are authorized to use and need for the file. For example, an invoice can include a customer name and total while your email workflow keeps the delivery address. Leave credentials, payment card and bank details, government IDs and medical records out of documents, asset links and support messages.

## External assets

By default, the service can fetch public images, fonts and stylesheets. Their hosts see the requested URLs, including query strings, and the requesting IP address. The service does not forward your RapidAPI key or browser cookies. Embed assets and set `"resource_mode":"inline"` to prevent external downloads. Requests still pass through RapidAPI.

## Logs and retention

We use a subscriber identifier and plan to manage access and usage. For support, billing checks and usage analysis, we store request IDs, a keyed hash of the subscriber identifier, plan, endpoint, known template ID, output settings, timestamps, status and error codes, warning counts, processing times, byte counts, server delivery status and the usage we report to RapidAPI. These records are queued locally and stored in a database in the United States. We exclude submitted HTML, template values, credentials and file contents from these records. Gateway and server diagnostics may include IP addresses and request URLs. Keep customer data out of URL paths and query strings. Temporary data can exist during processing. Operational and diagnostic logs have no guaranteed deletion deadline. RapidAPI and your own workflow may keep separate records.

## Privacy and support

Contact us before sending data if you require a processing agreement or a specific deletion deadline. Use [Discussions](https://rapidapi.com/lzm-eapi/api/html-to-pdf-and-image/discussions) for general questions. For private support, email zlmlabs@outlook.com with the UTC time, endpoint, status and request ID. Omit documents, keys and private links.

See the [Rapid API Marketplace Privacy Notice](https://rapidapi.com/page/privacy) and [Terms of Service](https://rapidapi.com/page/terms) for the platform's own practices and conditions.

## Website analytics

We count website entries and clicks to RapidAPI by UTC day, source category, page category and destination type. We use a session storage value for the source category. The counter stores totals without visitor IDs, IP addresses or full URLs. Cloudflare Web Analytics also measures page views and performance.
