"""Builds the Fakkerni website (English at /, Arabic at /ar/) from one template.

Run: python build.py   (writes index.html, privacy.html, ar/index.html, ar/privacy.html and sitemap.xml)
Policy texts live in content/privacy.en.html and content/privacy.ar.html.
"""

import datetime
import os
import re

ROOT = os.path.dirname(os.path.abspath(__file__))
REPO = "amrcs92/fakkerni-site"
DOWNLOAD = f"https://github.com/{REPO}/releases/latest/download/fakkerni.apk"
RELEASES = f"https://github.com/{REPO}/releases"
PLAY = "https://play.google.com/store/apps/details?id=com.amrcs92.fakkerni"
CONTACT = "amrcs1992@gmail.com"
COFFEE = "https://ko-fi.com/amrashraf92"
CHANNEL = "https://www.youtube.com/@amrashrafserageldin"
# The promo videos on YouTube: (key, YouTube id). Silent preview loops and posters live in assets/video/.
VIDEOS = [("tour", "6Zz4IZbI_J0"), ("short", "Vc1N-BPxywo")]
# The live address. Canonical links, og tags and the sitemap point here.
SITE = "https://amrashraf.dev/fakkerni-site/"

ICONS = {
    "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l1.5 2h-15z"/><path d="M10 20a2 2 0 0 0 4 0"/>',
    "speak": '<path d="M5 19.5 6.3 16A7.5 7.5 0 1 1 9 18.6z"/><path d="M9.5 10.5v2M12 9v5M14.5 10.5v2"/>',
    "pill": '<rect x="3.5" y="8.5" width="17" height="7" rx="3.5" transform="rotate(-45 12 12)"/><path d="m9.2 9.2 5.6 5.6"/>',
    "chevron": '<path d="m9.5 6 6 6-6 6"/>',
    "play": '<path d="M8 5.8v12.4a.8.8 0 0 0 1.2.7l10-6.2a.8.8 0 0 0 0-1.4l-10-6.2a.8.8 0 0 0-1.2.7z"/>',
    "cloud": '<path d="M7 18.5h10.5a4 4 0 0 0 .5-8 6 6 0 0 0-11.5 1.5A3.3 3.3 0 0 0 7 18.5z"/><path d="m9.5 14 2 2 3.5-3.5"/>',
    "power": '<path d="M12 3v8"/><path d="M6.3 7.3a8 8 0 1 0 11.4 0"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3.2 3 14.8 0 18M12 3c-3 3.2-3 14.8 0 18"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "download": '<path d="M12 4v11M7 10l5 5 5-5M5 20h14"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2.5v2M12 19.5v2M4.6 4.6 6 6M18 18l1.4 1.4M2.5 12h2M19.5 12h2M4.6 19.4 6 18M18 6l1.4-1.4"/>',
    "moon": '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/>',
    "heart": '<path d="M12 20s-7-4.4-7-9.6A3.9 3.9 0 0 1 12 8a3.9 3.9 0 0 1 7 2.4C19 15.6 12 20 12 20z"/>',
    "coffee": '<path d="M4 9h13v5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 10.5h1.5a2.5 2.5 0 0 1 0 5H17"/><path d="M8 3.5c-.6.8.6 1.6 0 2.5M12 3.5c-.6.8.6 1.6 0 2.5"/>',
}

# The Support band's cup: steam, a marigold cup with a heart, a saucer.
CUP = (
    '<svg viewBox="0 0 120 120" fill="none" stroke="currentColor" stroke-width="4" stroke-linecap="round" '
    'stroke-linejoin="round" aria-hidden="true"><path class="steam" d="M46 20c-6 7 6 11 0 18"/>'
    '<path class="steam" d="M60 14c-6 7 6 11 0 18"/><path class="steam" d="M74 20c-6 7 6 11 0 18"/><path d="M28 46h64v22a26 26 0 0 1-26 26h-12a26 26 0 0 1-26-26z" fill="#ffb627"/>'
    '<path d="M92 54h6a12 12 0 0 1 0 24h-8"/><path d="M18 104h84"/>'
    '<path d="M60 80c-8-6-12-9-12-14a6 6 0 0 1 12-2.5 6 6 0 0 1 12 2.5c0 5-4 8-12 14z" fill="#1e1b4b" stroke="none"/></svg>'
)


def icon(name):
    return (
        '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'
    )


