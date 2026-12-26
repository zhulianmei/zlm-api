import { readFile, writeFile } from "node:fs/promises";

const op = process.argv[2];
const { RAPIDAPI_HOST: host, RAPIDAPI_KEY: key } = process.env;
if (!host || !key) throw new Error("Set RAPIDAPI_HOST and RAPIDAPI_KEY");
const query = ["templates", "templates/invoice-01"].includes(op);
async function request(path, body) {
  const response = await fetch(`https://${host}${path}`, {
    method: body === undefined ? "GET" : "POST",
    headers: { "X-RapidAPI-Host": host, "X-RapidAPI-Key": key, "Content-Type": "application/json" },
    body,
    redirect: "error",
    signal: AbortSignal.timeout(35000)
  });
  if (response.status !== 200) throw new Error(`HTTP ${response.status} ${await response.text()}`);
  return response;
}

let r;
if (op === "custom-invoice") {
  const detail = await (await request("/v1/templates/invoice-01?include_html=true")).json();
  const body = detail.html_example_request;
  if (!body) throw new Error("This API version does not provide editable HTML.");
  body.html = body.html.replace("Amount due", "Balance due").replaceAll("#008377", "#2455a4");
  r = await request(detail.html_endpoint, JSON.stringify(body));
} else {
  r = await request(`/v1/${op}`, query ? undefined : await readFile(op + ".json"));
}
if (query) {
  console.log(JSON.stringify(await r.json(), null, 2));
} else {
  const type = r.headers.get("content-type").split(";")[0];
  const json = type === "application/json" ? await r.json() : null;
  const data = json ? Buffer.from(json.base64, "base64") : Buffer.from(await r.arrayBuffer());
  const warning = json ? json.warnings.join(" ") : r.headers.get("x-doc-warnings");
  if (warning) console.warn("Check resources", warning);
  const ext = {"application/pdf":"pdf","image/png":"png","image/jpeg":"jpeg","image/webp":"webp"}[json?.content_type ?? type];
  if (!ext) throw new Error("Unexpected file type");
  await writeFile(op + "." + ext, data);
  console.log(op + "." + ext);
}
