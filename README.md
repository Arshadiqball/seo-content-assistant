# SEO Content Assistant

An SEO draft for a service page. The title and meta description stay inside the usual length limits.

Draft a service-page title, meta description, and FAQ from the keywords you want to rank for.

## Features

- At least one keyword is required.
- The title is at most 60 characters.
- The meta description is at most 160 characters.
- Two FAQ questions are returned from the service and the first keyword.

## Quick start

```bash
python seo_content_assistant.py
python test_seo_content_assistant.py
```

## Example

```python
from seo_content_assistant import page
print(len(page('Airport parking', ['Gatwick parking'])['title']) <= 60)
```

## How it fits together

The title puts the service first and the keyword second, then cuts at 60 characters. The FAQ is a prompt for a writer, not a claim that the page already ranks.

## Limits

This does not crawl Google or publish the page. Check the draft against the live site before it goes up.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys, and it does not promise revenue.

## License

MIT
