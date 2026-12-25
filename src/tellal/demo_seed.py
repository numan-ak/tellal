"""Fills an empty install with a made-up leather workshop, six weeks of history and next week's plan,
so every screen has something real to show. Used by demo mode and the in-browser demo."""

from __future__ import annotations

import json
import random
import shutil
import time
from datetime import datetime, timedelta
from importlib import resources
from pathlib import Path
from typing import Any

from . import content, inbox
from .brand import Brand, Product, Rhythm, save_brand
from .clock import at, tz
from .db import Store
from .planner import plan_week
from .providers.demo import DemoProvider

FOLLOWERS = 2380

BRAND = Brand(
    name="Lale Deri Atölyesi",
    handle="lale.deri",
    sector="deri",
    city="Sakarya",
    description="Sakarya'da küçük bir atölye. Çanta, cüzdan ve kemerleri bitkisel tabaklanmış deriden elde dikiyoruz.",
    audience="25–45 yaş, el yapımı ve uzun ömürlü ürün sevenler, hediye arayanlar",
    tone="samimi",
    emoji=1,
    languages=["tr", "en"],
    usps=["Bitkisel tabaklanmış deri, el dikişi", "Her ürüne isim baskısı ücretsiz", "2 yıl dikiş garantisi"],
    products=[
        Product(name="Siyah Tote Çanta", price="3.950 TL"),
        Product(name="Taba Tote Çanta", price="3.950 TL"),
        Product(name="Taba Cüzdan", price="1.250 TL"),
        Product(name="Siyah Cüzdan", price="1.250 TL"),
        Product(name="Kahve Kemer", price="890 TL"),
        Product(name="Yeşil Kartlık", price="550 TL"),
    ],
    banned_words=["ucuz", "imitasyon"],
    brand_hashtag="lalederi",
    cta="whatsapp",
    whatsapp="0555 123 45 67",
    address="Serdivan, Sakarya",
    rhythm=Rhythm(posts_per_week=3, reels_per_week=2, stories_per_day=1),
    goals=["satis", "bilinirlik"],
)


BRAND_EN = BRAND.model_copy(
    update={
        "name": "Lale Leather Workshop",
        "handle": "lale.leather",
        "description": "A small workshop in Sakarya, Turkey. We hand-stitch bags, wallets and belts from vegetable-tanned leather.",
        "audience": "Ages 25–45, people who love handmade, long-lasting things, and gift hunters",
        "languages": ["en", "tr"],
        "usps": ["Vegetable-tanned leather, stitched by hand", "Free name embossing", "2-year stitching guarantee"],
        "products": [
            Product(name="Black Tote Bag", price="3,950 TL"),
            Product(name="Tan Tote Bag", price="3,950 TL"),
            Product(name="Tan Wallet", price="1,250 TL"),
            Product(name="Black Wallet", price="1,250 TL"),
            Product(name="Brown Belt", price="890 TL"),
            Product(name="Green Card Holder", price="550 TL"),
        ],
        "banned_words": ["cheap", "imitation"],
        "brand_hashtag": "laleleather",
    },
    deep=True,
)

