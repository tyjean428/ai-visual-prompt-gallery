# CC Prompt Search API Quickstart

[English README](../README.md) · [中文说明](../README_ZH.md)

Search the CC Prompt Galaxy image and video prompt library with natural language. This API retrieves references; it does not generate new images or videos.

## Before you start

Read the [live API documentation](https://ccprompt.com/en/xixi-api.html), sign in to the site and create an API key. Check the current access requirements, quotas and limits there. Free public gallery browsing does not imply unlimited API access.

- Endpoint: `POST https://ccprompt.com/api/v1/search`
- Authentication: `Authorization: Bearer YOUR_API_KEY`
- Content type: `application/json`
- Contract: [OpenAPI specification](https://ccprompt.com/xixi-api-openapi.json)

Keep the key in a server-side environment variable. Never commit it to a repository or embed it in a public browser bundle.

## Python example

The [example client](../examples/search_prompts.py) uses only the Python standard library. Python 3.9 or newer is sufficient; no packages need installing.

Set `CCPROMPT_API_KEY` in your environment, then run:

```sh
python examples/search_prompts.py "cinematic rainy street, backlit silhouette" --media-type image --limit 6
```

On Windows, `py -3` can be used instead of `python`:

```powershell
$env:CCPROMPT_API_KEY="YOUR_API_KEY"
py -3 examples/search_prompts.py "warm interior with soft window light" --media-type image --limit 6
```

To search videos or another results page:

```sh
python examples/search_prompts.py "slow camera movement, product reveal" --media-type video --limit 6 --page 2
```

Omit `--media-type` to search across the supported media types. Run `python examples/search_prompts.py --help` to see the options; help does not require a key or make a request.

## HTTP request

For a POSIX shell with `CCPROMPT_API_KEY` already configured:

```sh
curl --fail-with-body https://ccprompt.com/api/v1/search \
  -H "Authorization: Bearer ${CCPROMPT_API_KEY}" \
  -H "Content-Type: application/json" \
  --data '{"query":"cinematic rainy street, backlit silhouette","mediaType":"image","limit":6,"page":1}'
```

| Field | Required | Meaning |
| --- | --- | --- |
| `query` | Yes | Natural-language description of the visual idea |
| `mediaType` | No | `image` or `video`; omit for a mixed search |
| `limit` | No | Results per page, from 1 to 50; the API default is 20 |
| `page` | No | Page number, starting at 1 |

## Working with results

The JSON response includes `ok`, `query`, pagination fields and a `results` array. Individual results may provide `id`, `mediaType`, `title`, `prompt`, `imageUrl`, `thumbnailUrl`, `videoUrl`, `detailUrl`, attribution and relevance information. Use the current OpenAPI schema for field definitions, and handle absent media or metadata fields.

Use `detailUrl` to open the full reference with its surrounding context. Media links and search results do not grant ownership or unrestricted redistribution rights.

Typical error statuses are `400` for invalid input, `401` for missing or invalid credentials, `429` for a rate limit and `500` for a server error. Avoid repeatedly retrying authentication failures; honor limits and use bounded retries for transient failures.

## 中文接入提示

先查看[中文 API 文档](https://ccprompt.com/xixi-api.html)，登录网站并创建 API Key，再通过环境变量 `CCPROMPT_API_KEY` 配置密钥。示例支持自然语言查询、图片或视频筛选、每页数量与分页；不填写媒体类型时搜索全部支持的类型。

该接口返回图库参考，不负责生成图片或视频。公开图库免费浏览与 API 的额度、限流规则是两回事，具体以当前 API 文档为准。返回的媒体和提示词仍受原作者及相关权利约束，请勿据此批量镜像图库。

Documentation checked against the public OpenAPI schema on **2026-10-21**. The requests above are usage examples, not a record of a live authenticated test.
