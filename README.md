# CC Prompt Galaxy

[Discover](https://ccprompt.com/en/) · [Picks](https://ccprompt.com/en/featured/) · [Learn](https://ccprompt.com/en/learn/) · [Notes](https://ccprompt.com/en/articles.html) · [API](https://ccprompt.com/en/xixi-api.html) · [中文说明](README_ZH.md)

**See what makes an image work. Write a prompt of your own.**

[CC Prompt (西西提示词)](https://ccprompt.com/en/) is a bilingual library of **50,000+ AI image and video references**. Search by describing a scene, read an editor’s take on a composition, or follow three numbered details from an image to a complete prompt.

## Why describe the table when you’re trying to draw glass?

<a href="https://ccprompt.com/en/learn/jimeng_7630074390868167987/">
  <picture>
    <source media="(max-width: 650px)" srcset="docs/images/glass-lesson-en-mobile.png">
    <img src="docs/images/glass-lesson-en.png" alt="Three annotations point to the splash just inside the rim, the curved stripes visible through the glass, and a streak of gold in the shadow on the table.">
  </picture>
</a>

Try replacing “crystal-clear glass” with something you can point to in the picture.

> Sunlight passes through the thick base of the glass. A thin streak of amber light cuts through the oval shadow on the wooden table.

Now swap the glass for a perfume bottle. Keep the table and the backlight. Does the streak of light change shape to match the new base?

[Open the full prompt and checklist →](https://ccprompt.com/en/learn/jimeng_7630074390868167987/) · [Compare two ways to describe glass](https://ccprompt.com/en/articles/light-through-glass/)

## Pick another detail to study

<table>
  <tr>
    <td width="33%" align="center" valign="top">
      <a href="https://ccprompt.com/en/item/jimeng_7624319188508691758?view=featured"><img src="https://media.ccprompt.com/data/thumbnails/images/fine-brush-chinese-painting-cat-chasing-butterflies-c05d68ed4c83.jpg" height="152" alt="A cat watching a butterfly"><br><strong>Where is the cat looking?</strong></a>
      <br><sub>Follow the empty space between the cat and the butterfly.</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://ccprompt.com/en/learn/ccp_2bedc0f0da9f2e98cd170af6dba43d1d/"><img src="https://media.ccprompt.com/data/thumbnails/images/brand-x-sneakers-prod-matchmaker-e4a72ab9ed49.jpg" height="152" alt="Four sneaker studies"><br><strong>Which detail gets a close-up?</strong></a>
      <br><sub>Show three side views, then zoom in on the heel.</sub>
    </td>
    <td width="33%" align="center" valign="top">
      <a href="https://ccprompt.com/en/articles/plan-camera-movement/"><img src="https://media.ccprompt.com/data/thumbnails/videos/girl-rides-paper-lantern-fish-over-ancient-town-5889601ed0d8.jpg" height="152" alt="A flight over a town on a paper lantern fish"><br><strong>How do shots connect?</strong></a>
      <br><sub>Plan a 15-second flight over the rooftops.</sub>
    </td>
  </tr>
</table>

## Explore CC Prompt

- **[Discover](https://ccprompt.com/en/)** · Search in everyday language, such as “streetlights reflected in puddles after rain.” Open a result to read the original prompt and any available author and source credits. Sign in to save favorites.
- **[Editor’s picks](https://ccprompt.com/en/featured/)** · Read a short critique of each work. See how a patch of empty space or a change in color guides your eye, then expand the example prompt.
- **[Learn from images](https://ccprompt.com/en/learn/)** · Follow the three markers on an image. Each lesson includes a complete prompt, the reasoning behind it, and details to check in your result.
- **[CC Prompt Notes](https://ccprompt.com/en/articles.html)** · Explore longer articles on subjects such as product photography. For a quick exercise, [compare two forest scenes](https://ccprompt.com/en/articles/paint-firefly-trails/) and change one line to make fireflies hover or dart through the trees.

Browse the public gallery for free on desktop or mobile. Take a prompt into your preferred image or video generator to try it out.

## Search from an app or agent

Send a natural-language query to `POST https://ccprompt.com/api/v1/search`. The API supports image and video filters and pagination. Store your Bearer key in the server-side environment variable `CCPROMPT_API_KEY`. Check the [API docs](https://ccprompt.com/en/xixi-api.html) for access and rate limits.

```sh
python examples/search_prompts.py "neon reflections in puddles at night" --media-type image --limit 6
```

When displaying results, keep each work’s detail link and any author credit. End each nonempty set with a [source line](https://ccprompt.com/en/xixi-api.html#api-doc-attribution) that links the site name and full URL.

[Quickstart](docs/API_QUICKSTART.md) · [Python example](examples/search_prompts.py) · [OpenAPI](https://ccprompt.com/xixi-api-openapi.json) · [Prompt index](https://ccprompt.com/en/prompts/) · [llms.txt](https://ccprompt.com/llms.txt)

## About this repository

This repository contains the project introduction, lesson screenshots and an API example. The website backend, collection scripts, database and full media archive remain private. Creators and rights holders retain their rights to the original works and prompts. This repository grants no open-source license to the media, prompts or dataset. Please do not mirror or redistribute the collection.

For corrections or removal requests, email [support@ccprompt.com](mailto:support@ccprompt.com) with the work’s URL and a description of the issue.

[About](https://ccprompt.com/en/about.html) · [Contact](https://ccprompt.com/en/contact.html) · [Terms](https://ccprompt.com/en/terms.html) · [Changelog](CHANGELOG.md)
