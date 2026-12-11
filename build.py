#!/usr/bin/env python3
"""Build the How To static site from data/guides.json.

Usage: python3 build.py
Reads data/guides.json and renders:
  index.html, en/index.html,
  guides/ar/<slug>.html, guides/en/<slug>.html
Plain Python only, no external dependencies.
"""
import html
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "guides.json")

DESC_AR = "موقع How To معمول للإنسان البسيط. هنا هتلاقي إجابات بسيطة وواضحة لأسئلة يومك العادي: إزاي تصلّح حاجة بايظة في البيت، إزاي تفهم حاجة بتشتغل إزاي، وإزاي تتعامل مع المواقف اللي بتقابلك كل يوم. خطوات سهلة، من غير تعقيد، عشان يومك يبقى أسهل وأفضل."
DESC_EN = "How To is a website for the ordinary person. Here you'll find simple, clear answers to the questions of your everyday life: how to fix something broken at home, how things around you work, and how to handle the small situations you face every day. Easy steps, no complications — to make your day easier and better."

BOOKS_URL = "https://books-31i.pages.dev"
BRAND_URL = "https://hisham-6wn.pages.dev"
BLOG_URL = "https://hisham.heshamrabea.com"


def esc(s):
    return html.escape(s, quote=True)


def header(lang):
    if lang == "ar":
        return ('<header class="site-header"><div class="container">'
                '<a class="brand" href="{home}">How To | إزاي تعمل</a>'
                '<a class="lang-switch" href="{other}">English</a>'
                '</div></header>').format(home="index.html", other="en/index.html")
    return ('<header class="site-header"><div class="container">'
            '<a class="brand" href="{home}">How To | إزاي تعمل</a>'
            '<a class="lang-switch" href="{other}">عربي</a>'
            '</div></header>').format(home="index.html", other="../index.html")


def header_guide(lang, slug):
    if lang == "ar":
        return ('<header class="site-header"><div class="container">'
                '<a class="brand" href="../../index.html">How To | إزاي تعمل</a>'
                '<a class="lang-switch" href="../en/{s}.html">English</a>'
                '</div></header>').format(s=slug)
    return ('<header class="site-header"><div class="container">'
            '<a class="brand" href="../../en/index.html">How To | إزاي تعمل</a>'
            '<a class="lang-switch" href="../ar/{s}.html">عربي</a>'
            '</div></header>').format(s=slug)


def footer(lang):
    if lang == "ar":
        return ('<footer class="site-footer"><div class="container">'
                '<p><a href="{books}">كتب مجانية</a> · <a href="{brand}">موقعي</a></p>'
                '<p class="credit">تصميم: <a href="{blog}">هشام رمضان</a></p>'
                '<p class="copy">© 2026 How To</p>'
                '</div></footer>').format(books=BOOKS_URL, brand=BRAND_URL, blog=BLOG_URL)
    return ('<footer class="site-footer"><div class="container">'
            '<p><a href="{books}">Free books</a> · <a href="{brand}">My website</a></p>'
            '<p class="credit">Designed by <a href="{blog}">Hisham Ramadan</a></p>'
            '<p class="copy">© 2026 How To</p>'
            '</div></footer>').format(books=BOOKS_URL, brand=BRAND_URL, blog=BLOG_URL)


def page(lang, title, desc, css_path, body):
    direction = "rtl" if lang == "ar" else "ltr"
    return ('<!DOCTYPE html>\n<html lang="{lang}" dir="{dir}">\n<head>\n'
            '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>{title}</title>\n<meta name="description" content="{desc}">\n'
            '<link rel="stylesheet" href="{css}">\n</head>\n<body>\n{body}\n</body>\n</html>\n').format(
        lang=lang, dir=direction, title=esc(title), desc=esc(desc), css=css_path, body=body)


def home_page(lang, guides):
    if lang == "ar":
        title = "How To | إزاي تعمل — للإنسان البسيط"
        desc = DESC_AR
        css = "assets/style.css"
        intro = '<p class="lead">{}</p>'.format(esc(DESC_AR))
        about = ('<section class="about-owner"><h2>عن صاحب الموقع</h2>'
                 '<p>هشام رمضان — خبير تسويق رقمي وصناعة محتوى بخبرة أكثر من 19 سنة، '
                 'ومؤلف 11 كتاباً مجانياً. تقدر تحمّل كتبه المجانية من '
                 '<a href="{books}">المكتبة المجانية</a>.</p></section>').format(books=BOOKS_URL)
        list_title = "كل الأدلة"
        card_link = "guides/ar/{}.html"
        img_path = "assets/images/{}"
        home_link_note = ""
    else:
        title = "How To — For the Ordinary Person"
        desc = DESC_EN
        css = "../assets/style.css"
        intro = '<p class="lead">{}</p>'.format(esc(DESC_EN))
        about = ('<section class="about-owner"><h2>About the owner</h2>'
                 '<p>Hisham Ramadan — digital marketing and content expert with 19+ years of experience, '
                 'and author of 11 free books. You can download his free books from '
                 '<a href="{books}">the free library</a>.</p></section>').format(books=BOOKS_URL)
        list_title = "All guides"
        card_link = "../guides/en/{}.html"
        img_path = "../assets/images/{}"
        home_link_note = ""

    cards = []
    for g in guides:
        t = g["titleAr"] if lang == "ar" else g["titleEn"]
        cards.append(
            '<article class="guide-card"><a href="{link}">'
            '<img src="{img}" alt="{alt}" loading="lazy">'
            '<h3>{title}</h3></a></article>'.format(
                link=card_link.format(g["slug"]),
                img=img_path.format(g["image"]),
                alt=esc(t), title=esc(t)))
    body = (header(lang)
            + '<main class="container"><section class="hero"><h1>How To | إزاي تعمل</h1>'
            + intro + '</section>' + about
            + '<section><h2>{}</h2><div class="guide-list">{}</div></section></main>'.format(
                list_title, "".join(cards))
            + footer(lang))
    return page(lang, title, desc, css, body)


