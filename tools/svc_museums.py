"""Service detail pages for Museums & Immersive Experiences.

Each entry becomes a service page under capabilities/museums/<slug>.html (and the Arabic twin under ar/).
Copy is descriptive (what we deliver and how), not claims about specific projects.
"""

SERVICES = [
    {
        "slug": "museum-development", "name": "Museum Development",
        "tagline": "From the first story to the opening day.",
        "image": "hd/museum-hero.jpg", "image2": "hd/construction-architecture.jpg",
        "intro": "We develop museums, galleries and visitor centres from the first idea to the day the doors open. Interpretive planning, architecture, fit-out, media and commissioning are brought together by one team, so the story, the building and the technology are designed to work as one.",
        "deliver": [
            ("Vision and interpretive planning", "Audience research, themes, storylines and visitor journeys that shape every gallery."),
            ("Architecture and spatial design", "Gallery layouts, circulation, sightlines and environments designed around the collection and the story."),
            ("Exhibition design", "Detailed design of displays, graphics, showcases, lighting and media for each space."),
            ("Fit-out and construction", "Interior works, finishes, services and specialist joinery delivered to museum standards."),
            ("Media and technology integration", "Audiovisual, interactive and control systems installed and tested as one platform."),
            ("Commissioning and handover", "Testing, content installation, staff training and documentation for a smooth opening."),
        ],
        "uses": ["National and regional museums", "Heritage and cultural sites", "Visitor and interpretation centres", "Corporate museums and galleries", "Science and discovery centres", "Memorials and commemorative spaces"],
        "outcomes": [
            ("A story visitors follow", "A clear narrative that guides people from the first gallery to the last."),
            ("One accountable team", "Design, construction and technology coordinated under a single delivery team."),
            ("Collections presented with care", "Spaces, showcases and lighting that protect objects and show them at their best."),
            ("Ready to operate", "Staff trained and systems documented so the museum runs well from day one."),
        ],
    },
    {
        "slug": "interactive-exhibitions", "name": "Interactive Exhibitions",
        "tagline": "Exhibits that invite visitors to take part.",
        "image": "hd/museum-touch.jpg", "image2": "hd/rental-live-interaction.jpg",
        "intro": "We design and build interactive exhibits that turn visitors from viewers into participants. Touch, motion and sensor-driven experiences are developed around the learning goals of each exhibit, then engineered to perform reliably in busy public spaces.",
        "deliver": [
            ("Interactive concept design", "Exhibit ideas shaped around the story, the audience and what each visitor should take away."),
            ("Touch and multi-user tables", "Touchscreens and tables that let individuals and groups explore content together."),
            ("Motion and sensor interaction", "Gesture, proximity and floor-based interaction that responds as visitors move."),
            ("Hands-on and mechanical exhibits", "Physical exhibits with buttons, dials and mechanisms combined with media and lighting."),
            ("Software and content development", "Bilingual applications, games and media produced in-house for each exhibit."),
            ("Robust installation", "Hardware selected, enclosed and tested for continuous public use and easy maintenance."),
        ],
        "uses": ["Museums and galleries", "Science and discovery centres", "Children's museums and learning spaces", "Visitor and interpretation centres", "Corporate showrooms", "Exhibitions and events"],
        "outcomes": [
            ("Active engagement", "Visitors who explore, experiment and stay longer at each exhibit."),
            ("Learning that sticks", "Ideas understood through doing, not only through reading."),
            ("Something for every age", "Experiences designed for families, students and specialists alike."),
            ("Dependable in daily use", "Exhibits built to withstand heavy use with minimal downtime."),
        ],
    },
    {
        "slug": "immersive-experiences", "name": "Immersive Experiences",
        "tagline": "Environments that surround the audience.",
        "image": "hd/museum-immersive.jpg", "image2": "hd/museum-dome.jpg",
        "intro": "We create immersive environments where projection, LED, spatial sound and lighting surround the audience with a story. Each experience is designed as a complete space, with the content, the technology and the room engineered together from the start.",
        "deliver": [
            ("Experience concept and storyboard", "Creative direction, narrative and storyboards that define what the audience will see, hear and feel."),
            ("Projection mapping", "Multi-projector systems mapped onto walls, floors, domes and objects with seamless blending."),
            ("LED environments", "Large-format and curved LED surfaces that wrap the audience in high-brightness imagery."),
            ("Spatial sound", "Multi-channel audio designed so sound moves through the space with the content."),
            ("Show control and lighting", "Centralised control of media, lighting, sound and effects for consistent, timed shows."),
            ("Content production", "Immersive content, animation and soundtracks produced for the exact geometry of the space."),
        ],
        "uses": ["Immersive galleries", "Domes and planetariums", "Museums and heritage sites", "Visitor attractions and destinations", "Brand experience centres", "Exhibitions and events"],
        "outcomes": [
            ("A complete experience", "Image, sound and light working together as one environment."),
            ("Stories that move people", "Moments visitors feel as well as see, and remember afterwards."),
            ("Content that can evolve", "Systems that allow new shows and seasonal programmes to be added."),
            ("Simple to run", "Shows that start, schedule and recover with minimal operator effort."),
        ],
    },
    {
        "slug": "exhibition-solutions", "name": "Exhibition Solutions",
        "tagline": "Every element working as one experience.",
        "image": "hd/av-led-experience.jpg", "image2": "hd/rental-led-cube.jpg",
        "intro": "We supply and integrate the elements that make an exhibition work: showcases, lighting, media, graphics and content. Each is specified, coordinated and installed as part of a single design, so the result reads as one coherent experience rather than a collection of parts.",
        "deliver": [
            ("Museum showcases", "Display cases with controlled environments, security and access suited to the objects they hold."),
            ("Exhibition lighting", "Lighting designs that reveal objects and spaces while respecting conservation needs."),
            ("Audiovisual and media systems", "Screens, projection, audio and media players integrated into the exhibition design."),
            ("Graphics and wayfinding", "Bilingual graphics, labels and signage that guide visitors and support the story."),
            ("Content integration", "Films, interactive applications and media content loaded, synchronised and tested in place."),
            ("Maintenance and support", "Preventive maintenance, content updates and technical support after opening."),
        ],
        "uses": ["Permanent exhibitions", "Temporary and touring exhibitions", "Museums and galleries", "Corporate showrooms", "Brand experience centres", "Visitor and interpretation centres"],
        "outcomes": [
            ("A coherent result", "Showcases, light, media and graphics designed and delivered as one."),
            ("Objects shown at their best", "Presentation that balances visibility, protection and atmosphere."),
            ("Fewer interfaces to manage", "One team coordinating every supplier, system and trade."),
            ("Lasting performance", "Exhibitions kept running and up to date long after opening."),
        ],
    },
]

