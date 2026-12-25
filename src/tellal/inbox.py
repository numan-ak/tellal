"""Comments: sort them by intent and draft a reply. Nothing is sent without the owner's approval.

Complaints are never answered with a template; they are flagged so the owner deals with them in person.
Spam is suggested for hiding, not answered.
"""

from __future__ import annotations

import re
from typing import Any

from .brand import Brand

INTENTS = {
    "sikayet": r"gelmedi|bozuk|iade|şikayet|sikayet|rezalet|memnun değil|kötü|yanlış ürün|cevap vermiyorsunuz|dolandır|hasn.t arrived|never arrived|broken|refund|terrible",
    "spam": r"takipçi|takipci|profilime bak|kazan(mak)? ister|want more followers|check my profile|dm at kazan|bit\.ly|link in bio|promo|crypto|kripto",
    "fiyat": r"fiyat|kaç ?tl|kaç para|ne kadar|ücret|price|how much|cena|cijena|preț|pret",
    "stok": r"stok|beden|numara|renk|rengi|var mı|kaldı mı|size|colou?r|in stock",
    "siparis": r"sipariş|siparis|kargo|teslim|ödeme|kapıda|nasıl al|order|ship|delivery",
    "soru": r"\?|açık mı|saat kaç|adres|nerede|where|when",
    "ovgu": r"güzel|harika|bayıldım|süper|muhteşem|emeğinize|sağlık|tebrik|❤|😍|👏|🔥|love|beautiful|amazing|great work",
}
ORDER = ["sikayet", "spam", "fiyat", "siparis", "stok", "soru", "ovgu"]
LABELS = {
    "sikayet": "Şikâyet",
    "spam": "Spam",
    "fiyat": "Fiyat sorusu",
    "stok": "Stok / beden",
    "siparis": "Sipariş",
    "soru": "Soru",
    "ovgu": "Övgü",
    "diger": "Diğer",
}
LABELS_EN = {
    "sikayet": "Complaint",
    "spam": "Spam",
    "fiyat": "Price question",
    "stok": "Stock / size",
    "siparis": "Order",
    "soru": "Question",
    "ovgu": "Praise",
    "diger": "Other",
}


def classify(text: str) -> str:
    t = (text or "").lower()
    for k in ORDER:
        if re.search(INTENTS[k], t):
            return k
    return "diger"


def _contact(b: Brand) -> str:
    if b.primary_lang != "tr":
        return {
            "dm": "send us a DM and we'll help right away",
            "whatsapp": f"message us on WhatsApp ({b.whatsapp}) and we'll help right away"
            if b.whatsapp
            else "message us on WhatsApp and we'll help right away",
            "link": "all the details are at the link in our bio",
            "visit": "you can also see it in our shop",
            "call": f"you can reach us at {b.phone}" if b.phone else "you can reach us by phone",
        }[b.cta]
    return {
        "dm": "DM'den yazarsanız hemen yardımcı olalım",
        "whatsapp": f"WhatsApp'tan ({b.whatsapp}) yazarsanız hemen yardımcı olalım"
        if b.whatsapp
        else "WhatsApp'tan yazarsanız hemen yardımcı olalım",
        "link": "tüm detaylar biyografideki linkte",
        "visit": "mağazamızda da görebilirsiniz",
        "call": f"{b.phone} numarasından bize ulaşabilirsiniz" if b.phone else "telefonla bize ulaşabilirsiniz",
    }[b.cta]


def draft_reply(comment: dict[str, Any], brand: Brand, post: dict[str, Any] | None = None) -> str:
    intent = comment.get("intent") or classify(comment.get("text", ""))
    user = comment.get("username") or ""
    at = f"@{user} " if user else ""
    c = _contact(brand)
    price = ""
    if post and intent == "fiyat":
        cap = (post.get("caption") or "").lower()
        for p in brand.products:
            if p.price and p.name.lower() in cap:
                price = p.price
                break
    if brand.primary_lang != "tr":
        up = c[0].upper() + c[1:]
        return {
            "fiyat": f"{at}Hi! It's {price}. {up} 🙏" if price else f"{at}Hi! For the price and details, {c} 🙏",
            "stok": f"{at}Hi! For current colours and sizes, {c} 🙏",
            "siparis": f"{at}Hi! To order, {c}. We share shipping and payment options there too 🙏",
            "soru": f"{at}Hi! {up} 🙏",
            "ovgu": f"{at}Thank you so much, what a lovely comment 🤍",
            "diger": f"{at}Thank you! If you have a question, {c} 🙏",
            "sikayet": "",
            "spam": "",
        }[intent]
    return {
        "fiyat": f"{at}Merhaba! Fiyatı {price}. {c[0].upper() + c[1:]} 🙏"
        if price
        else f"{at}Merhaba! Fiyat ve detaylar için {c} 🙏",
        "stok": f"{at}Merhaba! Güncel renk ve beden durumu için {c} 🙏",
        "siparis": f"{at}Merhaba! Sipariş için {c}. Kargo ve ödeme seçeneklerini de oradan paylaşıyoruz 🙏",
        "soru": f"{at}Merhaba! {c[0].upper() + c[1:]} 🙏",
        "ovgu": f"{at}Çok teşekkür ederiz, ne güzel bir yorum 🤍",
        "diger": f"{at}Teşekkürler! Sorunuz olursa {c} 🙏",
        "sikayet": "",
        "spam": "",
    }[intent]
