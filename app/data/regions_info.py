from app.data.governorates_info import GOVERNORATE_DETAILS
REGION_DETAILS = {
    "greater-cairo": {
        "intro": (
            "يضم إقليم القاهرة الكبرى محافظات القاهرة والجيزة والقليوبية، "
            "ويجمع بين عاصمة مصر وأشهر آثارها التاريخية ومراكزها العمرانية."
        ),

        "history": (
            "يمتد تاريخ الإقليم عبر عصور مصر المختلفة؛ فمن أهرامات الجيزة "
            "ومواقعها الأثرية القديمة، إلى القاهرة التي تأسست في العصر "
            "الفاطمي عام 969م، وصولًا إلى منشآت القناطر الخيرية التاريخية "
            "في محافظة القليوبية."
        ),

        "location": (
            "يقع الإقليم في شمال مصر، حول منطقة التقاء وادي النيل ببداية "
            "دلتا النيل، ويضم القاهرة والجيزة والقليوبية."
        ),

        "governorates": [
            {"id": 1, "name": "القاهرة"},
            {"id": 2, "name": "الجيزة"},
            {"id": 3, "name": "القليوبية"}
        ],

        "landmarks": [
            "أهرامات الجيزة",
            "تمثال أبو الهول",
            "المتحف المصري الكبير",
            "مسجد محمد علي",
            "الجامع الأزهر",
            "القناطر الخيرية"
        ],

        "famous_for": [
            "أهرامات الجيزة وأبو الهول",
            "المعالم الإسلامية والتاريخية في القاهرة",
            "المتاحف والمؤسسات الثقافية",
            "القناطر الخيرية ومنشآت الري التاريخية",
            "المؤسسات التعليمية والجامعات",
            "التنوع العمراني والحضاري"
        ],

        "gallery": [
            {
                "title": "أهرامات الجيزة",
                "description": "ثلاثة أهرامات ملكية شهيرة في هضبة الجيزة.",
                "details": (
                    "تضم هضبة الجيزة أهرامات خوفو وخفرع ومنقرع، "
                    "وقد شُيدت خلال الأسرة الرابعة من الدولة القديمة. "
                    "وتُعد من أعظم الإنجازات المعمارية في التاريخ."
                ),
                "image": "GizaPyramids.jpg",
                "wikipedia": "https://ar.wikipedia.org/wiki/أهرامات_الجيزة"
            },
            {
                "title": "تمثال أبو الهول",
                "description": "تمثال أثري ضخم يجمع بين رأس إنسان وجسم أسد.",
                "details": (
                    "يقع تمثال أبو الهول على هضبة الجيزة بالقرب من "
                    "أهرامات الملك خفرع. نُحت من الحجر الجيري، "
                    "ويُعد من أشهر التماثيل الأثرية في العالم."
                ),
                "image": "GreatSphinx.jpg",
                "wikipedia": "https://ar.wikipedia.org/wiki/أبو_الهول"
            },
            {
                "title": "المتحف المصري الكبير",
                "description": "متحف عالمي مخصص للحضارة المصرية القديمة.",
                "details": (
                    "يقع بالقرب من أهرامات الجيزة، ويضم مجموعات أثرية "
                    "واسعة من الحضارة المصرية القديمة، إلى جانب قاعات "
                    "للعرض ومراكز للترميم والبحث العلمي."
                ),
                "image": "GrandEgyptianMuseum.jpg",
                "wikipedia": "https://ar.wikipedia.org/wiki/المتحف_المصري_الكبير"
            },
            {
                "title": "مسجد محمد علي",
                "description": "مسجد تاريخي داخل قلعة صلاح الدين الأيوبي.",
                "details": (
                    "أمر محمد علي باشا بإنشائه داخل قلعة صلاح الدين "
                    "بالقاهرة في القرن التاسع عشر، واكتمل في عهد "
                    "سعيد باشا عام 1857م. يتميز بطرازه العثماني "
                    "وقبته المركزية الكبيرة."
                ),
                "image": "MohammedAliMosque.jpg",
                "wikipedia": "https://en.wikipedia.org/wiki/Muhammad_Ali_Mosque"
            },
            {
                "title": "الجامع الأزهر",
                "description": "من أبرز مراكز العلم الإسلامي في العالم.",
                "details": (
                    "بدأ بناء الجامع الأزهر في العصر الفاطمي عام 970م "
                    "وافتتح عام 972م. وأصبح مركزًا مهمًا للتعليم "
                    "والعلوم الدينية واللغة العربية."
                ),
                "image": "AlAzhar.jpg",
                "wikipedia": "https://ar.wikipedia.org/wiki/الجامع_الأزهر"
            },
            {
                "title": "القناطر الخيرية",
                "description": "منشأة تاريخية مهمة لتنظيم مياه النيل وري الدلتا.",
                "details": (
                    "بدأ محمد علي باشا مشروع إنشائها عام 1843م، "
                    "واكتمل افتتاحها في عهد الخديوي إسماعيل عام 1868م. "
                    "وساعدت على تنظيم مياه النيل وتوفير المياه "
                    "للأراضي الزراعية في الدلتا."
                ),
                "image": "QanaterKhayriya.jpg",
                "wikipedia": "https://ar.wikipedia.org/wiki/القناطر_الخيرية"
            }
        ],

        "map": {
            "center": [30.10, 31.20],
            "zoom": 9,
            "markers": [
                {
                    "name": "أهرامات الجيزة",
                    "description": "أهرامات خوفو وخفرع ومنقرع.",
                    "coordinates": [29.9792, 31.1342]
                },
                {
                    "name": "تمثال أبو الهول",
                    "description": "التمثال الأثري الشهير على هضبة الجيزة.",
                    "coordinates": [29.9753, 31.1376]
                },
                {
                    "name": "المتحف المصري الكبير",
                    "description": "متحف عالمي بالقرب من أهرامات الجيزة.",
                    "coordinates": [29.9934, 31.1192]
                },
                {
                    "name": "مسجد محمد علي",
                    "description": "يقع داخل قلعة صلاح الدين الأيوبي.",
                    "coordinates": [30.02861, 31.25972]
                },
                {
                    "name": "الجامع الأزهر",
                    "description": "من أبرز المعالم العلمية والتاريخية في القاهرة.",
                    "coordinates": [30.04571, 31.26268]
                },
                {
                    "name": "القناطر الخيرية",
                    "description": "منشأة مائية تاريخية عند بداية دلتا النيل.",
                    "coordinates": [30.1933, 31.137]
                }
            ]
        }
    },
        "delta-north-coast": {
        "intro": (
            "إقليم الدلتا والساحل الشمالي يضم محافظة "
            "الإسكندرية، عروس البحر المتوسط، التي تجمع "
            "بين التاريخ العريق والموقع الساحلي المميز "
            "والحياة الثقافية النابضة."
        ),
        "history": (
            "ترتبط شهرة الإقليم بتاريخ مدينة الإسكندرية "
            "التي أسسها الإسكندر الأكبر عام 331 قبل الميلاد. "
            "أصبحت المدينة مركزًا مهمًا للعلم والثقافة "
            "والتجارة، وشهدت عصورًا تاريخية متعددة تركت "
            "آثارها في معالمها ومبانيها."
        ),
        "location": (
            "يقع الإقليم في شمال غرب دلتا النيل، "
            "على ساحل البحر المتوسط، وتضم حدوده "
            "محافظة الإسكندرية."
        ),
        "governorates": [
            {
                "id": 4,
                "name": "الإسكندرية"
            }
        ],
        "landmarks": [
            "قلعة قايتباي",
            "مكتبة الإسكندرية",
            "عمود السواري",
            "مقابر كوم الشقافة",
            "قصر المنتزه",
            "المسرح الروماني"
        ],
        "famous_for": [
            "البحر المتوسط والشواطئ",
            "قلعة قايتباي والمواقع الأثرية",
            "مكتبة الإسكندرية",
            "الآثار اليونانية والرومانية",
            "الميناء والتجارة البحرية",
            "الحدائق والقصور التاريخية"
        ],
        "gallery": GOVERNORATE_DETAILS[4]["gallery"],
        "map": GOVERNORATE_DETAILS[4]["map"]
    },
        "delta": {
        "intro": (
            "يُعد إقليم الدلتا من أهم أقاليم شمال مصر، "
            "ويضم سبع محافظات تتميز بتنوعها التاريخي "
            "والثقافي والزراعي، وتنتشر به المدن "
            "التاريخية والمعالم الأثرية والطبيعية."
        ),
        "history": (
            "شهدت منطقة الدلتا عصورًا تاريخية متعددة، "
            "وكانت موطنًا لمدن ومراكز حضارية مهمة "
            "منذ مصر القديمة. كما ازدهرت بها المدن "
            "الإسلامية والكنائس والأديرة والمواقع "
            "الأثرية، وشهدت أحداثًا بارزة في تاريخ مصر."
        ),
        "location": (
            "يقع إقليم الدلتا في شمال مصر، "
            "بين فرعي نهر النيل رشيد ودمياط، "
            "ويمتد عبر سبع محافظات من وسط الدلتا "
            "إلى شمالها وشرقها."
        ),
        "governorates": [
            {"id": 5, "name": "البحيرة"},
            {"id": 6, "name": "كفر الشيخ"},
            {"id": 7, "name": "الغربية"},
            {"id": 8, "name": "المنوفية"},
            {"id": 9, "name": "الدقهلية"},
            {"id": 10, "name": "دمياط"},
            {"id": 11, "name": "الشرقية"}
        ],
        "landmarks": [
            "قلعة قايتباي برشيد",
            "تل الفراعين (بوتو)",
            "مسجد السيد البدوي",
            "متحف دنشواي",
            "دار ابن لقمان",
            "منطقة اللسان برأس البر",
            "تل بسطا الأثري"
        ],
        "famous_for": [
            "الزراعة والأراضي الخصبة",
            "المدن التاريخية والآثار المصرية القديمة",
            "مدينة رشيد ومنازلها الأثرية",
            "بحيرة البرلس وبحيرة المنزلة",
            "صناعة الأثاث في دمياط",
            "الغزل والنسيج في المحلة الكبرى",
            "المعالم الدينية الإسلامية والقبطية"
        ],
        "gallery": [
            next(
                item for item in GOVERNORATE_DETAILS[5]["gallery"]
                if item["title"] == "قلعة قايتباي برشيد"
            ),
            next(
                item for item in GOVERNORATE_DETAILS[6]["gallery"]
                if item["title"] == "تل الفراعين (بوتو)"
            ),
            next(
                item for item in GOVERNORATE_DETAILS[7]["gallery"]
                if item["title"] == "مسجد السيد البدوي"
            ),
            next(
                item for item in GOVERNORATE_DETAILS[8]["gallery"]
                if item["title"] == "متحف دنشواي"
            ),
            next(
                item for item in GOVERNORATE_DETAILS[9]["gallery"]
                if item["title"] == "دار ابن لقمان"
            ),
            next(
                item for item in GOVERNORATE_DETAILS[10]["gallery"]
                if item["title"] == "منطقة اللسان برأس البر"
            ),
            next(
                item for item in GOVERNORATE_DETAILS[11]["gallery"]
                if item["title"] == "تل بسطا الأثري"
            )
        ],
        "map": {
            "center": [30.85, 31.2],
            "zoom": 8,
            "markers": [
                next(
                    marker
                    for marker in GOVERNORATE_DETAILS[5]["map"]["markers"]
                    if marker["name"] == "قلعة قايتباي برشيد"
                ),
                next(
                    marker
                    for marker in GOVERNORATE_DETAILS[6]["map"]["markers"]
                    if marker["name"] == "تل الفراعين (بوتو)"
                ),
                next(
                    marker
                    for marker in GOVERNORATE_DETAILS[7]["map"]["markers"]
                    if marker["name"] == "مسجد السيد البدوي"
                ),
                next(
                    marker
                    for marker in GOVERNORATE_DETAILS[8]["map"]["markers"]
                    if marker["name"] == "متحف دنشواي"
                ),
                next(
                    marker
                    for marker in GOVERNORATE_DETAILS[9]["map"]["markers"]
                    if marker["name"] == "دار ابن لقمان"
                ),
                next(
                    marker
                    for marker in GOVERNORATE_DETAILS[10]["map"]["markers"]
                    if marker["name"] == "منطقة اللسان برأس البر"
                ),
                next(
                    marker
                    for marker in GOVERNORATE_DETAILS[11]["map"]["markers"]
                    if marker["name"] == "تل بسطا الأثري"
                )
            ]
        }
    },

"canal": {
    "intro": (
        "يجمع إقليم القناة بين التاريخ البحري "
        "والأهمية الاقتصادية والاستراتيجية، "
        "وتبرز مكانته بوجود قناة السويس التي "
        "تربط البحرين المتوسط والأحمر."
    ),

    "history": (
        "ارتبط تاريخ الإقليم بحفر قناة السويس "
        "وافتتاحها عام 1869، وأصبحت مدنه مراكز "
        "مهمة للملاحة والتجارة. كما شهدت مدن "
        "القناة أحداثًا وطنية بارزة، خاصة خلال "
        "العدوان الثلاثي وحرب أكتوبر 1973."
    ),

    "location": (
        "يقع إقليم القناة في شمال شرق مصر، "
        "ويضم محافظات بورسعيد والإسماعيلية "
        "والسويس، ويمتد على جانبي المجرى "
        "الملاحي لقناة السويس."
    ),

    "governorates": [
        {"id": 12, "name": "بورسعيد"},
        {"id": 13, "name": "الإسماعيلية"},
        {"id": 14, "name": "السويس"}
    ],

    "landmarks": [
        "متحف بورسعيد القومي للآثار",
        "فنار بورسعيد",
        "متحف آثار الإسماعيلية",
        "تبة الشجرة",
        "متحف السويس القومي",
        "قناة السويس"
    ],

    "famous_for": [
        "قناة السويس والملاحة الدولية",
        "التجارة البحرية والموانئ",
        "تاريخ المقاومة الشعبية",
        "حرب أكتوبر 1973",
        "بحيرة التمساح",
        "المعالم التاريخية والأثرية"
    ],

    "gallery": [
        next(
            item for item in GOVERNORATE_DETAILS[12]["gallery"]
            if item["title"] == "متحف بورسعيد القومي للآثار"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[12]["gallery"]
            if item["title"] == "فنار بورسعيد"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[13]["gallery"]
            if item["title"] == "متحف آثار الإسماعيلية"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[13]["gallery"]
            if item["title"] == "تبة الشجرة"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[14]["gallery"]
            if item["title"] == "متحف السويس القومي"
        ),
        {
            "title": "قناة السويس",
            "description": "ممر ملاحي عالمي يربط البحر المتوسط بالبحر الأحمر.",
            "details": (
                "تُعد قناة السويس من أهم الممرات "
                "الملاحية في العالم، وتربط البحر "
                "المتوسط بالبحر الأحمر، مما يختصر "
                "مسافات الرحلات البحرية بين الشرق "
                "والغرب. افتُتحت للملاحة عام 1869، "
                "وأصبحت من أبرز المعالم الاقتصادية "
                "والجغرافية في مصر."
            ),
            "image": "SuezCanal.jpg",
            "wikipedia": (
                "https://ar.wikipedia.org/wiki/"
                "قناة_السويس"
            )
        }
    ],

    "map": {
        "center": [30.5, 32.3],
        "zoom": 8,
        "markers": [
            next(
                marker for marker in GOVERNORATE_DETAILS[12]["map"]["markers"]
                if marker["name"] == "متحف بورسعيد القومي للآثار"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[12]["map"]["markers"]
                if marker["name"] == "فنار بورسعيد"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[13]["map"]["markers"]
                if marker["name"] == "متحف آثار الإسماعيلية"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[13]["map"]["markers"]
                if marker["name"] == "تبة الشجرة"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[14]["map"]["markers"]
                if marker["name"] == "متحف السويس القومي"
            ),
            {
                "name": "قناة السويس",
                "description": "الممر الملاحي الذي يربط البحر المتوسط بالبحر الأحمر.",
                "coordinates": [30.575278, 32.2875]
            }
        ]
    }
},

"sinai": {
    "intro": (
        "يتميز إقليم سيناء بطبيعته المتنوعة "
        "التي تجمع بين الجبال والصحاري والشواطئ، "
        "كما يضم مواقع أثرية ودينية ومحميات "
        "طبيعية ذات أهمية كبيرة."
    ),

    "history": (
        "شهدت سيناء مرور الحضارات والجيوش "
        "والقوافل التجارية عبر آلاف السنين، "
        "وكانت حلقة وصل بين مصر وبلاد الشام. "
        "وتضم آثارًا من عصور مصر القديمة "
        "والعصور الإسلامية، كما ارتبط تاريخها "
        "الحديث بأحداث وطنية مهمة."
    ),

    "location": (
        "يقع إقليم سيناء في الجزء الشمالي "
        "الشرقي من مصر، ويضم محافظتي شمال "
        "سيناء وجنوب سيناء، وتحيط به مياه "
        "البحر المتوسط وخليجا السويس والعقبة."
    ),

    "governorates": [
        {"id": 15, "name": "شمال سيناء"},
        {"id": 16, "name": "جنوب سيناء"}
    ],

    "landmarks": [
        "محمية الزرانيق",
        "منطقة آثار الفرما",
        "قلعة نخل",
        "دير سانت كاترين",
        "جبل موسى",
        "قلعة صلاح الدين بجزيرة فرعون"
    ],

    "famous_for": [
        "السياحة الدينية والتاريخية",
        "المحميات الطبيعية والطيور المهاجرة",
        "الشعاب المرجانية والغوص",
        "الجبال والطبيعة الصحراوية",
        "التراث السيناوي",
        "المواقع الأثرية"
    ],

    "gallery": [
        next(
            item for item in GOVERNORATE_DETAILS[15]["gallery"]
            if item["title"] == "محمية الزرانيق"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[15]["gallery"]
            if item["title"] == "منطقة آثار الفرما"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[15]["gallery"]
            if item["title"] == "قلعة نخل"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[16]["gallery"]
            if item["title"] == "دير سانت كاترين"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[16]["gallery"]
            if item["title"] == "جبل موسى"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[16]["gallery"]
            if item["title"] == "قلعة صلاح الدين بجزيرة فرعون"
        )
    ],

    "map": {
        "center": [29.5, 33.8],
        "zoom": 7,
        "markers": [
            next(
                marker for marker in GOVERNORATE_DETAILS[15]["map"]["markers"]
                if marker["name"] == "محمية الزرانيق"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[15]["map"]["markers"]
                if marker["name"] == "منطقة آثار الفرما"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[15]["map"]["markers"]
                if marker["name"] == "قلعة نخل"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[16]["map"]["markers"]
                if marker["name"] == "دير سانت كاترين"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[16]["map"]["markers"]
                if marker["name"] == "جبل موسى"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[16]["map"]["markers"]
                if marker["name"] == "قلعة صلاح الدين بجزيرة فرعون"
            )
        ]
    }
},

"north-upper-egypt": {
    "intro": (
        "يجمع إقليم شمال الصعيد بين عراقة "
        "الحضارة المصرية القديمة وجمال الطبيعة، "
        "ويضم مواقع أثرية ومتاحف ومحميات "
        "طبيعية تعكس تنوع تاريخ المنطقة."
    ),

    "history": (
        "شهد الإقليم حضارات متعاقبة منذ العصور "
        "الفرعونية، وكانت مدنه مراكز مهمة "
        "للحياة السياسية والدينية والاقتصادية. "
        "وتنتشر فيه آثار الدولة القديمة والوسطى "
        "والعصرين اليوناني والروماني، إلى جانب "
        "الأديرة والمواقع القبطية التاريخية."
    ),

    "location": (
        "يقع إقليم شمال الصعيد جنوب إقليم "
        "القاهرة الكبرى، ويضم محافظات بني سويف "
        "والفيوم والمنيا. ويمتد على جانبي "
        "وادي النيل، وتتنوع طبيعته بين "
        "الأراضي الزراعية والبحيرات والصحراء."
    ),

    "governorates": [
        {"id": 17, "name": "بني سويف"},
        {"id": 18, "name": "الفيوم"},
        {"id": 19, "name": "المنيا"}
    ],

    "landmarks": [
        "هرم ميدوم",
        "محمية كهف وادي سنور",
        "محمية وادي الحيتان",
        "محمية وادي الريان",
        "تل العمارنة",
        "مقابر بني حسن"
    ],

    "famous_for": [
        "الأهرامات والآثار الفرعونية",
        "المحميات الطبيعية والبحيرات",
        "حفريات الحيتان القديمة",
        "الآثار اليونانية والرومانية",
        "التراث القبطي والأديرة التاريخية",
        "الزراعة والحرف اليدوية"
    ],

    "gallery": [
        next(
            item for item in GOVERNORATE_DETAILS[17]["gallery"]
            if item["title"] == "هرم ميدوم"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[17]["gallery"]
            if item["title"] == "محمية كهف وادي سنور"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[18]["gallery"]
            if item["title"] == "محمية وادي الحيتان"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[18]["gallery"]
            if item["title"] == "محمية وادي الريان"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[19]["gallery"]
            if item["title"] == "تل العمارنة"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[19]["gallery"]
            if item["title"] == "مقابر بني حسن"
        )
    ],

    "map": {
        "center": [28.4, 30.8],
        "zoom": 7,
        "markers": [
            next(
                marker for marker in GOVERNORATE_DETAILS[17]["map"]["markers"]
                if marker["name"] == "هرم ميدوم"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[17]["map"]["markers"]
                if marker["name"] == "محمية كهف وادي سنور"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[18]["map"]["markers"]
                if marker["name"] == "محمية وادي الحيتان"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[18]["map"]["markers"]
                if marker["name"] == "محمية وادي الريان"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[19]["map"]["markers"]
                if marker["name"] == "تل العمارنة"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[19]["map"]["markers"]
                if marker["name"] == "مقابر بني حسن"
            )
        ]
    }
},

"central-upper-egypt": {
    "intro": (
        "يتميز إقليم وسط الصعيد بعراقته "
        "التاريخية وتنوع تراثه الحضاري، ويجمع "
        "بين الآثار المصرية القديمة والأديرة "
        "والكنائس والمساجد التاريخية."
    ),

    "history": (
        "تمتد جذور الإقليم إلى عصور مصر "
        "القديمة، وكانت أسيوط مركزًا إداريًا "
        "ودينيًا مهمًا عبر فترات تاريخية "
        "متعددة. وتضم آثارًا فرعونية وقبطية "
        "وإسلامية تعكس تعاقب الحضارات عليها."
    ),

    "location": (
        "يقع إقليم وسط الصعيد في الجزء "
        "الأوسط من وادي النيل، ويضم محافظة "
        "أسيوط، التي تحدها المنيا شمالًا "
        "وسوهاج جنوبًا."
    ),

    "governorates": [
        {"id": 20, "name": "أسيوط"}
    ],

    "landmarks": [
        "دير المحرق",
        "مقابر مير",
        "الجامع الأموي الكبير",
        "دير السيدة العذراء بدرنكة",
        "مقابر الهمامية",
        "هرم خوي"
    ],

    "famous_for": [
        "التراث القبطي والأديرة التاريخية",
        "الآثار المصرية القديمة",
        "صناعة السجاد والكليم",
        "المعالم الإسلامية التاريخية",
        "جامعة أسيوط",
        "الصناعات النسيجية والأثاث"
    ],

    "gallery": GOVERNORATE_DETAILS[20]["gallery"],

    "map": GOVERNORATE_DETAILS[20]["map"]
},

"south-upper-egypt": {
    "intro": (
        "يتميز إقليم جنوب الصعيد بتنوعه "
        "الحضاري والتاريخي، ويضم مجموعة من "
        "أشهر الآثار المصرية القديمة، إلى "
        "جانب الأديرة والكنائس والمساجد "
        "التاريخية والتراث النوبي الأصيل."
    ),

    "history": (
        "شهد الإقليم ازدهارًا حضاريًا كبيرًا "
        "منذ العصور المصرية القديمة، وضم "
        "مراكز دينية وسياسية مهمة مثل أبيدوس "
        "وطيبة ودندرة. كما ازدهرت فيه "
        "الحضارة النوبية، وانتشرت الأديرة "
        "والمنشآت الإسلامية والقبطية عبر "
        "العصور المختلفة."
    ),

    "location": (
        "يقع إقليم جنوب الصعيد في الجزء "
        "الجنوبي من وادي النيل، ويضم "
        "محافظات سوهاج وقنا والأقصر وأسوان. "
        "ويمتد من جنوب أسيوط حتى الحدود "
        "المصرية السودانية."
    ),

    "governorates": [
        {"id": 21, "name": "سوهاج"},
        {"id": 22, "name": "قنا"},
        {"id": 23, "name": "الأقصر"},
        {"id": 24, "name": "أسوان"}
    ],

    "landmarks": [
        "معبد سيتي الأول",
        "الدير الأبيض",
        "معبد دندرة",
        "قصر الأمير يوسف كمال",
        "معابد الكرنك",
        "وادي الملوك",
        "معبدا أبو سمبل",
        "معبد فيلة"
    ],

    "famous_for": [
        "معابد ومقابر مصر القديمة",
        "الحضارة النوبية والتراث النوبي",
        "الأديرة القبطية التاريخية",
        "السياحة الثقافية والأثرية",
        "نهر النيل والرحلات النيلية",
        "الحرف اليدوية والصناعات التقليدية"
    ],

    "gallery": [
        next(
            item for item in GOVERNORATE_DETAILS[21]["gallery"]
            if item["title"] == "معبد سيتي الأول"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[21]["gallery"]
            if item["title"] == "الدير الأبيض"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[22]["gallery"]
            if item["title"] == "معبد دندرة"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[22]["gallery"]
            if item["title"] == "قصر الأمير يوسف كمال"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[23]["gallery"]
            if item["title"] == "معابد الكرنك"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[23]["gallery"]
            if item["title"] == "وادي الملوك"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[24]["gallery"]
            if item["title"] == "معبدا أبو سمبل"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[24]["gallery"]
            if item["title"] == "معبد فيلة"
        )
    ],

    "map": {
        "center": [25.2, 32.0],
        "zoom": 7,
        "markers": [
            next(
                marker for marker in GOVERNORATE_DETAILS[21]["map"]["markers"]
                if marker["name"] == "معبد سيتي الأول"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[21]["map"]["markers"]
                if marker["name"] == "الدير الأبيض"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[22]["map"]["markers"]
                if marker["name"] == "معبد دندرة"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[22]["map"]["markers"]
                if marker["name"] == "قصر الأمير يوسف كمال"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[23]["map"]["markers"]
                if marker["name"] == "معابد الكرنك"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[23]["map"]["markers"]
                if marker["name"] == "وادي الملوك"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[24]["map"]["markers"]
                if marker["name"] == "معبدا أبو سمبل"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[24]["map"]["markers"]
                if marker["name"] == "معبد فيلة"
            )
        ]
    }
},

"border-governorates": {
    "intro": (
        "تتميز المحافظات الحدودية باتساع مساحتها "
        "وتنوع طبيعتها بين السواحل البحرية "
        "والواحات والصحاري، كما تضم مواقع "
        "أثرية وتاريخية ومحميات طبيعية وتراثًا "
        "ثقافيًا مميزًا."
    ),

    "history": (
        "شهدت المحافظات الحدودية تاريخًا طويلًا "
        "من الاستقرار البشري والتجارة والتنقل، "
        "وضمت طرقًا للقوافل ومواقع للتعدين "
        "ومراكز حضارية ودينية. كما احتفظت "
        "بآثار من العصور المصرية القديمة "
        "واليونانية والرومانية والإسلامية."
    ),

    "location": (
        "يمتد الإقليم عبر أجزاء واسعة من "
        "شرق وغرب وشمال مصر، ويضم محافظات "
        "البحر الأحمر والوادي الجديد ومطروح."
    ),

    "governorates": [
        {"id": 25, "name": "البحر الأحمر"},
        {"id": 26, "name": "الوادي الجديد"},
        {"id": 27, "name": "مطروح"}
    ],

    "landmarks": [
        "قلعة القصير العثمانية",
        "محمية وادي الجمال",
        "معبد هيبس",
        "جبانة البجوات",
        "قلعة شالي",
        "حمام كليوباترا"
    ],

    "famous_for": [
        "السواحل والشعاب المرجانية",
        "الواحات والصحراء الغربية",
        "المحميات الطبيعية",
        "الآثار المصرية القديمة",
        "الأديرة والمواقع الدينية التاريخية",
        "التراث السيوي والواحات"
    ],

    "gallery": [
        next(
            item for item in GOVERNORATE_DETAILS[25]["gallery"]
            if item["title"] == "قلعة القصير العثمانية"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[25]["gallery"]
            if item["title"] == "محمية وادي الجمال"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[26]["gallery"]
            if item["title"] == "معبد هيبس"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[26]["gallery"]
            if item["title"] == "جبانة البجوات"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[27]["gallery"]
            if item["title"] == "قلعة شالي"
        ),
        next(
            item for item in GOVERNORATE_DETAILS[27]["gallery"]
            if item["title"] == "حمام كليوباترا"
        )
    ],

    "map": {
        "center": [27.0, 30.0],
        "zoom": 5,
        "markers": [
            next(
                marker for marker in GOVERNORATE_DETAILS[25]["map"]["markers"]
                if marker["name"] == "قلعة القصير العثمانية"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[25]["map"]["markers"]
                if marker["name"] == "محمية وادي الجمال"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[26]["map"]["markers"]
                if marker["name"] == "معبد هيبس"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[26]["map"]["markers"]
                if marker["name"] == "جبانة البجوات"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[27]["map"]["markers"]
                if marker["name"] == "قلعة شالي"
            ),
            next(
                marker for marker in GOVERNORATE_DETAILS[27]["map"]["markers"]
                if marker["name"] == "حمام كليوباترا"
            )
        ]
    }
},

}