T = {
    "en": {
        "dir": "ltr",
        "title": "Fakkerni · Alarms, reminders and medication for Android",
        "desc": "Fakkerni is a free Arabic and English alarm, reminder and medication app for Android. No account, no ads, no tracking.",
        "nav": ["Features", "Screenshots", "Install", "Privacy"],
        "other_lang": "العربية",
        "download": "Download",
        "eyebrow": "Free on Google Play",
        "h1": "Everything that matters, on time",
        "lead": "Fakkerni (<bdi>فكّرني</bdi>, “remind me”) rings your reminders and medicine doses on time, even offline and right after a restart. Made Arabic first, with full English.",
        "cta": "Download the APK",
        "play_alt": "Get it on Google Play",
        "watch": "Watch the video",
        "video_h": "See it ring",
        "video_p": "A short tour of reminders that ring, talk and keep your medicine on time.",
        "video_play": "Play with sound",
        # Durations keep Latin digits, like version numbers: the Arabic zero reads as a dot (٠:٣٠).
        "videos": {
            "tour": ("The full tour", "1:14", "Play the full tour on YouTube, 1 minute 14 seconds"),
            "short": ("The 30-second short", "0:30", "Play the 30-second short on YouTube"),
        },
        "video_note": "The videos play from YouTube when you press play.",
        "video_more": "More on YouTube",
        "meta": "Android 8.0 or later · Free · No ads",
        "trust": ["No account", "No ads", "No tracking", "Works offline", "Arabic and English"],
        "features_h": "Built to ring, every time",
        "features_p": "Reminders and medicines on alarms that keep working when the app is closed, the phone is asleep, or it has just restarted.",
        "features": [
            ("bell", "Alarms that ring", "Full-screen alarms over the lock screen, and over other apps while you use the phone, with snooze, early warnings and repeats from every few hours to every year."),
            ("speak", "Hear the title", "The reminder is spoken aloud in its own language, Arabic or English, once or every few seconds."),
            ("pill", "Medication made simple", "Each dose has its own alarm: taken, later or skipped. Stock tracking, refill alerts and a monthly history."),
            ("cloud", "Backups in your Drive", "Back up to a “Fakkerni backups” folder in your own Google Drive or a folder on your phone, with optional password encryption."),
            ("power", "Reliable after a restart", "Alarms ring even after the phone restarts, before you unlock it, and Fakkerni warns you if a battery saver holds it back."),
            ("globe", "Arabic first", "Right-to-left layout, Arabic digits and plurals, Saturday-first weeks, light and dark themes."),
        ],
        "gallery_h": "A closer look",
        "gallery_p": "Ten main screens, in light and dark.",
        "light": "Light",
        "prev": "Previous screenshots",
        "next": "Next screenshots",
        "dark": "Dark",
        "shots": [("home", "Reminders"), ("alarm", "Alarm: snooze up to 6 hours"), ("voice", "Choose the speaking voice"), ("several-alarms", "Several alarms at once"), ("done-today", "Done today"), ("history", "History"), ("history-sheet", "History entry"), ("edit", "Edit reminder"), ("completed", "Completed reminder"), ("medication", "Medication"), ("settings", "Settings"), ("clear-history", "Clear history"), ("backup", "Backup")],
        "install_h": "Get Fakkerni",
        "install_p": "Install it from Google Play and it keeps itself up to date. The APK is here too, for phones without Google Play.",
        "card_h": "Fakkerni on Google Play",
        "card_p": "One tap to install, and new versions arrive by themselves.",
        "apk_h": "Or install the APK directly",
        "apk_p": "The same app as a file, for phones without Google Play.",
        "steps_h": "Moving from the APK to Google Play?",
        "facts": ["Version", "Size", "Requires"],
        "requires": "Android 8.0+",
        "checksum": "SHA-256",
        "steps": [
            ("Back up first", "In Fakkerni, open Settings › Backup, choose Google Drive or Folder on this device, and tap “Back up now”. A backup kept inside the app is removed with it."),
            ("Uninstall the APK version", "The two versions are signed differently, so Android can't update one with the other."),
            ("Install from Google Play and restore", "Open Fakkerni and choose “I have a backup, restore” during setup. Your reminders, medicines and history come back."),
        ],
        "note": "Installing the APK? Android may ask you to allow installs from your browser, and Play Protect may warn about an unknown developer: tap “More details” › “Install anyway”.",
        "privacy_h": "Private by design",
        "privacy_p": "Your reminders and medicines are personal. Fakkerni keeps them on your phone, and a backup goes only where you choose.",
        "privacy_link": "Read the privacy policy",
        "checks": [
            "No account and no sign-up",
            "No servers, analytics or ads",
            "Data stays on your phone",
            "Optional backups to your own Google Drive or a folder, encrypted if you like",
        ],
        "support_tag": "Support this project",
        "support_h": "Found Fakkerni useful?",
        "support_p": "Fakkerni is free, with no ads and no tracking. If it helps you or someone you care for, you can buy me a coffee. Every cup helps Fakkerni grow and keeps new features coming.",
        "support_cta": "Buy me a coffee",
        "support_note": "One time, any amount. Thank you!",
        "support_chips": ["Free", "No ads", "No tracking"],
        "faq_h": "Questions",
        "faq": [
            ("Is Fakkerni free?", "Yes. No ads, no subscriptions and no in-app purchases."),
            ("Does it work without internet?", "Yes. Alarms, reminders and medication work fully offline. Internet is only used if you back up to Google Drive."),
            ("Where are my backups?", "Wherever you choose: a “Fakkerni backups” folder in your own Google Drive, a folder on your phone, or inside the app. You can encrypt them with a password."),
            ("Google Play or the APK?", "Google Play, if your phone has it: it installs in one tap and keeps Fakkerni up to date. The APK is the same app for phones without Google Play. Moving from the APK to Google Play? Back up first, as shown under Install."),
            ("Which phones are supported?", "Android 8.0 or later. Some brands limit apps in the background; Fakkerni's setup shows how to keep alarms on time on your phone."),
            ("Why does an alarm show only as a banner?", "While you use your phone, Android shows alarms as a banner unless the app may display over other apps. Turn on Settings › Permissions › “Show alarms over other apps” in Fakkerni, and alarms take the whole screen."),
        ],
        "privacy": "Privacy policy",
        "contact": "Contact",
        "rights": "Fakkerni · فكّرني",
        "loading": "Latest",
        "news_h": "What's new in",
        "news_link": "What's new in",
        "all_versions": "All versions and changes",
        "theme": "Switch light or dark",
    },
    "ar": {
        "dir": "rtl",
        "title": "فكّرني · منبّهات وتذكيرات وأدوية لأندرويد",
        "desc": "فكّرني تطبيق مجاني للمنبّهات والتذكيرات والأدوية بالعربية والإنجليزية لأندرويد. بلا حساب ولا إعلانات ولا تتبّع.",
        "nav": ["المزايا", "لقطات الشاشة", "التثبيت", "الخصوصية"],
        "other_lang": "English",
        "download": "تنزيل",
        "eyebrow": "مجاني على Google Play",
        "h1": "كل ما يهمّك، في موعده",
        "lead": "يرنّ فكّرني بتذكيراتك وجرعات أدويتك في موعدها، حتى دون إنترنت وبعد إعادة تشغيل الهاتف مباشرة. صُمّم بالعربية أولاً مع دعم كامل للإنجليزية.",
        "cta": "نزّل ملف APK",
        "play_alt": "احصل عليه من Google Play",
        "watch": "شاهد الفيديو",
        "video_h": "شاهده يرنّ",
        "video_p": "جولة قصيرة في تذكيرات ترنّ وتتكلّم وتُبقي أدويتك في موعدها. الفيديو بالإنجليزية.",
        "video_play": "شغّل بالصوت",
        # Durations keep Latin digits, like version numbers: the Arabic zero reads as a dot (٠:٣٠).
        "videos": {
            "tour": ("الجولة الكاملة", "1:14", "شغّل الجولة الكاملة على YouTube، دقيقة و١٤ ثانية"),
            "short": ("النسخة القصيرة في ٣٠ ثانية", "0:30", "شغّل النسخة القصيرة على YouTube، ٣٠ ثانية"),
        },
        "video_note": "تُشغَّل الفيديوهات من YouTube عند الضغط على التشغيل.",
        "video_more": "المزيد على YouTube",
        "meta": "أندرويد ٨ أو أحدث · مجاني · بلا إعلانات",
        "trust": ["بلا حساب", "بلا إعلانات", "بلا تتبّع", "يعمل دون إنترنت", "عربي وإنجليزي"],
        "features_h": "صُمّم ليرنّ، في كل مرة",
        "features_p": "تذكيرات وأدوية على منبّهات تستمر بالعمل والتطبيق مغلق أو الهاتف في السكون أو بعد إعادة التشغيل.",
        "features": [
            ("bell", "منبّهات ترنّ فعلاً", "منبّه بملء الشاشة فوق شاشة القفل، وفوق التطبيقات الأخرى أثناء استخدامك للهاتف، مع غفوة وتنبيه مسبق وتكرار من كل بضع ساعات إلى كل سنة."),
            ("speak", "اسمع العنوان", "يُنطق التذكير بصوت عالٍ بلغته، عربية أو إنجليزية، مرة واحدة أو كل بضع ثوانٍ."),
            ("pill", "الأدوية ببساطة", "لكل جرعة منبّهها الخاص: أخذتها أو لاحقاً أو تخطّيت. متابعة المخزون وتنبيهات إعادة التعبئة وسجل شهري."),
            ("cloud", "نسخ في Drive الخاص بك", "انسخ إلى مجلد «Fakkerni backups» في Google Drive الخاص بك أو إلى مجلد على هاتفك، مع تشفير اختياري بكلمة مرور."),
            ("power", "موثوق بعد إعادة التشغيل", "ترنّ المنبّهات حتى بعد إعادة تشغيل الهاتف وقبل فتح القفل، وينبّهك فكّرني إن أخّرته أنظمة توفير البطارية."),
            ("globe", "العربية أولاً", "واجهة من اليمين لليسار، وأرقام وجمع عربي صحيح، وأسبوع يبدأ بالسبت، ومظهر فاتح وداكن."),
        ],
        "gallery_h": "نظرة أقرب",
        "gallery_p": "عشر شاشات رئيسية، بالمظهر الفاتح والداكن.",
        "light": "فاتح",
        "prev": "الصور السابقة",
        "next": "الصور التالية",
        "dark": "داكن",
        "shots": [("home", "التذكيرات"), ("alarm", "المنبّه: غفوة حتى ٦ ساعات"), ("voice", "اختر صوت النطق"), ("several-alarms", "عدة تنبيهات معاً"), ("done-today", "تم اليوم"), ("history", "السجل"), ("history-sheet", "إدخال في السجل"), ("edit", "تعديل التذكير"), ("completed", "تذكير مكتمل"), ("medication", "الأدوية"), ("settings", "الإعدادات"), ("clear-history", "مسح السجل"), ("backup", "النسخ الاحتياطي")],
        "install_h": "احصل على فكّرني",
        "install_p": "ثبّته من Google Play فيبقى محدّثاً تلقائياً. ملف APK متاح هنا أيضاً للهواتف التي لا يوجد بها Google Play.",
        "card_h": "فكّرني على Google Play",
        "card_p": "التثبيت بضغطة واحدة، والإصدارات الجديدة تصلك تلقائياً.",
        "apk_h": "أو ثبّت ملف APK مباشرة",
        "apk_p": "التطبيق نفسه كملف، للهواتف التي لا يوجد بها Google Play.",
        "steps_h": "تنتقل من نسخة APK إلى Google Play؟",
        "facts": ["الإصدار", "الحجم", "يتطلّب"],
        "requires": "أندرويد ٨+",
        "checksum": "SHA-256",
        "steps": [
            ("انسخ بياناتك أولاً", "في فكّرني افتح الإعدادات › النسخ الاحتياطي، واختر Google Drive أو «مجلد على الجهاز»، ثم اضغط «انسخ الآن». النسخة المحفوظة داخل التطبيق تُحذف معه."),
            ("احذف نسخة APK", "النسختان موقّعتان بشكل مختلف، لذلك لا يستطيع أندرويد تحديث إحداهما بالأخرى."),
            ("ثبّته من Google Play واستعد بياناتك", "افتح فكّرني واختر «لديّ نسخة احتياطية، استعادة» أثناء الإعداد، فتعود تذكيراتك وأدويتك وسجلّك."),
        ],
        "note": "تثبّت ملف APK؟ قد يطلب أندرويد السماح بالتثبيت من المتصفح، وقد يحذّرك Play Protect من مطوّر غير معروف: اضغط «مزيد من التفاصيل» ثم «التثبيت على أي حال».",
        "privacy_h": "الخصوصية من الأساس",
        "privacy_p": "تذكيراتك وأدويتك شأن شخصي. يحفظها فكّرني على هاتفك، ولا تذهب النسخة الاحتياطية إلا إلى المكان الذي تختاره.",
        "privacy_link": "اقرأ سياسة الخصوصية",
        "checks": [
            "بلا حساب ولا تسجيل",
            "بلا خوادم ولا تحليلات ولا إعلانات",
            "تبقى بياناتك على هاتفك",
            "نسخ اختيارية إلى Google Drive الخاص بك أو مجلد، مشفّرة إن أردت",
        ],
        "support_tag": "ادعم هذا المشروع",
        "support_h": "وجدت فكّرني مفيداً؟",
        "support_p": "فكّرني مجاني، بلا إعلانات ولا تتبّع. إن كان يساعدك أو يساعد من تهتم بهم، يمكنك أن تشتري لي فنجان قهوة. كل فنجان يساعد فكّرني على النمو وعلى وصول مزايا جديدة.",
        "support_cta": "اشترِ لي قهوة",
        "support_note": "مرة واحدة، وبأي مبلغ. شكراً لك!",
        "support_chips": ["مجاني", "بلا إعلانات", "بلا تتبّع"],
        "faq_h": "أسئلة شائعة",
        "faq": [
            ("هل فكّرني مجاني؟", "نعم. بلا إعلانات ولا اشتراكات ولا مشتريات داخل التطبيق."),
            ("هل يعمل دون إنترنت؟", "نعم. تعمل المنبّهات والتذكيرات والأدوية دون إنترنت بالكامل. يُستخدم الإنترنت فقط عند النسخ إلى Google Drive."),
            ("أين تُحفظ نسخي الاحتياطية؟", "حيث تختار: مجلد «Fakkerni backups» في Google Drive الخاص بك، أو مجلد على هاتفك، أو داخل التطبيق. ويمكنك تشفيرها بكلمة مرور."),
            ("Google Play أم ملف APK؟", "Google Play إن كان على هاتفك: التثبيت بضغطة واحدة ويبقى فكّرني محدّثاً. ملف APK هو التطبيق نفسه للهواتف التي لا يوجد بها Google Play. تنتقل من APK إلى Google Play؟ انسخ بياناتك أولاً كما في قسم التثبيت."),
            ("ما الهواتف المدعومة؟", "أندرويد ٨ أو أحدث. بعض الشركات تقيّد التطبيقات في الخلفية، ويوضّح إعداد فكّرني كيف تُبقي المنبّهات في موعدها على هاتفك."),
            ("لماذا يظهر المنبّه كإشعار فقط؟", "أثناء استخدامك للهاتف، يعرض أندرويد المنبّهات كإشعار ما لم يُسمح للتطبيق بالظهور فوق التطبيقات الأخرى. فعّل في فكّرني: الإعدادات › الأذونات › «عرض المنبّه فوق التطبيقات»، ليظهر المنبّه بملء الشاشة."),
        ],
        "privacy": "سياسة الخصوصية",
        "contact": "للتواصل",
        "rights": "فكّرني · Fakkerni",
        "loading": "الأحدث",
        "news_h": "الجديد في الإصدار",
        "news_link": "الجديد في الإصدار",
        "all_versions": "كل الإصدارات وتغييراتها",
        "theme": "التبديل بين الفاتح والداكن",
    },
}