def ad_box(lang):
    if lang == "ar":
        return ('<aside class="ad-box"><p class="ad-label">إعلان</p>'
                '<p><strong>كتب مجانية</strong> — حمّل 11 كتاباً مجاناً في التسويق والأمان والذكاء الاصطناعي.</p>'
                '<p><a class="ad-cta" href="{books}">حمّل الكتب المجانية</a></p></aside>').format(books=BOOKS_URL)
    return ('<aside class="ad-box"><p class="ad-label">Ad</p>'
            '<p><strong>Free books</strong> — download 11 free books on marketing, security and AI.</p>'
            '<p><a class="ad-cta" href="{books}">Download the free books</a></p></aside>').format(books=BOOKS_URL)


def guide_page(lang, g):
    if lang == "ar":
        title = g["titleAr"]
        intro = g["introAr"]
        steps = g["stepsAr"]
        tips = g["tipsAr"]
        warning = g["warningAr"]
        css = "../../assets/style.css"
        img = "../../assets/images/" + g["image"]
        home = "../../index.html"
        steps_label = "الخطوات"
        tips_label = "نصيحة"
        warn_label = "تنبيه مهم"
        concl = "الخلاصة: دلوقتي انت عارف الموضوع — جرّب بنفسك، ولو عندك سؤال تاني دور عليه هنا في الموقع."
        back = "← رجوع للصفحة الرئيسية"
    else:
        title = g["titleEn"]
        intro = g["introEn"]
        steps = g["stepsEn"]
        tips = g["tipsEn"]
        warning = g["warningEn"]
        css = "../../assets/style.css"
        img = "../../assets/images/" + g["image"]
        home = "../../en/index.html"
        steps_label = "Steps"
        tips_label = "Tip"
        warn_label = "Important"
        concl = "In short: now you know how it works — try it yourself, and if you have another question, look for it here on the site."
        back = "← Back to home"

    n = len(steps)
    ad_after = max(1, round(0.4 * n))
    items = []
    for i, s in enumerate(steps, start=1):
        items.append('<li><span class="step-num">{}</span><span>{}</span></li>'.format(i, esc(s)))
        if i == ad_after:
            items.append('<li class="ad-slot">{}</li>'.format(ad_box(lang)))
    steps_html = '<ol class="steps">{}</ol>'.format("".join(items))
    tips_html = '<aside class="tips"><p><strong>{}:</strong> {}</p></aside>'.format(tips_label, esc(tips))
    warn_html = ""
    if warning:
        warn_html = '<aside class="warning"><p><strong>{}:</strong> {}</p></aside>'.format(warn_label, esc(warning))
    body = (header_guide(lang, g["slug"])
            + '<main class="container guide-page">'
            + '<h1>{}</h1>'.format(esc(title))
            + '<img class="hero" src="{}" alt="{}">'.format(img, esc(title))
            + '<p class="lead">{}</p>'.format(esc(intro))
            + '<h2>{}</h2>'.format(steps_label) + steps_html
            + tips_html + warn_html
            + '<p class="conclusion">{}</p>'.format(esc(concl))
            + '<p><a class="back" href="{}">{}</a></p>'.format(home, back)
            + '</main>' + footer(lang))
    return page(lang, title + " | How To", intro, css, body)


def main():
    with open(DATA, encoding="utf-8") as f:
        guides = json.load(f)
    print("guides:", len(guides))

    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "guides", "ar"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "guides", "en"), exist_ok=True)

    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
        f.write(home_page("ar", guides))
    with open(os.path.join(ROOT, "en", "index.html"), "w", encoding="utf-8") as f:
        f.write(home_page("en", guides))

    for g in guides:
        with open(os.path.join(ROOT, "guides", "ar", g["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(guide_page("ar", g))
        with open(os.path.join(ROOT, "guides", "en", g["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(guide_page("en", g))

    print("pages:", 2 + 2 * len(guides))


if __name__ == "__main__":
    main()
