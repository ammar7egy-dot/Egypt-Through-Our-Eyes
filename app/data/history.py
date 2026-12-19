
"""Main historical periods displayed on the history landing page."""

HISTORY_SECTIONS = [
    {
        "name": "مصر القديمة",
        "slug": "ancient-egypt",
        "icon": "𓂀",
        "eras": [
            ("العصر العتيق", "ancient-period", "نحو 3100–2686 ق.م."),
            ("عصر الدولة القديمة", "old-kingdom", "2686–2181 ق.م."),
            ("عصر الانتقال الأول", "first-intermediate", "2181–2055 ق.م."),
            ("عصر الدولة الوسطى", "middle-kingdom", "2055–1650 ق.م."),
            ("عصر الانتقال الثاني", "second-intermediate", "1650–1550 ق.م."),
            ("عصر الدولة الحديثة", "new-kingdom", "1550–1069 ق.م."),
            ("عصر الانتقال الثالث", "third-intermediate", "1069–664 ق.م."),
            ("العصر المتأخر", "late-period", "664–332 ق.م."),
        ],
    },
    {
        "name": "العصر اليوناني والروماني",
        "slug": "greek-roman",
        "icon": "🏛",
        "eras": [
            ("العصر المقدوني", "macedonian-period", "332–305 ق.م."),
            ("العصر البطلمي", "ptolemaic-period", "305–30 ق.م."),
            ("العصر الروماني", "roman-period", "30 ق.م.–395 م."),
            ("العصر البيزنطي", "byzantine-period", "395–641 م."),
        ],
    },
    {
        "name": "مصر الإسلامية",
        "slug": "islamic-egypt",
        "icon": "☪",
        "eras": [
            ("عصر الولاة الراشدين", "rashidun-governors", "641–661 م."),
            ("العصر الأموي", "umayyad-period", "661–750 م."),
            ("العصر العباسي الأول", "early-abbasid", "750–868 م."),
            ("العصر الطولوني", "tulunid-period", "868–905 م."),
            ("عصر عودة الحكم العباسي", "abbasid-return", "905–935 م."),
            ("العصر الإخشيدي", "ikhshidid-period", "935–969 م."),
            ("العصر الفاطمي", "fatimid-period", "969–1171 م."),
            ("العصر الأيوبي", "ayyubid-period", "1171–1250 م."),
            ("العصر المملوكي", "mamluk-period", "1250–1517 م."),
            ("العصر العثماني", "ottoman-period", "1517–1798 م."),
        ],
    },
    {
        "name": "مصر الحديثة",
        "slug": "modern-egypt",
        "icon": "🇪🇬",
        "eras": [
            ("عصر الحملة الفرنسية", "french-campaign", "1798–1801 م."),
            ("عصر محمد علي", "muhammad-ali", "1805–1848 م."),
            ("عصر خلفاء محمد علي", "muhammad-ali-successors", "1848–1867 م."),
            ("عصر الخديوية", "khedivate", "1867–1914 م."),
            ("عصر السلطنة المصرية", "sultanate", "1914–1922 م."),
            ("عصر المملكة المصرية", "kingdom", "1922–1953 م."),
            ("عصر الجمهورية المصرية", "republic", "1953–حتى اليوم"),
            ("الاحتلال البريطاني", "british-occupation", "1882–1956 م."),
        ],
    },
]

# Total number of historical periods.
HISTORY_ERAS_COUNT = sum(
    len(section["eras"])
    for section in HISTORY_SECTIONS
)