def head(t, lang, prefix, title, page=""):
    # page is "" for the home page or "privacy.html"; Arabic pages live under ar/.
    url = SITE + ("ar/" if lang == "ar" else "") + page
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="google-site-verification" content="37A9ifyA773BNoFikE5AMEz3uKGSye-tLVznHpkyCa8">
  <title>{title}</title>
  <meta name="description" content="{t['desc']}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{t['desc']}">
  <meta property="og:url" content="{url}">
  <meta property="og:image" content="{SITE}assets/icon.png">
  <link rel="canonical" href="{url}">
  <link rel="alternate" hreflang="en" href="{SITE}{page}">
  <link rel="alternate" hreflang="ar" href="{SITE}ar/{page}">
  <link rel="alternate" hreflang="x-default" href="{SITE}{page}">
  <link rel="icon" href="{prefix}assets/icon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Alexandria:wght@400;500;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{prefix}style.css">
  <script>try {{ const t = localStorage.getItem('theme'); if (t === 'light' || t === 'dark') document.documentElement.dataset.theme = t; }} catch (e) {{}}
    // Scroll reveals hide content until it is in view, so only when motion is welcome and the browser can tell.
    if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) document.documentElement.classList.add('motion');</script>
</head>
<body>
"""


def topbar(t, lang, prefix, home, other_href, anchors=True):
    logo = (
        f'<a class="brand" href="{home}"><img class="logo-light" src="{prefix}assets/logo-{lang}-light.png" alt="{t["rights"]}">'
        f'<img class="logo-dark" src="{prefix}assets/logo-{lang}-dark.png" alt="{t["rights"]}"></a>'
    )
    ids = ["features", "screenshots", "install", "privacy"]
    links = "".join(f'<a href="{home if not anchors else ""}#{i}">{n}</a>' for i, n in zip(ids, t["nav"]))
    return f"""  <header class="topbar">
    <div class="container">
      {logo}
      <nav class="links" aria-label="Sections">{links}</nav>
      <a class="lang-switch" href="{other_href}" hreflang="{'ar' if lang == 'en' else 'en'}">{t['other_lang']}</a>
      <button type="button" class="theme-toggle" aria-label="{t['theme']}" title="{t['theme']}"><span class="sun">{icon('sun')}</span><span class="moon">{icon('moon')}</span></button>
      <a class="btn btn-primary btn-sm" href="{PLAY}&amp;hl={lang}">{icon('download')}{t['download']}</a>
    </div>
  </header>