# English titles, notes and tags of the demo photos and videos, by the Turkish text in the manifest.
MEDIA_EN = {
    "Siyah Tote Çanta": "Black Tote Bag",
    "Taba Tote Çanta": "Tan Tote Bag",
    "Bordo Tote Çanta": "Burgundy Tote Bag",
    "Taba Cüzdan": "Tan Wallet",
    "Siyah Cüzdan": "Black Wallet",
    "Kahve Kemer": "Brown Belt",
    "Yeşil Kartlık": "Green Card Holder",
    "Bej Kartlık": "Beige Card Holder",
    "Kahve Sırt Çantası": "Brown Backpack",
    "Deri Anahtarlık": "Leather Key Ring",
    "Kartlık": "Card Holder",
    "Hediye Paketi": "Gift Wrap",
    "Bitkisel tabaklanmış dana derisi. İç fermuarlı cep var. Laptop sığar (14 inç).": "Vegetable-tanned calf leather. Zipped inner pocket. Fits a 14-inch laptop.",
    "Kullandıkça rengi koyulaşır ve güzelleşir. Omuz askısı 60 cm.": "The colour deepens beautifully with use. Shoulder strap 60 cm.",
    "Sınırlı sayıda üretildi. Pirinç kilit.": "Made in a limited run. Brass lock.",
    "6 kart bölmesi, bozuk para gözü. El dikişi.": "6 card slots and a coin pocket. Hand-stitched.",
    "İnce yapı, arka cebe rahat sığar.": "Slim, fits easily in a back pocket.",
    "Tek parça deri, pirinç toka. Bel ölçüsüne göre kesilir.": "A single piece of leather with a brass buckle. Cut to your waist size.",
    "4 kart, ortada banknot bölmesi. İsim baskısı yapılabilir.": "4 cards with a banknote slot in the middle. Can be embossed with a name.",
    "Hafif ve ince. Kişiye özel harf baskısı.": "Light and slim. Personal initials on request.",
    "Günlük kullanım için. Dış cep, ayarlanabilir askılar.": "For everyday use. Outer pocket, adjustable straps.",
    "Atölyedeki kesimlerden kalan derilerle yapılır, israf olmaz.": "Made from workshop offcuts, so nothing goes to waste.",
    "Deri tek tek elde kesiliyor. Bir çanta yaklaşık iki gün sürüyor.": "Each piece of leather is cut by hand. One bag takes about two days.",
    "Altı renk seçeneği: siyah, taba, kahve, bordo, yeşil, bej. İsim baskısı ücretsiz.": "Six colours: black, tan, brown, burgundy, green, beige. Free name embossing.",
    "Her sipariş kutulu ve kurdeleli gönderilir. Not kartı eklenebilir.": "Every order ships boxed with a ribbon. A note card can be added.",
    "Kenar dikişi elde atılıyor. Her ilmek tek tek.": "The edge is stitched by hand. One stitch at a time.",
    "Yakın plan: doku, kilit ve iç cep.": "Close-up: texture, lock and inner pocket.",
    "Sipariş paketleniyor: kutu, kurdele, not kartı.": "An order being packed: box, ribbon, note card.",
    "Altı renk seçeneği. Hangisi sizin?": "Six colours. Which one is yours?",
}
TAGS_EN = {
    "canta": "bag",
    "cuzdan": "wallet",
    "kemer": "belt",
    "kartlik": "cardholder",
    "aksesuar": "accessory",
    "atolye": "workshop",
    "surec": "process",
    "renk": "colour",
    "paket": "packaging",
}
# Entries the app writes by itself; anything else means the visitor has started using the demo.
OWN_EVENTS = {"demo", "plan", "published", "token"}


def _demo_dir() -> Path:
    return Path(str(resources.files("tellal") / "demo_media"))


def import_demo_media(store: Store, media_dir: Path, lang: str = "tr") -> list[int]:
    src = _demo_dir()
    manifest = json.loads((src / "manifest.json").read_text(encoding="utf-8"))
    media_dir.mkdir(parents=True, exist_ok=True)
    if lang == "en":
        for m in manifest:
            m["title"], m["notes"] = MEDIA_EN[m["title"]], MEDIA_EN[m["notes"]]
            m["tags"] = [TAGS_EN[t] for t in m["tags"]]
    ids = []
    base = time.time() - 50 * 86400
    for i, m in enumerate(manifest):
        mid = store.add_media(
            kind=m["kind"],
            filename="",
            mime="image/jpeg" if m["kind"] == "image" else "video/mp4",
            width=m["width"],
            height=m["height"],
            duration=m.get("duration"),
            size=(src / m["file"]).stat().st_size,
            title=m["title"],
            notes=m["notes"],
            tags=m["tags"],
        )
        name = f"{mid}{Path(m['file']).suffix}"
        shutil.copyfile(src / m["file"], media_dir / name)
        if m.get("poster"):
            shutil.copyfile(src / m["poster"], media_dir / f"{mid}.poster.jpg")
        store.update_media(mid, filename=name, created=base + i * 3600)
        ids.append(mid)
    return ids


def untouched(store: Store) -> bool:
    """True while the visitor has only looked around, so the demo can be rebuilt without losing anything."""
    if any(e["kind"] not in OWN_EVENTS for e in store.events(500)):
        return False
    if len(store.media_list()) != len(json.loads((_demo_dir() / "manifest.json").read_text(encoding="utf-8"))):
        return False
    return all(p["updated"] - p["created"] < 1 for p in store.posts() if p["status"] in {"pending", "approved"})


