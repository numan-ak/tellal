"""Brand profile: who the business is, how it talks, what it sells, how often it posts."""

from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

Lang = Literal["tr", "en", "sr", "ro", "hr"]
Tone = Literal["samimi", "profesyonel", "eglenceli", "zarif", "sade"]

SECTORS: dict[str, dict[str, list[str] | str]] = {
    "kafe": {"label": "Kafe / restoran", "tags": ["kahve", "kafe", "tatlı", "kahvaltı"], "noun": "lezzet"},
    "giyim": {"label": "Giyim / moda", "tags": ["moda", "kombin", "stil", "yenisezon"], "noun": "parça"},
    "deri": {"label": "Deri / kürk / çanta", "tags": ["deri", "deriçanta", "elyapımı", "hakikideri"], "noun": "parça"},
    "guzellik": {"label": "Güzellik / kuaför", "tags": ["güzellik", "bakım", "saç", "makyaj"], "noun": "bakım"},
    "elyapimi": {"label": "El yapımı / atölye", "tags": ["elyapımı", "elişi", "tasarım", "atölye"], "noun": "ürün"},
    "ev": {"label": "Ev / dekorasyon", "tags": ["dekorasyon", "evdekorasyonu", "evim", "tasarım"], "noun": "ürün"},
    "gida": {"label": "Gıda üreticisi", "tags": ["doğal", "yöresel", "lezzet", "evyapımı"], "noun": "lezzet"},
    "spor": {"label": "Spor / sağlıklı yaşam", "tags": ["spor", "antrenman", "fitness", "hareket"], "noun": "program"},
    "hizmet": {"label": "Hizmet / danışmanlık", "tags": ["hizmet", "danışmanlık", "çözüm", "destek"], "noun": "hizmet"},
    "diger": {"label": "Diğer", "tags": ["yeni", "keşfet"], "noun": "ürün"},
}

SECTORS_EN: dict[str, dict[str, list[str] | str]] = {
    "kafe": {"label": "Cafe / restaurant", "tags": ["coffee", "cafe", "dessert", "breakfast"]},
    "giyim": {"label": "Clothing / fashion", "tags": ["fashion", "outfit", "style", "newseason"]},
    "deri": {"label": "Leather / fur / bags", "tags": ["leather", "leatherbag", "handmade", "realleather"]},
    "guzellik": {"label": "Beauty / hairdresser", "tags": ["beauty", "skincare", "hair", "makeup"]},
    "elyapimi": {"label": "Handmade / workshop", "tags": ["handmade", "handcrafted", "design", "workshop"]},
    "ev": {"label": "Home / decoration", "tags": ["decor", "homedecor", "myhome", "design"]},
    "gida": {"label": "Food producer", "tags": ["natural", "local", "tasty", "homemade"]},
    "spor": {"label": "Sports / healthy living", "tags": ["sport", "workout", "fitness", "movement"]},
    "hizmet": {"label": "Services / consulting", "tags": ["service", "consulting", "solution", "support"]},
    "diger": {"label": "Other", "tags": ["new", "discover"]},
}


def sector_info(key: str, lang: str = "tr") -> dict[str, list[str] | str]:
    """Label and hashtags of a sector. Turkish and English are written out; other languages use the English tags."""
    bank = SECTORS if lang == "tr" else SECTORS_EN
    return bank.get(key, bank["diger"])


class Product(BaseModel):
    name: str
    price: str = ""
    notes: str = ""


class Rhythm(BaseModel):
    posts_per_week: int = Field(3, ge=0, le=14)
    reels_per_week: int = Field(3, ge=0, le=14)
    stories_per_day: int = Field(1, ge=0, le=6)
    # Hours (local time) the business never wants anything published.
    quiet_start: int = Field(23, ge=0, le=23)
    quiet_end: int = Field(8, ge=0, le=23)


class Brand(BaseModel):
    name: str = "Markam"
    handle: str = ""
    sector: str = "diger"
    city: str = ""
    description: str = ""
    audience: str = ""
    tone: Tone = "samimi"
    emoji: int = Field(1, ge=0, le=2)
    languages: list[Lang] = Field(default_factory=lambda: ["tr"])
    usps: list[str] = Field(default_factory=list)
    products: list[Product] = Field(default_factory=list)
    banned_words: list[str] = Field(default_factory=list)
    brand_hashtag: str = ""
    cta: Literal["dm", "whatsapp", "link", "visit", "call"] = "dm"
    whatsapp: str = ""
    phone: str = ""
    address: str = ""
    link: str = ""
    rhythm: Rhythm = Field(default_factory=Rhythm)
    ai_label_default: bool = False
    goals: list[Literal["satis", "bilinirlik", "topluluk"]] = Field(default_factory=lambda: ["satis"])

    @property
    def primary_lang(self) -> str:
        return self.languages[0] if self.languages else "tr"


def load_brand(store) -> Brand:  # noqa: ANN001 - Store from db
    data = store.get("brand")
    return Brand.model_validate(data) if data else Brand()


def save_brand(store, brand: Brand) -> None:  # noqa: ANN001
    store.put("brand", brand.model_dump())


def bio_suggestions(b: Brand) -> list[str]:
    """Instagram bios are at most 150 characters. The API cannot change them, so these are for copying."""
    tr = b.primary_lang == "tr"
    sector = str(sector_info(b.sector, b.primary_lang)["label"]).split(" / ")[0]
    usp = b.usps[0] if b.usps else (b.description.split(".")[0] if b.description else sector)
    where = f"📍 {b.city}" if b.city else ""
    wa = f": {b.whatsapp}" if b.whatsapp else ""
    phone = f": {b.phone}" if b.phone else ""
    cta = {
        "dm": "💬 Sipariş için DM" if tr else "💬 DM to order",
        "whatsapp": ("📲 WhatsApp ile sipariş" if tr else "📲 Order on WhatsApp") + wa,
        "link": "🔗 Tüm ürünler aşağıda" if tr else "🔗 All products below",
        "visit": "🕘 Mağazamıza bekleriz" if tr else "🕘 Come and visit us",
        "call": ("📞 Bilgi için arayın" if tr else "📞 Call us") + phone,
    }[b.cta]
    tag = f"#{b.brand_hashtag}" if b.brand_hashtag else ""
    own = b.sector in {"elyapimi", "gida", "deri"}
    if tr:
        promise = "Kendi üretimimiz, özenle hazırlanır" if own else "Size özel çözümler"
    else:
        promise = "Made by us, with care" if own else "Made to fit you"
    weekly = "Her hafta yeni ürünler" if tr else "New pieces every week"
    raw = [
        "\n".join(x for x in [usp, where, cta] if x),
        "\n".join(x for x in [f"{sector} · {b.city}" if b.city else sector, f"✨ {usp}", cta, tag] if x),
        "\n".join(x for x in [f"{b.name}: {usp}", weekly, cta] if x),
        "\n".join(x for x in [usp, promise, where] if x),
    ]
    out: list[str] = []
    for r in raw:
        r = r.strip()
        if len(r) > 150:
            r = r[:147].rstrip() + "…"
        if r and r not in out:
            out.append(r)
    return out