"""


def footer(t, lang, prefix, home, privacy):
    return f"""  <footer>
    <div class="container">
      <a href="{home}"><img class="logo-light" src="{prefix}assets/logo-{lang}-light.png" alt="{t['rights']}"><img class="logo-dark" src="{prefix}assets/logo-{lang}-dark.png" alt="{t['rights']}"></a>
      <nav>
        <a href="{privacy}">{t['privacy']}</a>
        <a href="mailto:{CONTACT}">{t['contact']}: {CONTACT}</a>
        <a href="{PLAY}&amp;hl={lang}">Google Play</a>
      </nav>
    </div>
  </footer>
  <script>
    // Light / dark switch: starts from the phone's setting, remembers the visitor's choice.
    const isDark = () =>
      document.documentElement.dataset.theme
        ? document.documentElement.dataset.theme === 'dark'
        : matchMedia('(prefers-color-scheme: dark)').matches;
    // Smooth swaps: the page cross-fades from its old look to its new one (View Transitions, see style.css).
    // Images that are on screen and about to change are fetched first, so they never flash.
    // Reduce motion swaps at once; browsers without View Transitions fade only the colours.
    const fadeSwap = async (update, theme) => {{
      const onScreen = (el) => {{
        const b = el.getBoundingClientRect();
        return b.bottom > 0 && b.top < innerHeight && b.right > 0 && b.left < innerWidth;
      }};
      const loads = [...document.querySelectorAll('img[data-light]')].filter(onScreen).map((img) => {{
        const next = new Image();
        next.src = img.dataset[theme];
        return next.decode().catch(() => {{}});
      }});
      await Promise.race([Promise.all(loads), new Promise((done) => setTimeout(done, 400))]);
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return update();
      if (!document.startViewTransition) {{
        document.documentElement.classList.add('theme-fade');
        update();
        await new Promise((done) => setTimeout(done, 400));
        document.documentElement.classList.remove('theme-fade');
        return;
      }}
      const swap = document.startViewTransition(update);
      swap.ready.catch(() => {{}}); // a skipped transition still swaps; nothing to report
      return swap.finished;
    }};
    document.querySelector('.theme-toggle').addEventListener('click', () => {{
      const root = document.documentElement;
      const next = isDark() ? 'light' : 'dark';
      root.classList.add('theme-switching'); // lets the sun and moon morph (style.css)
      fadeSwap(() => {{
        root.dataset.theme = next;
        try {{ localStorage.setItem('theme', next); }} catch (e) {{}}
        document.dispatchEvent(new CustomEvent('themechange', {{ detail: next }}));
      }}, next).finally(() => root.classList.remove('theme-switching'));
    }});
  </script>
