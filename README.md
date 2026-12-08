# Shophigh: AI E-Commerce Platform (Django)

A Django online store extended with:
- **natural-language product search**
- a **voice-assistant webhook** (Vapi)
- user accounts
- a **product analytics dashboard**

> **Built on open source.** The storefront, cart and order flow come from [ArRosid/django-ecommerce](https://github.com/ArRosid/django-ecommerce), a Django e-commerce template (`shop`, `cart`, `orders`, `products`). This repository adds the modules listed under **What I added**.

![Python](https://img.shields.io/badge/Python-Django-092E20?logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/DB-SQLite-003B57?logo=sqlite&logoColor=white)

## What I added

| App | What it does | Status |
|---|---|---|
| `ai_assistant` | **Natural-language search:** turns queries like "red shoes under 2000 rating 4" into price, colour, tag and rating filters (`services/nlp_engine.py`), wired into the shop search view. **Vapi voice webhook:** `/assistant/vapi-webhook/` takes a spoken query's payload and returns matching products and a spoken reply (`services/vapi.py`). | Working, rule-based (regex) |
| `accounts` | Registration, login, logout and profile pages | Working |
| `analytics` | Dashboard of product totals, availability and the top 10 most-viewed products, plus a JSON chart-data endpoint | Working |
| `camera_module` | Camera page (browser `getUserMedia`) and a `recognize_frame` endpoint that looks products up by a detected label | Prototype: the label is passed in; no image model yet |
| `three_d`, `theme` | Stubs for a 3D product viewer and theme switching | Not implemented |

Shop models were extended with view counts, ratings and JSON colour and tag fields to support search and analytics.

## Run locally

```bash
git clone https://github.com/mihira0512/ai-ecommerce-platform.git
cd ai-ecommerce-platform
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver          # http://127.0.0.1:8000
```

Set `DJANGO_SECRET_KEY` in your environment for anything beyond local testing; without it the app generates a random key on each start.

The Vapi webhook needs a public URL; `start_ngrok.py` opens an ngrok tunnel for local testing. Older setup notes are in [`docs/`](docs/).

## Screenshots (storefront from the base template)

| Product list | Cart | Checkout |
|---|---|---|
| ![Products](demo_pict/pict1.png) | ![Cart](demo_pict/pict2.png) | ![Checkout](demo_pict/pict3.png) |

## Next steps

- Replace the regex search with embedding-based semantic search.
- Connect `camera_module` to an image classifier.
- Add tests for the assistant and analytics endpoints.

**Author of the additions:** Mihira Puja · [LinkedIn](https://www.linkedin.com/in/mihira051214) · [GitHub](https://github.com/mihira0512)
