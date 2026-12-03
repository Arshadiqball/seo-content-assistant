"""Draft SEO fields for one service page."""
from __future__ import annotations

def page(service: str, keywords: list[str]) -> dict:
    if not service.strip() or not keywords or not keywords[0].strip():
        raise ValueError("service and a keyword are required")
    keyword = keywords[0].strip()
    title = f"{service.strip()} | {keyword}"[:60]
    meta = f"See how {service.strip()} covers {keyword}, what is included, and how to book."[:160]
    faqs = [f"What is included in {service.strip()}?", f"How does {keyword} fit {service.strip()}?"]
    return {"title": title, "meta": meta, "faqs": faqs, "keywords": keywords}

def main() -> None:
    print(page("Airport parking", ["Gatwick parking"])["title"])

if __name__ == "__main__":
    main()