"""


def index(lang):
    t = T[lang]
    prefix = "../" if lang == "ar" else ""
    other = "../" if lang == "ar" else "ar/"
    shots = lambda theme: "".join(
        f'<figure data-reveal><div class="phone"><img loading="lazy" src="{prefix}assets/shots/{lang}-{theme}-{k}.png" '
        f'data-light="{prefix}assets/shots/{lang}-light-{k}.png" data-dark="{prefix}assets/shots/{lang}-dark-{k}.png" '
        f'alt="{name}"></div><figcaption>{name}</figcaption></figure>'
        for k, name in t["shots"]
    )
    features = "".join(
        f'<div class="feature" data-reveal><div class="icon">{icon(i)}</div><h3>{h}</h3><p>{p}</p></div>' for i, h, p in t["features"]
    )
    trust = "".join(f"<li>{icon('check')}{x}</li>" for x in t["trust"])
    steps = "".join(f"<li data-reveal><h4>{h}</h4><p>{p}</p></li>" for h, p in t["steps"])
    checks = "".join(f"<li data-reveal>{icon('check')}<span>{x}</span></li>" for x in t["checks"])
    chips = "".join(f"<li>{icon('check')}{x}</li>" for x in t["support_chips"])
    play_badge = (
        f'<a class="play-badge" href="{PLAY}&amp;hl={lang}"><img src="{prefix}assets/google-play-{lang}.png" '
        f'alt="{t["play_alt"]}" width="564" height="168"></a>'
    )
    play_disc = (
        '<span class="disc"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="'
        'M8 5.8v12.4a.8.8 0 0 0 1.2.7l10-6.2a.8.8 0 0 0 0-1.4l-10-6.2a.8.8 0 0 0-1.2.7z"/></svg></span>'
    )
    screens = "".join(
        f'<figure class="screen screen-{k}" data-reveal><div class="screen-frame" data-yt="{yt}" '
        f'style="--poster: url(\'{prefix}assets/video/{k}-poster.webp\')">'
        f'<video class="screen-loop" muted playsinline preload="none" poster="{prefix}assets/video/{k}-poster.webp" '
        f'aria-hidden="true" tabindex="-1"><source src="{prefix}assets/video/{k}-preview.mp4" type="video/mp4"></video>'
        f'<button type="button" class="screen-play" aria-label="{t["videos"][k][2]}">{play_disc}'
        f'<span class="screen-cta">{t["video_play"]}</span></button>'
        f'<span class="screen-len" dir="ltr" aria-hidden="true">{t["videos"][k][1]}</span></div>'
        f'<figcaption>{t["videos"][k][0]}</figcaption></figure>'
        for k, yt in VIDEOS
    )
    faq = "".join(f"<details data-reveal><summary>{q}</summary><p>{a}</p></details>" for q, a in t["faq"])
    html = head(t, lang, prefix, t["title"]) + topbar(t, lang, prefix, "./", other) + f"""
  <main>
    <section class="hero">
      <div class="container">
        <div>
          <span class="eyebrow"><span class="dot"></span>{t['eyebrow']}</span>
          <h1>{t['h1']}</h1>
          <p class="lead">{t['lead']}</p>
          <div class="cta">
            {play_badge}
            <a class="btn btn-ghost btn-watch" href="#video">{icon('play')}{t['watch']}</a>
          </div>
          <p class="meta">{t['meta']}</p>
          <p class="release-line"><a href="#whats-new">{t['news_link']} <span class="rel-v" dir="ltr">{t['loading']}</span></a><span aria-hidden="true">·</span><a href="{RELEASES}">{t['all_versions']}</a></p>
        </div>
        <div class="phones" aria-hidden="true">
          <div class="phone back"><img src="{prefix}assets/shots/{lang}-dark-medication.png" alt=""></div>
          <div class="phone front"><img src="{prefix}assets/shots/{lang}-light-home.png" alt=""></div>
        </div>
      </div>
    </section>

    <div class="trust"><div class="container"><ul>{trust}</ul></div></div>

    <section class="block stage" id="video" aria-labelledby="video-h">
      <div class="container">
        <div class="section-head" data-reveal><h2 id="video-h">{t['video_h']}</h2><p>{t['video_p']}</p></div>
        <div class="screens">{screens}</div>
        <p class="stage-note" data-reveal>{t['video_note']} <a href="{CHANNEL}" target="_blank" rel="noopener">{t['video_more']}</a></p>
      </div>
    </section>

    <section class="block" id="features">
      <div class="container">
        <div class="section-head" data-reveal><h2>{t['features_h']}</h2><p>{t['features_p']}</p></div>
        <div class="features">{features}</div>
      </div>
    </section>

    <section class="block" id="screenshots" style="background: var(--bg2)">
      <div class="container">
        <div class="section-head" data-reveal><h2>{t['gallery_h']}</h2><p>{t['gallery_p']}</p></div>
        <div class="gallery-bar" data-reveal><div class="seg" role="group">
          <button type="button" data-theme="light" aria-pressed="true">{t['light']}</button>
          <button type="button" data-theme="dark" aria-pressed="false">{t['dark']}</button>
        </div></div>
        <div class="gallery-wrap">
          <div class="gallery" id="gallery">{shots('light')}</div>
          <button type="button" class="gallery-nav prev" aria-controls="gallery" aria-label="{t['prev']}" disabled>{icon('chevron')}</button>
          <button type="button" class="gallery-nav next" aria-controls="gallery" aria-label="{t['next']}">{icon('chevron')}</button>
        </div>
      </div>
    </section>

    <section class="block" id="install">
      <div class="container">
        <div class="section-head" data-reveal><h2>{t['install_h']}</h2><p>{t['install_p']}</p></div>
        <div class="install">
          <div class="download-card" data-reveal>
            <h3>{t['card_h']}</h3>
            <p>{t['card_p']}</p>
            {play_badge}
            <div class="apk-alt">
            <h4>{t['apk_h']}</h4>
            <p>{t['apk_p']}</p>
            <a class="btn btn-apk" href="{DOWNLOAD}">{icon('download')}{t['cta']}</a>
            <dl class="facts">
              <div><dt>{t['facts'][0]}</dt><dd id="rel-version" dir="ltr">{t['loading']}</dd></div>
              <div><dt>{t['facts'][1]}</dt><dd id="rel-size">~60 MB</dd></div>
              <div><dt>{t['facts'][2]}</dt><dd>{t['requires']}</dd></div>
            </dl>
            <div class="whats-new" id="whats-new" hidden>
              <h4>{t['news_h']} <span class="rel-v" dir="ltr"></span></h4>
              <ul id="rel-news"></ul>
            </div>
            <p class="all-versions"><a href="{RELEASES}">{t['all_versions']}</a></p>
            <p class="checksum" id="rel-sha-wrap" hidden>{t['checksum']}: <code id="rel-sha"></code></p>
            </div>
          </div>
          <div>
            <h3 class="steps-h" data-reveal>{t['steps_h']}</h3>
            <ol class="steps">{steps}</ol>
            <p class="note" data-reveal>{t['note']}</p>
          </div>
        </div>
      </div>
    </section>

    <section class="block" id="privacy">
      <div class="container">
        <div class="privacy-band" data-reveal>
          <div>
            <h2>{t['privacy_h']}</h2>
            <p>{t['privacy_p']}</p>
            <a class="btn btn-ghost" href="privacy.html">{t['privacy_link']}</a>
          </div>
          <ul class="checks">{checks}</ul>
        </div>
      </div>
    </section>

    <section class="block" id="support" style="padding-top: 0">
      <div class="container">
        <div class="support-band" data-reveal>
          <div>
            <span class="support-tag">{icon('heart')}{t['support_tag']}</span>
            <h2>{t['support_h']}</h2>
            <p>{t['support_p']}</p>
            <div class="support-cta">
              <a class="btn btn-coffee" href="{COFFEE}" target="_blank" rel="noopener">{icon('coffee')}{t['support_cta']}</a>
              <small>{t['support_note']}</small>
            </div>
          </div>
          <div class="support-art" aria-hidden="true">
            <div class="support-cup">{CUP}</div>
            <ul class="support-chips">{chips}</ul>
          </div>
        </div>
      </div>
    </section>

    <section class="block" style="padding-top: 0">
      <div class="container">
        <div class="section-head" data-reveal><h2>{t['faq_h']}</h2></div>
        <div class="faq">{faq}</div>
      </div>
    </section>
  </main>