AR = {
    # Museum Development
    "Museum Development": "تطوير المتاحف",
    "From the first story to the opening day.": "من الفكرة الأولى إلى يوم الافتتاح.",
    "We develop museums, galleries and visitor centres from the first idea to the day the doors open. Interpretive planning, architecture, fit-out, media and commissioning are brought together by one team, so the story, the building and the technology are designed to work as one.":
        "نطوّر المتاحف وصالات العرض ومراكز الزوار من الفكرة الأولى حتى يوم افتتاح الأبواب. يجمع فريق واحد التخطيط التفسيري والعمارة والتشطيبات الداخلية والوسائط والتشغيل التجريبي، لتُصمَّم القصة والمبنى والتقنية لتعمل معًا كمنظومة واحدة.",
    "Vision and interpretive planning": "الرؤية والتخطيط التفسيري",
    "Audience research, themes, storylines and visitor journeys that shape every gallery.":
        "دراسة الجمهور والمحاور والسرديات ومسارات الزوار التي تشكّل كل قاعة عرض.",
    "Architecture and spatial design": "العمارة والتصميم المكاني",
    "Gallery layouts, circulation, sightlines and environments designed around the collection and the story.":
        "مخططات القاعات ومسارات الحركة وخطوط الرؤية والبيئات المصممة حول المقتنيات والقصة.",
    "Exhibition design": "تصميم المعارض",
    "Detailed design of displays, graphics, showcases, lighting and media for each space.":
        "التصميم التفصيلي لوسائل العرض والرسومات وخزائن العرض والإضاءة والوسائط لكل مساحة.",
    "Fit-out and construction": "التشطيبات الداخلية والإنشاء",
    "Interior works, finishes, services and specialist joinery delivered to museum standards.":
        "الأعمال الداخلية والتشطيبات والخدمات وأعمال النجارة المتخصصة المنفذة وفق معايير المتاحف.",
    "Media and technology integration": "تكامل الوسائط والتقنية",
    "Audiovisual, interactive and control systems installed and tested as one platform.":
        "تركيب الأنظمة السمعية والبصرية والتفاعلية وأنظمة التحكم واختبارها كمنصة واحدة.",
    "Commissioning and handover": "التشغيل التجريبي والتسليم",
    "Testing, content installation, staff training and documentation for a smooth opening.":
        "الاختبار وتحميل المحتوى وتدريب الكوادر والتوثيق لافتتاح سلس.",
    "National and regional museums": "المتاحف الوطنية والإقليمية",
    "Heritage and cultural sites": "المواقع التراثية والثقافية",
    "Visitor and interpretation centres": "مراكز الزوار ومراكز التعريف",
    "Corporate museums and galleries": "متاحف الشركات وصالات عرضها",
    "Science and discovery centres": "مراكز العلوم والاستكشاف",
    "Memorials and commemorative spaces": "النُّصب والمساحات التذكارية",
    "A story visitors follow": "قصة يتتبعها الزوار",
    "A clear narrative that guides people from the first gallery to the last.":
        "سردية واضحة ترافق الزوار من القاعة الأولى إلى الأخيرة.",
    "One accountable team": "فريق واحد مسؤول",
    "Design, construction and technology coordinated under a single delivery team.":
        "تنسيق التصميم والإنشاء والتقنية تحت مظلة فريق تنفيذ واحد.",
    "Collections presented with care": "مقتنيات تُعرض بعناية",
    "Spaces, showcases and lighting that protect objects and show them at their best.":
        "مساحات وخزائن عرض وإضاءة تحمي القطع وتُظهرها في أفضل صورة.",
    "Ready to operate": "جاهزية للتشغيل",
    "Staff trained and systems documented so the museum runs well from day one.":
        "كوادر مدرّبة وأنظمة موثّقة ليعمل المتحف بكفاءة منذ اليوم الأول.",

    # Interactive Exhibitions
    "Interactive Exhibitions": "المعارض التفاعلية",
    "Exhibits that invite visitors to take part.": "معروضات تدعو الزوار إلى المشاركة.",
    "We design and build interactive exhibits that turn visitors from viewers into participants. Touch, motion and sensor-driven experiences are developed around the learning goals of each exhibit, then engineered to perform reliably in busy public spaces.":
        "نصمم وننفذ معروضات تفاعلية تحوّل الزوار من مشاهدين إلى مشاركين. نطوّر تجارب تعتمد على اللمس والحركة وأجهزة الاستشعار حول الأهداف التعليمية لكل معروض، ثم نهندسها لتعمل بموثوقية في المساحات العامة المزدحمة.",
    "Interactive concept design": "تصميم المفاهيم التفاعلية",
    "Exhibit ideas shaped around the story, the audience and what each visitor should take away.":
        "أفكار للمعروضات تُبنى حول القصة والجمهور وما ينبغي أن يخرج به كل زائر.",
    "Touch and multi-user tables": "الشاشات والطاولات اللمسية متعددة المستخدمين",
    "Touchscreens and tables that let individuals and groups explore content together.":
        "شاشات وطاولات لمسية تتيح للأفراد والمجموعات استكشاف المحتوى معًا.",
    "Motion and sensor interaction": "التفاعل بالحركة وأجهزة الاستشعار",
    "Gesture, proximity and floor-based interaction that responds as visitors move.":
        "تفاعل بالإيماءات والاقتراب وعبر الأرضيات يستجيب لحركة الزوار.",
    "Hands-on and mechanical exhibits": "المعروضات اليدوية والميكانيكية",
    "Physical exhibits with buttons, dials and mechanisms combined with media and lighting.":
        "معروضات مادية بأزرار ومقابض وآليات تتكامل مع الوسائط والإضاءة.",
    "Software and content development": "تطوير البرمجيات والمحتوى",
    "Bilingual applications, games and media produced in-house for each exhibit.":
        "تطبيقات وألعاب ووسائط ثنائية اللغة ننتجها داخليًا لكل معروض.",
    "Robust installation": "تركيب متين",
    "Hardware selected, enclosed and tested for continuous public use and easy maintenance.":
        "أجهزة تُختار وتُحصَّن وتُختبر للاستخدام العام المتواصل وسهولة الصيانة.",
    "Museums and galleries": "المتاحف وصالات العرض",
    "Children's museums and learning spaces": "متاحف الأطفال ومساحات التعلّم",
    "Corporate showrooms": "صالات عرض الشركات",
    "Exhibitions and events": "المعارض والفعاليات",
    "Active engagement": "تفاعل فعّال",
    "Visitors who explore, experiment and stay longer at each exhibit.":
        "زوار يستكشفون ويجرّبون ويمكثون وقتًا أطول عند كل معروض.",
    "Learning that sticks": "تعلّم يرسخ في الذاكرة",
    "Ideas understood through doing, not only through reading.":
        "أفكار تُفهم بالممارسة، لا بالقراءة وحدها.",
    "Something for every age": "تجربة لكل الأعمار",
    "Experiences designed for families, students and specialists alike.":
        "تجارب مصممة للعائلات والطلاب والمختصين على حد سواء.",
    "Dependable in daily use": "موثوقية في الاستخدام اليومي",
    "Exhibits built to withstand heavy use with minimal downtime.":
        "معروضات مصممة لتحمّل الاستخدام المكثف بأقل قدر من التوقف.",

    # Immersive Experiences
    "Immersive Experiences": "التجارب الغامرة",
    "Environments that surround the audience.": "بيئات تحيط بالجمهور من كل جانب.",
    "We create immersive environments where projection, LED, spatial sound and lighting surround the audience with a story. Each experience is designed as a complete space, with the content, the technology and the room engineered together from the start.":
        "نبتكر بيئات غامرة يحيط فيها الإسقاط الضوئي وشاشات LED والصوت المكاني والإضاءة بالجمهور ليعيش القصة. نصمم كل تجربة كمساحة متكاملة، يُهندَس فيها المحتوى والتقنية والمكان معًا منذ البداية.",
    "Experience concept and storyboard": "مفهوم التجربة واللوحات القصصية",
    "Creative direction, narrative and storyboards that define what the audience will see, hear and feel.":
        "توجيه إبداعي وسرد ولوحات قصصية تحدد ما سيراه الجمهور ويسمعه ويشعر به.",
    "Projection mapping": "الإسقاط الضوئي ثلاثي الأبعاد",
    "Multi-projector systems mapped onto walls, floors, domes and objects with seamless blending.":
        "أنظمة إسقاط متعددة الأجهزة تُطابَق على الجدران والأرضيات والقباب والمجسمات بدمج سلس.",
    "LED environments": "بيئات LED",
    "Large-format and curved LED surfaces that wrap the audience in high-brightness imagery.":
        "أسطح LED كبيرة ومنحنية تغمر الجمهور بصور عالية السطوع.",
    "Spatial sound": "الصوت المكاني",
    "Multi-channel audio designed so sound moves through the space with the content.":
        "صوت متعدد القنوات مصمم لينتقل عبر المساحة متزامنًا مع المحتوى.",
    "Show control and lighting": "التحكم بالعروض والإضاءة",
    "Centralised control of media, lighting, sound and effects for consistent, timed shows.":
        "تحكم مركزي بالوسائط والإضاءة والصوت والمؤثرات لعروض منتظمة ومحددة التوقيت.",
    "Content production": "إنتاج المحتوى",
    "Immersive content, animation and soundtracks produced for the exact geometry of the space.":
        "محتوى غامر ورسوم متحركة ومقاطع صوتية تُنتج وفق أبعاد المساحة بدقة.",
    "Immersive galleries": "القاعات الغامرة",
    "Domes and planetariums": "القباب والقبب الفلكية",
    "Museums and heritage sites": "المتاحف والمواقع التراثية",
    "Visitor attractions and destinations": "مناطق الجذب والوجهات السياحية",
    "Brand experience centres": "مراكز تجربة العلامات التجارية",
    "A complete experience": "تجربة متكاملة",
    "Image, sound and light working together as one environment.":
        "الصورة والصوت والضوء تعمل معًا كبيئة واحدة.",
    "Stories that move people": "قصص تلامس الوجدان",
    "Moments visitors feel as well as see, and remember afterwards.":
        "لحظات يشعر بها الزوار كما يرونها، ويتذكرونها بعد انتهائها.",
    "Content that can evolve": "محتوى قابل للتجدد",
    "Systems that allow new shows and seasonal programmes to be added.":
        "أنظمة تتيح إضافة عروض جديدة وبرامج موسمية.",
    "Simple to run": "سهولة في التشغيل",
    "Shows that start, schedule and recover with minimal operator effort.":
        "عروض تبدأ وتُجدول وتستعيد عملها بأقل جهد من المشغّل.",

    # Exhibition Solutions
    "Exhibition Solutions": "حلول المعارض",
    "Every element working as one experience.": "كل عنصر يعمل ضمن تجربة واحدة.",
    "We supply and integrate the elements that make an exhibition work: showcases, lighting, media, graphics and content. Each is specified, coordinated and installed as part of a single design, so the result reads as one coherent experience rather than a collection of parts.":
        "نورّد ونُكامل العناصر التي يقوم عليها المعرض: خزائن العرض والإضاءة والوسائط والرسومات والمحتوى. نحدد مواصفات كل عنصر وننسقه ونركّبه ضمن تصميم واحد، لتبدو النتيجة تجربة متماسكة لا مجرد مجموعة من الأجزاء.",
    "Museum showcases": "خزائن العرض المتحفية",
    "Display cases with controlled environments, security and access suited to the objects they hold.":
        "خزائن عرض ببيئات مُتحكَّم بها وأنظمة أمان ووصول تلائم القطع التي تحتويها.",
    "Exhibition lighting": "إضاءة المعارض",
    "Lighting designs that reveal objects and spaces while respecting conservation needs.":
        "تصاميم إضاءة تُبرز القطع والمساحات مع مراعاة متطلبات الحفظ والصون.",
    "Audiovisual and media systems": "الأنظمة السمعية والبصرية وأنظمة الوسائط",
    "Screens, projection, audio and media players integrated into the exhibition design.":
        "شاشات وأجهزة إسقاط وأنظمة صوت ومشغلات وسائط مدمجة في تصميم المعرض.",
    "Graphics and wayfinding": "الرسومات واللوحات الإرشادية",
    "Bilingual graphics, labels and signage that guide visitors and support the story.":
        "رسومات وبطاقات تعريفية ولوحات ثنائية اللغة ترشد الزوار وتدعم القصة.",
    "Content integration": "تكامل المحتوى",
    "Films, interactive applications and media content loaded, synchronised and tested in place.":
        "أفلام وتطبيقات تفاعلية ومحتوى وسائط يُحمَّل ويُزامَن ويُختبر في الموقع.",
    "Maintenance and support": "الصيانة والدعم",
    "Preventive maintenance, content updates and technical support after opening.":
        "صيانة وقائية وتحديثات للمحتوى ودعم فني بعد الافتتاح.",
    "Permanent exhibitions": "المعارض الدائمة",
    "Temporary and touring exhibitions": "المعارض المؤقتة والمتنقلة",
    "A coherent result": "نتيجة متماسكة",
    "Showcases, light, media and graphics designed and delivered as one.":
        "خزائن العرض والإضاءة والوسائط والرسومات تُصمَّم وتُنفَّذ كوحدة واحدة.",
    "Objects shown at their best": "قطع تُعرض في أفضل صورة",
    "Presentation that balances visibility, protection and atmosphere.":
        "عرض يوازن بين الوضوح والحماية والأجواء.",
    "Fewer interfaces to manage": "جهات أقل للتنسيق",
    "One team coordinating every supplier, system and trade.":
        "فريق واحد ينسّق جميع الموردين والأنظمة والتخصصات.",
    "Lasting performance": "أداء مستدام",
    "Exhibitions kept running and up to date long after opening.":
        "معارض تبقى عاملة ومحدّثة لفترة طويلة بعد الافتتاح.",
}
