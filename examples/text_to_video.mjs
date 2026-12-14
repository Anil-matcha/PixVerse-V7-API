// Usage: MUAPI_API_KEY=... [MODEL=pixverse-v6-t2v] node text_to_video.mjs "your prompt"
const BASE = "https://api.muapi.ai/api/v1";
const headers = { "x-api-key": process.env.MUAPI_API_KEY, "Content-Type": "application/json" };
const model = process.env.MODEL || "pixverse-v6-t2v";
const prompt = process.argv[2] || "A paper boat drifting down a rainy city street, cinematic";

const submit = await fetch(`${BASE}/${model}`, {
  method: "POST",
  headers,
  body: JSON.stringify({ prompt, aspect_ratio: "16:9", resolution: "720p", duration: 5 }),
});
if (!submit.ok) throw new Error(await submit.text());
const { request_id } = await submit.json();
console.log("request_id:", request_id);

for (;;) {
  const res = await (await fetch(`${BASE}/predictions/${request_id}/result`, { headers })).json();
  console.log("status:", res.status);
  if (res.status === "completed") { console.log(res.outputs); break; }
  if (res.status === "failed") throw new Error(JSON.stringify(res));
  await new Promise((r) => setTimeout(r, 5000));
}