""" + footer(t, lang, prefix, "./", "privacy.html") + f"""
  <script>
    // Screenshot theme switch; it follows the page theme and can be changed on its own.
    const showShots = (theme) => {{
      document.querySelectorAll('.seg button').forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.theme === theme)));
      document.querySelectorAll('.gallery img').forEach((img) => (img.src = img.dataset[theme]));
    }};
    document.querySelectorAll('.seg button').forEach((b) =>
      b.addEventListener('click', () => fadeSwap(() => showShots(b.dataset.theme), b.dataset.theme)),
    );
    if (isDark()) showShots('dark');
    // Gallery arrows (desktop, CSS shows them beside the gallery): scroll by the screenshots that fit, smoothly unless motion is reduced.
    {{
      const gallery = document.getElementById('gallery');
      const prev = document.querySelector('.gallery-nav.prev');
      const next = document.querySelector('.gallery-nav.next');
      const rtl = document.documentElement.dir === 'rtl';
      const update = () => {{
        const x = Math.abs(gallery.scrollLeft); // negative in RTL
        prev.disabled = x < 2;
        next.disabled = x + gallery.clientWidth >= gallery.scrollWidth - 2;
      }};
      // The browser's own smooth scroll is too quick and can't be slowed, so glide by hand: 900ms, ease in-out.
      // Snapping is paused while gliding (it would jump ahead) and the target is always a snap point or an end.
      const GLIDE = 900;
      const ease = (t) => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
      let glide = null; // {{ from, to, start, frame }}
      const stopGlide = () => {{
        if (!glide) return;
        cancelAnimationFrame(glide.frame);
        glide = null;
        gallery.style.scrollSnapType = '';
      }};
      const go = (dir) => {{
        const card = gallery.querySelector('figure');
        const step = card.offsetWidth + parseFloat(getComputedStyle(gallery).columnGap || 20);
        const cards = Math.max(1, Math.floor(gallery.clientWidth / step));
        const range = gallery.scrollWidth - gallery.clientWidth; // scrollLeft runs 0..range, or -range..0 in RTL
        const from = gallery.scrollLeft;
        const base = glide ? glide.to : from; // a second click continues from where the first one was going
        const to = Math.min(rtl ? 0 : range, Math.max(rtl ? -range : 0, base + dir * (rtl ? -1 : 1) * cards * step));
        stopGlide();
        if (matchMedia('(prefers-reduced-motion: reduce)').matches) {{ gallery.scrollLeft = to; return; }}
        gallery.style.scrollSnapType = 'none';
        glide = {{ from, to, start: performance.now(), frame: 0 }};
        const tick = (now) => {{
          if (!glide) return;
          const t = Math.min(1, (now - glide.start) / GLIDE);
          gallery.scrollLeft = glide.from + (glide.to - glide.from) * ease(t);
          if (t < 1) glide.frame = requestAnimationFrame(tick);
          else stopGlide();
        }};
        glide.frame = requestAnimationFrame(tick);
      }};
      // A wheel, drag or touch takes over from the glide.
      ['wheel', 'pointerdown', 'touchstart'].forEach((type) => gallery.addEventListener(type, stopGlide, {{ passive: true }}));
      prev.addEventListener('click', () => go(-1));
      next.addEventListener('click', () => go(1));
      let frame = 0;
      gallery.addEventListener('scroll', () => {{ cancelAnimationFrame(frame); frame = requestAnimationFrame(update); }}, {{ passive: true }});
      addEventListener('resize', update);
      update();
    }}
    // Promo videos: each screen runs a short silent loop of its video while it is on screen (not under reduce
    // motion or data saver). Nothing loads from YouTube until a visitor presses play; then the player takes the
    // screen's place, from youtube-nocookie.com. The hero's Watch button scrolls here and starts the tour.
    {{
      const frames = [...document.querySelectorAll('.screen-frame')];
      const stage = document.getElementById('video');
      const calm = matchMedia('(prefers-reduced-motion: reduce)').matches || (navigator.connection && navigator.connection.saveData);
      const LOOPS = 3; // each preview plays three times, then rests on its first frame; hovering plays it again
      const playLoop = (v) => {{ v.dataset.runs = '0'; v.play().catch(() => {{}}); }};
      frames.forEach((frame) => {{
        const v = frame.querySelector('video');
        v.addEventListener('ended', () => {{
          const runs = Number(v.dataset.runs || 0) + 1;
          v.dataset.runs = String(runs);
          if (runs < LOOPS) v.play().catch(() => {{}});
          else v.currentTime = 0;
        }});
        frame.addEventListener('mouseenter', () => {{ if (!calm && v.isConnected && v.paused) playLoop(v); }});
        frame.querySelector('.screen-play').addEventListener('click', () => start(frame));
      }});
      const start = (frame) => {{
        if (frame.classList.contains('is-playing')) return;
        const button = frame.querySelector('.screen-play');
        const iframe = document.createElement('iframe');
        iframe.src = 'https://www.youtube-nocookie.com/embed/' + frame.dataset.yt + '?autoplay=1&rel=0&playsinline=1&hl={lang}';
        iframe.title = button.getAttribute('aria-label');
        iframe.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
        iframe.allowFullscreen = true;
        frame.querySelector('video').remove();
        button.remove();
        frame.classList.add('is-playing');
        frame.appendChild(iframe);
        iframe.focus();
        // Only one sound at a time: the other screen's loop pauses.
        frames.forEach((f) => {{ const v = f.querySelector('video'); if (v) v.pause(); }});
      }};
      if ('IntersectionObserver' in window) {{
        new IntersectionObserver((entries) => entries.forEach((e) => {{
          stage.classList.toggle('is-lit', e.isIntersecting || stage.classList.contains('is-lit'));
          frames.forEach((f) => {{
            const v = f.querySelector('video');
            if (!v || calm) return;
            if (e.isIntersecting && v.paused && v.dataset.runs !== String(LOOPS)) playLoop(v);
            if (!e.isIntersecting) v.pause();
          }});
        }}), {{ threshold: 0.35 }}).observe(stage.querySelector('.screens'));
      }} else stage.classList.add('is-lit');
      document.querySelector('.btn-watch').addEventListener('click', () => start(frames[0]));
    }}
    document.addEventListener('themechange', (e) => showShots(e.detail));
    // Latest release facts (version, size, checksum) from GitHub; the page works without them.
    fetch('https://api.github.com/repos/{REPO}/releases/latest')
      .then((r) => (r.ok ? r.json() : null))
      .then((rel) => {{
        if (!rel) return;
        const digits = (s) => {'true' if lang == 'ar' else 'false'} ? s.replace(/\\d/g, (d) => '٠١٢٣٤٥٦٧٨٩'[d]) : s;
        // Version numbers stay in Latin digits: the Arabic zero looks like a dot (٠.١٠.٤).
        const ver = rel.tag_name.replace(/^v/, '');
        document.getElementById('rel-version').textContent = ver;
        document.querySelectorAll('.rel-v').forEach((el) => (el.textContent = ver));
        // What's new: release notes (docs/releases/<tag>.md in the app repo) hold English bullets,
        // then a '### بالعربية' summary, then '---' and the checksum.
        const body = (rel.body || '').split(/\\n---/)[0];
        const parts = body.split(/^###\\s*بالعربية\\s*$/m);
        const plain = (x) => x.replace(/\\*\\*|`/g, '').trim();
        const items = {'true' if lang == 'ar' else 'false'}
          ? (parts[1] || '').split(/\\n+|(?<=\\.)\\s+/).map(plain).filter(Boolean)
          : parts[0].split('\\n').filter((l) => /^\\s*-\\s/.test(l)).map((l) => plain(l.replace(/^\\s*-\\s/, '')));
        if (items.length) {{
          const ul = document.getElementById('rel-news');
          items.slice(0, 4).forEach((x) => {{
            const li = document.createElement('li');
            li.textContent = x;
            ul.appendChild(li);
          }});
          document.getElementById('whats-new').hidden = false;
        }}
        const apk = (rel.assets || []).find((a) => a.name === 'fakkerni.apk');
        if (apk) document.getElementById('rel-size').textContent = digits(String(Math.round(apk.size / 1048576))) + ' MB';
        const m = /SHA-256[^:]*:\\s*`?([a-f0-9]{{64}})/i.exec(rel.body || '');
        if (m) {{
          document.getElementById('rel-sha').textContent = m[1];
          document.getElementById('rel-sha-wrap').hidden = false;
        }}
      }})
      .catch(() => {{}});
  </script>
  <script>
    // Scroll reveal: each item fades up once when it enters the view; items arriving together are staggered.
    if (document.documentElement.classList.contains('motion')) {{
      const io = new IntersectionObserver((entries) => {{
        let n = 0;
        entries.forEach((e) => {{
          if (!e.isIntersecting) return;
          e.target.style.setProperty('--i', Math.min(n++, 5));
          e.target.classList.add('is-in');
          io.unobserve(e.target);
        }});
      }}, {{ rootMargin: '0px 0px -8% 0px', threshold: 0.12 }});
      document.querySelectorAll('[data-reveal]').forEach((el) => io.observe(el));
    }}
  </script>
</body>
</html>
"""
    write(("ar/" if lang == "ar" else ""), html)


def privacy(lang):
    t = T[lang]
    prefix = "../" if lang == "ar" else ""
    other = "../privacy.html" if lang == "ar" else "ar/privacy.html"
    body = open(os.path.join(ROOT, "content", f"privacy.{lang}.html"), encoding="utf-8").read()
    title = ("سياسة الخصوصية · فكّرني" if lang == "ar" else "Privacy policy · Fakkerni")
    html = (
        head(t, lang, prefix, title, "privacy.html")
        + topbar(t, lang, prefix, "./", other, anchors=False)
        + f'  <main class="policy">\n{body}\n  </main>\n'
        + footer(t, lang, prefix, "./", "privacy.html")
        + "</body>\n</html>\n"
    )
    write(("ar/" if lang == "ar" else "") + "privacy.html", html)


# Pages whose HTML changed in this build, by path under SITE ("" is the English home page).
CHANGED = set()


def write(page, html):
    # "" and "ar/" are folders: their file is index.html.
    out = os.path.join(ROOT, *page.split("/")[:-1], page.split("/")[-1] or "index.html")
    try:
        old = open(out, encoding="utf-8").read().replace("\r\n", "\n")
    except FileNotFoundError:
        old = None
    if old != html:
        CHANGED.add(page)
    open(out, "w", encoding="utf-8", newline="\n").write(html)


def sitemap():
    """Writes sitemap.xml. A page's lastmod moves to today only when its HTML changed in this build."""
    path = os.path.join(ROOT, "sitemap.xml")
    try:
        found = re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", open(path, encoding="utf-8").read())
        known = dict(found)
    except FileNotFoundError:
        known = {}
    today = datetime.date.today().isoformat()
    urls = []
    for page in ("", "privacy.html"):
        for lang in ("en", "ar"):
            path_ = ("ar/" if lang == "ar" else "") + page
            loc = SITE + path_
            lastmod = today if path_ in CHANGED or loc not in known else known[loc]
            priority = "1.0" if page == "" else "0.5"
            freq = "monthly" if page == "" else "yearly"
            urls.append(f"""  <url>
    <loc>{loc}</loc>
    <lastmod>{lastmod}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{priority}</priority>
    <xhtml:link rel="alternate" hreflang="en" href="{SITE}{page}"/>
    <xhtml:link rel="alternate" hreflang="ar" href="{SITE}ar/{page}"/>
    <xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{page}"/>
  </url>
""")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<?xml-stylesheet type="text/xsl" href="sitemap.xsl"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
           '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "".join(urls) + "</urlset>\n")
    open(path, "w", encoding="utf-8", newline="\n").write(xml)


if __name__ == "__main__":
    for language in ("en", "ar"):
        index(language)
        privacy(language)
    sitemap()
    print("built")