def seed(
    store: Store,
    media_dir: Path,
    tz_name: str = "Europe/Istanbul",
    weeks: int = 6,
    now: float | None = None,
    lang: str = "tr",
) -> dict[str, Any]:
    if store.get("seeded"):
        return {"seeded": False}
    now = now or time.time()
    brand = BRAND_EN if lang == "en" else BRAND
    save_brand(store, brand)
    acc = store.upsert_account(
        "demo",
        "demo-1",
        username=brand.handle,
        name=brand.name,
        followers=FOLLOWERS,
        picture="",
        token="demo",
        token_expires=now + 60 * 86400,
    )
    import_demo_media(store, media_dir, lang)
    media = store.media_list()
    images = [m for m in media if m["kind"] == "image"]
    videos = [m for m in media if m["kind"] == "video"]
    rng = random.Random(7)
    prov = DemoProvider(tz_name, lang=lang)
    zone = tz(tz_name)
    today = datetime.fromtimestamp(now, zone).replace(hour=0, minute=0, second=0, microsecond=0)

    # Six weeks of history, with an uneven mix so the analysis has something to say.
    plan = [("post", 1, 12), ("reel", 2, 20), ("carousel", 3, 13), ("post", 4, 9), ("reel", 5, 21), ("post", 6, 19)]
    pillars = ["urun", "surec", "ipucu", "urun", "topluluk", "kanit", "urun", "surec"]
    pi = 0
    for w in range(weeks, 0, -1):
        for fmt, wd_off, hour in plan:
            day = today - timedelta(days=w * 7 - wd_off)
            h = hour + rng.choice([-1, 0, 0, 1])
            ts = at(day, max(8, min(22, h)), rng.choice([0, 10, 20, 30, 40]))
            if ts >= now - 3600:
                continue
            if fmt == "reel":
                ms = [rng.choice(videos)]
            elif fmt == "carousel":
                ms = rng.sample(images, 3)
            else:
                ms = [rng.choice(images)]
            pillar = "surec" if {"surec", "process"} & set(ms[0].get("tags") or []) else pillars[pi % len(pillars)]
            pi += 1
            if pillar == "kanit":
                pillar = "urun"
            d = content.generate(brand, ms, fmt, pillar, seed=pi)
            store.add_post(
                account_id=acc,
                format=fmt,
                media_ids=[m["id"] for m in ms],
                caption=d.caption,
                hashtags=d.hashtags,
                alt_text=d.alt_text,
                lang=lang,
                status="published",
                scheduled_at=ts,
                published_at=ts,
                remote_id=f"demo_hist_{pi}",
                source="plan",
                pillar=pillar,
                rationale=d.rationale,
                extra={"reel_script": d.reel_script, "carousel_slides": d.carousel_slides},
            )
        for k in range(7):
            day = today - timedelta(days=w * 7 - k)
            ts = at(day, 10, 15)
            if ts < now - 3600 and rng.random() < 0.7:
                m = rng.choice(images)
                d = content.generate(brand, [m], "story", "urun", seed=k + w * 10)
                store.add_post(
                    account_id=acc,
                    format="story",
                    media_ids=[m["id"]],
                    story_text="\n".join(d.story_frames),
                    lang=lang,
                    status="published",
                    scheduled_at=ts,
                    published_at=ts,
                    remote_id=f"demo_story_{w}_{k}",
                    source="plan",
                    pillar="urun",
                    extra={"story_frames": d.story_frames},
                )
    account = store.account(acc) or {}
    for p in store.posts(status="published"):
        store.save_insights(p["id"], **prov.simulate(p, FOLLOWERS, now))
    # Comments on the last week's posts
    for p in store.posts(status="published", since=now - 8 * 86400):
        if p["format"] == "story":
            continue
        for c in prov.comments(account, p["remote_id"], p["published_at"], count=rng.randint(1, 3)):
            if c["ts"] > now:
                continue
            intent = inbox.classify(c["text"])
            cid = store.add_comment(
                post_id=p["id"],
                remote_id=c["remote_id"],
                username=c["username"],
                text=c["text"],
                ts=c["ts"],
                intent=intent,
                status="spam" if intent == "spam" else "open",
            )
            if cid:
                store.update_comment(cid, reply_draft=inbox.draft_reply({**c, "intent": intent}, brand, p))
    store.put("last_refresh", {"insights": now, "comments": now, "tokens": now})

    # Next week, waiting for approval; and one approved post for later today so the scheduler has work.
    result = plan_week(store, brand, tz_name, start=today + timedelta(days=1), lang=lang, seed=11)
    m = images[0]
    d = content.generate(brand, [m], "post", "ipucu", seed=99)
    later = max(now + 2 * 3600, at(today, 20, 0))
    store.add_post(
        account_id=acc,
        format="post",
        media_ids=[m["id"]],
        caption=d.caption,
        hashtags=d.hashtags,
        alt_text=d.alt_text,
        lang=lang,
        status="approved",
        scheduled_at=later,
        source="plan",
        pillar="ipucu",
        rationale=d.rationale,
    )
    store.put("seeded", True)
    store.put("demo_lang", lang)
    store.log(
        "demo",
        "Demo hesap hazırlandı: Lale Deri Atölyesi (uydurma bir işletme)."
        if lang == "tr"
        else "Demo account ready: Lale Leather Workshop (a made-up business).",
    )
    return {"seeded": True, "planned": len(result["created"])}
