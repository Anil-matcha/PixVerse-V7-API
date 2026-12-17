# PixVerse V7 API

Python, JavaScript and curl examples for the PixVerse video API on Muapi, plus a tracker for PixVerse V7. **PixVerse V7 is not live on Muapi yet.** Everything below runs today against the live PixVerse V6 endpoints, and the request flow is the same one V7 will use.

[PixVerse V7 API landing page](https://muapi.ai/pixverse-v7) · [PixVerse API hub](https://muapi.ai/pixverse) · [API reference](https://muapi.ai/docs/api-reference) · [Playground](https://muapi.ai/playground/pixverse-v6-t2v) · [Create an API key](https://muapi.ai/access-keys)

## Related Projects

- [awesome-ai-video-models](https://github.com/Anil-matcha/awesome-ai-video-models) — model, API and price comparison list for AI video
- [AI-Video-API](https://github.com/Anil-matcha/AI-Video-API) — compare AI video endpoints on Muapi
- [Image-to-Video-API](https://github.com/Anil-matcha/Image-to-Video-API) — image-to-video endpoints on Muapi
- [Open-Generative-AI](https://github.com/Anil-matcha/Open-Generative-AI) — open-source generative media studio built on Muapi
- [muapi-cli](https://github.com/SamurAIGPT/muapi-cli) — call Muapi models from the terminal
- [Muse-Video-API](https://github.com/Anil-matcha/Muse-Video-API) — Meta Muse Video 2 examples: text, image and reference to video, plus edit and extend, with native audio ([landing page](https://muapi.ai/muse-video)).

## V7 status

| | |
|---|---|
| Muapi endpoint | None yet. Join the waitlist on the [landing page](https://muapi.ai/pixverse-v7). |
| Specs | PixVerse has not published official V7 specs that we can confirm, so none are listed here. |
| When it launches | The endpoint list, request fields, pricing and limits go on the landing page and in this README. |

## Live PixVerse endpoints to build on today

Endpoint names and fields below come from the Muapi model catalog. Check each model page for current pricing and limits before production use.

| Endpoint | Mode | Resolution | Duration |
|---|---|---|---|
| `pixverse-v6-t2v` | Text to video | 360p to 1080p | 1 to 15 s |
| `pixverse-v6-i2v` | Image to video | 360p to 1080p | 1 to 15 s |
| `pixverse-v6-max-text-to-video` | Text to video (Max tier) | 360p to 1080p | 1 to 15 s |

Common fields: `prompt` (required), `resolution`, `duration`, `generate_audio_switch`. Text-to-video also takes `aspect_ratio` (`16:9`, `9:16`, `1:1` and more). Image-to-video takes `images_list` (one image URL) and `thinking_type` (`auto`, `enabled`, `disabled`). V6 Max also takes `seed`.

## Quick start

Muapi is asynchronous: submit a JSON request, keep the returned `request_id`, then poll the result endpoint.

```bash
curl -X POST https://api.muapi.ai/api/v1/pixverse-v6-t2v \
  -H "Content-Type: application/json" \
  -H "x-api-key: $MUAPI_API_KEY" \
  -d '{
    "prompt": "A young woman sprints through a futuristic city as gravity shifts sideways, cars sliding across buildings, dynamic camera",
    "aspect_ratio": "16:9",
    "resolution": "720p",
    "duration": 5,
    "generate_audio_switch": false
  }'

curl https://api.muapi.ai/api/v1/predictions/$REQUEST_ID/result \
  -H "x-api-key: $MUAPI_API_KEY"
```

Runnable versions live in [`examples/`](examples):

```bash
export MUAPI_API_KEY=your_key
python3 examples/text_to_video.py "a cat surfing a wave at sunset"
node examples/text_to_video.mjs "a cat surfing a wave at sunset"
```

Set `MODEL` to switch endpoints, for example `MODEL=pixverse-v6-max-text-to-video`. When a V7 endpoint ships, it will be a one-variable change.

## Resources

- Landing page: <https://muapi.ai/pixverse-v7>
- PixVerse API hub: <https://muapi.ai/pixverse>
- AI video API comparison: <https://muapi.ai/ai-video-api>
