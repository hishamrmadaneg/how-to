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
                '<p><a href="{books}">كتب مجانية</a> · <a href="{brand}">موقعي</a> · <a href="https://pet-game-2uu.pages.dev/">لعبة الحيوان الأليف</a> · <a href="https://island100.pages.dev/start">جزيرة الـ100 مواطن</a></p>'
                '<p class="credit">تصميم: <a href="{blog}">hishamrmadan</a></p>'
                '<p class="credit">Designed by <a href="{blog}">hishamrmadan</a></p>'
                '<p class="copy">© 2026 How To</p>'
                '</div></footer>').format(books=BOOKS_URL, brand=BRAND_URL, blog=BLOG_URL)
    return ('<footer class="site-footer"><div class="container">'
            '<p><a href="{books}">Free books</a> · <a href="{brand}">My website</a> · <a href="https://pet-game-2uu.pages.dev/">Virtual Pet Game</a> · <a href="https://island100.pages.dev/start">Island of 100 Citizens</a></p>'
            '<p class="credit">تصميم: <a href="{blog}">hishamrmadan</a></p>'
            '<p class="credit">Designed by <a href="{blog}">hishamrmadan</a></p>'
            '<p class="copy">© 2026 How To</p>'
            '</div></footer>').format(books=BOOKS_URL, brand=BRAND_URL, blog=BLOG_URL)


def page(lang, title, desc, css_path, body):
    direction = "rtl" if lang == "ar" else "ltr"
    return ('<!DOCTYPE html>\n<html lang="{lang}" dir="{dir}">\n<head>\n'
            '<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>{title}</title>\n<meta name="description" content="{desc}">\n'
            '<link rel="stylesheet" href="{css}">\n</head>\n<body>\n{body}\n</body>\n</html>\n').format(
        lang=lang, dir=direction, title=esc(title), desc=esc(desc), css=css_path, body=body)


PER_PAGE = 10

BOOKS_AR_COVERS = ["book1-cover.jpg", "book2-cover.jpg", "book3-cover.jpg",
                   "book4-cover.jpg", "book5-cover.jpg", "book6-cover.jpg",
                   "book7-cover-ar.jpg", "book8-cover-ar.jpg", "book9-cover-ar.jpg",
                   "book10-cover-ar.jpg", "book11-cover-ar.jpg"]
BOOKS_EN_COVERS = ["book1-cover-en.jpg", "book2-cover-en.jpg", "book3-cover-en.jpg",
                   "book4-cover-en.jpg", "book5-cover.jpg", "book6-cover.jpg",
                   "book7-cover-en.jpg", "book8-cover-en.jpg", "book9-cover-en.jpg",
                   "book10-cover-en.jpg", "book11-cover-en.jpg"]


def books_rotator(lang):
    covers = BOOKS_AR_COVERS if lang == "ar" else BOOKS_EN_COVERS
    items = ",".join(
        '{cover:"' + BOOKS_URL + '/assets/' + c + '",url:"' + BOOKS_URL + '/book' + str(i + 1) + '"}'
        for i, c in enumerate(covers))
    if lang == "ar":
        heading, label, cta, all_books, alt = ("من مكتبتي المجانية", "إعلان",
                                               "حمّل الكتاب مجاناً", "شوف كل الكتب المجانية", "كتاب مجاني")
    else:
        heading, label, cta, all_books, alt = ("From my free library", "Ad",
                                               "Download the book free", "See all the free books", "Free book")
    js = ('<script>var BOOKS=[' + items + '];'
          'var bi=Math.floor(Math.random()*BOOKS.length);'
          'function showBook(i){var b=BOOKS[i];'
          'document.getElementById("bookAdCover").src=b.cover;'
          'document.getElementById("bookAdLink").href=b.url;'
          'document.getElementById("bookAdCta").href=b.url;}'
          'showBook(bi);'
          'setInterval(function(){bi=(bi+1)%BOOKS.length;showBook(bi);},6000);</script>')
    return ('<section class="books-rotator"><h2>' + heading + '</h2>'
            '<div class="book-ad"><p class="ad-label">' + label + '</p>'
            '<a id="bookAdLink" href="' + BOOKS_URL + '"><img id="bookAdCover" src="" alt="' + alt + '"></a>'
            '<p><a id="bookAdCta" class="ad-cta" href="' + BOOKS_URL + '">' + cta + '</a></p>'
            '<p class="all-books"><a href="' + BOOKS_URL + '">' + all_books + '</a></p></div>'
            + js + '</section>')


def random_button(lang, guides):
    if lang == "ar":
        urls = ["guides/ar/{}.html".format(g["slug"]) for g in guides]
        label, hint = "🎲 إزاي عشوائي", "دوس على الزرار وهيودّيك على دليل عشوائي"
    else:
        urls = ["../guides/en/{}.html".format(g["slug"]) for g in guides]
        label, hint = "🎲 Random How-To", "Press the button and it will take you to a random guide"
    arr = ",".join('"' + u + '"' for u in urls)
    return ('<p><button class="random-btn" onclick="goRandom()">' + label + '</button></p>'
            '<p class="random-hint">' + hint + '</p>'
            '<script>var GUIDES=[' + arr + '];'
            'function goRandom(){window.location.href=GUIDES[Math.floor(Math.random()*GUIDES.length)];}</script>')


def home_page(lang, guides, page_no=1):
    per = PER_PAGE
    total_pages = (len(guides) + per - 1) // per
    page_no = max(1, min(page_no, total_pages))
    chunk = guides[(page_no - 1) * per:page_no * per]
    if lang == "ar":
        title = "How To | إزاي تعمل — للإنسان البسيط"
        desc = DESC_AR
        css = "assets/style.css"
        intro = '<p class="lead">{}</p>'.format(esc(DESC_AR))
        list_title = "كل الأدلة"
        card_link = "guides/ar/{}.html"
        img_path = "assets/images/{}"
        home_link_note = ""
    else:
        title = "How To — For the Ordinary Person"
        desc = DESC_EN
        css = "../assets/style.css"
        intro = '<p class="lead">{}</p>'.format(esc(DESC_EN))
        list_title = "All guides"
        card_link = "../guides/en/{}.html"
        img_path = "../assets/images/{}"
        home_link_note = ""

    cards = []
    for g in chunk:
        t = g["titleAr"] if lang == "ar" else g["titleEn"]
        cards.append(
            '<article class="guide-card"><a href="{link}">'
            '<img src="{img}" alt="{alt}" loading="lazy">'
            '<h3>{title}</h3></a></article>'.format(
                link=card_link.format(g["slug"]),
                img=img_path.format(g["image"]),
                alt=esc(t), title=esc(t)))
    def page_href(n):
        return "index.html" if n == 1 else "page{}.html".format(n)
    if lang == "ar":
        prev_label, next_label = "السابق", "التالي"
    else:
        prev_label, next_label = "Previous", "Next"
    nav_parts = []
    if page_no > 1:
        nav_parts.append('<a class="page-prev" href="{}">{}</a>'.format(page_href(page_no - 1), prev_label))
    else:
        nav_parts.append('<span class="page-disabled">{}</span>'.format(prev_label))
    for n in range(1, total_pages + 1):
        if n == page_no:
            nav_parts.append('<span class="page-current">{}</span>'.format(n))
        else:
            nav_parts.append('<a class="page-link" href="{}">{}</a>'.format(page_href(n), n))
    if page_no < total_pages:
        nav_parts.append('<a class="page-next" href="{}">{}</a>'.format(page_href(page_no + 1), next_label))
    else:
        nav_parts.append('<span class="page-disabled">{}</span>'.format(next_label))
    pagination = '<nav class="pagination">' + " ".join(nav_parts) + '</nav>'
    body = (header(lang)
            + '<main class="container"><section class="hero"><h1>How To | إزاي تعمل</h1>'
            + intro + random_button(lang, guides) + '</section>'
            + books_rotator(lang)
            + '<section><h2>{}</h2><div class="guide-list">{}</div></section>'.format(
                list_title, "".join(cards))
            + pagination + '</main>'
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


def intro_html(text):
    parts = [p.strip() for p in text.split("\n\n") if p.strip()]
    out = []
    for i, p in enumerate(parts):
        cls = ' class="lead"' if i == 0 else ""
        out.append('<p{}>{}</p>'.format(cls, esc(p)))
    return "".join(out)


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
        needs_label = "ما تحتاجه"
        mistakes_label = "أخطاء شائعة"
        faq_label = "أسئلة شائعة"
        tips_label = "نصيحة"
        warn_label = "تنبيه مهم"
        concl = ("الخلاصة: دلوقتي انت عارف الموضوع من الأول للآخر — فهمت الفكرة، وجهّزت اللي تحتاجه، "
                 "ومشيت على الخطوات واحدة واحدة. جرّب بنفسك على مهلك، ولو حاجة وقفت معاك ارجع للدليل تاني، "
                 "ولو عندك سؤال تاني دور عليه هنا في الموقع.")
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
        needs_label = "What you need"
        mistakes_label = "Common mistakes"
        faq_label = "Frequently asked questions"
        tips_label = "Tip"
        warn_label = "Important"
        concl = ("In short: now you know the topic from start to finish — you understand the idea, "
                 "you have what you need, and you walked through the steps one by one. "
                 "Try it yourself at your own pace, come back to this guide if anything gets stuck, "
                 "and if you have another question, look for it here on the site.")
        back = "← Back to home"

    deep = bool(steps) and isinstance(steps[0], dict)
    desc = intro.split("\n\n")[0].strip()
    n = len(steps)
    ad_after = max(1, round(0.4 * n))
    items = []
    for i, s in enumerate(steps, start=1):
        if deep:
            step_img = ""
            imgs = g.get("stepImages") or []
            if i - 1 < len(imgs):
                step_img = ('<img class="step-img" src="../../assets/images/{}" alt="{}" loading="lazy">'
                            .format(esc(imgs[i - 1]), esc(s["title"])))
            items.append('<li><span class="step-num">{}</span><div class="step-body"><h3>{}</h3><p>{}</p>{}</div></li>'.format(
                i, esc(s["title"]), esc(s["text"]), step_img))
        else:
            items.append('<li><span class="step-num">{}</span><span>{}</span></li>'.format(i, esc(s)))
        if i == ad_after:
            items.append('<li class="ad-slot">{}</li>'.format(ad_box(lang)))
    steps_html = '<ol class="steps">{}</ol>'.format("".join(items))
    needs_html = ""
    mistakes_html = ""
    faq_html = ""
    if deep:
        needs = g.get("needsAr") if lang == "ar" else g.get("needsEn")
        if needs:
            needs_html = '<h2>{}</h2><ul class="needs">{}</ul>'.format(
                needs_label, "".join('<li>{}</li>'.format(esc(x)) for x in needs))
        mistakes = g.get("mistakesAr") if lang == "ar" else g.get("mistakesEn")
        if mistakes:
            mistakes_html = '<h2>{}</h2><ul class="mistakes">{}</ul>'.format(
                mistakes_label, "".join('<li>{}</li>'.format(esc(x)) for x in mistakes))
        faq = g.get("faqAr") if lang == "ar" else g.get("faqEn")
        if faq:
            faq_html = '<h2>{}</h2>'.format(faq_label) + "".join(
                '<div class="faq-item"><h3>{}</h3><p>{}</p></div>'.format(esc(x["q"]), esc(x["a"])) for x in faq)
    tips_html = '<aside class="tips"><p><strong>{}:</strong> {}</p></aside>'.format(tips_label, esc(tips))
    warn_html = ""
    if warning:
        warn_html = '<aside class="warning"><p><strong>{}:</strong> {}</p></aside>'.format(warn_label, esc(warning))
    body = (header_guide(lang, g["slug"])
            + '<main class="container guide-page">'
            + '<h1>{}</h1>'.format(esc(title))
            + '<img class="hero" src="{}" alt="{}">'.format(img, esc(title))
            + intro_html(intro)
            + needs_html
            + '<h2>{}</h2>'.format(steps_label) + steps_html
            + mistakes_html + faq_html
            + tips_html + warn_html
            + '<p class="conclusion">{}</p>'.format(esc(concl))
            + '<p><a class="back" href="{}">{}</a></p>'.format(home, back)
            + '</main>' + footer(lang))
    return page(lang, title + " | How To", desc, css, body)


def main():
    with open(DATA, encoding="utf-8") as f:
        guides = json.load(f)
    print("guides:", len(guides))

    os.makedirs(os.path.join(ROOT, "en"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "guides", "ar"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "guides", "en"), exist_ok=True)

    total_pages = (len(guides) + PER_PAGE - 1) // PER_PAGE
    for p in range(1, total_pages + 1):
        ar_name = "index.html" if p == 1 else "page{}.html".format(p)
        with open(os.path.join(ROOT, ar_name), "w", encoding="utf-8") as f:
            f.write(home_page("ar", guides, p))
        en_name = os.path.join("en", "index.html" if p == 1 else "page{}.html".format(p))
        with open(os.path.join(ROOT, en_name), "w", encoding="utf-8") as f:
            f.write(home_page("en", guides, p))

    for g in guides:
        with open(os.path.join(ROOT, "guides", "ar", g["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(guide_page("ar", g))
        with open(os.path.join(ROOT, "guides", "en", g["slug"] + ".html"), "w", encoding="utf-8") as f:
            f.write(guide_page("en", g))

    print("pages:", 2 * total_pages + 2 * len(guides))


if __name__ == "__main__":
    main()
