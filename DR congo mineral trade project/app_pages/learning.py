import streamlit as st


USGS_DRC = "https://www.usgs.gov/centers/national-minerals-information-center/congo-kinshasa"
USGS_COPPER = "https://www.usgs.gov/centers/national-minerals-information-center/copper-statistics-and-information"
USGS_COBALT = "https://pubs.usgs.gov/publication/sir20255021/full"
USGS_TANTALUM = "https://www.usgs.gov/centers/national-minerals-information-center/niobium-and-tantalum-statistics-and-information"
EITI_DRC = "https://eiti.org/countries/democratic-republic-congo"


MINERAL_EMOJIS = {
    "Copper": "🟠",
    "Cobalt": "🔵",
    "Coltan → tantalum and niobium": "⚫",
}

OBJECT_EMOJIS = {
    "Smartphone": "📱",
    "Electric car": "🚗",
    "Power grid": "⚡",
    "Jet engine": "✈️",
}

MINERALS = {
    "Copper": {
        "symbol": "Cu",
        "what": "Copper is a metal that conducts electricity and heat very well.",
        "uses": "Power cables, building wiring, motors, electronics, and renewable-energy systems.",
        "connection": "Copper's electrical conductivity helps electricity move through wires and cables.",
        "drc": "The DRC is a major copper producer. Copper ore and refined copper are different products, so trade data needs to name which one it counts.",
        "source": ("USGS copper information", USGS_COPPER),
        "icon": ":material/cable:",
        "image": "https://upload.wikimedia.org/wikipedia/commons/a/a3/Copper_ore.jpg",
        "image_caption": "Copper ore specimen · origin not specified",
        "image_credit": ("Hi-Res Images of Chemical Elements · CC BY 3.0", "https://commons.wikimedia.org/wiki/File:Copper_ore.jpg"),
    },
    "Cobalt": {
        "symbol": "Co",
        "what": "Cobalt is a metal used in several kinds of products and materials.",
        "uses": "Some rechargeable-battery chemistries and high-temperature metal alloys, including alloys for jet engines.",
        "connection": "Some lithium-ion batteries use cobalt in their cathodes. Other battery designs use less cobalt or none, so not every battery contains it.",
        "drc": "USGS estimates the DRC produced about 75% of the world's cobalt in 2024. The estimate and year matter when comparing numbers.",
        "source": ("USGS cobalt summary", USGS_COBALT),
        "icon": ":material/battery_charging_full:",
        "image": "https://upload.wikimedia.org/wikipedia/commons/6/62/Cobalt_ore_2.jpg",
        "image_caption": "Cobalt ore specimen · origin not specified",
        "image_credit": ("Hi-Res Images of Chemical Elements · CC BY 3.0", "https://commons.wikimedia.org/wiki/File:Cobalt_ore_2.jpg"),
    },
    "Coltan → tantalum and niobium": {
        "symbol": "Ore group → Ta and Nb",
        "what": "Coltan is a common name for columbite–tantalite ore. Processing can recover the metals tantalum and niobium from the ore.",
        "uses": "Tantalum is used in small electronic capacitors; tantalum and niobium also have other industrial uses.",
        "connection": "Some electronic components use tantalum capacitors. Coltan is the ore, not the finished capacitor or the metal itself.",
        "drc": "The DRC produces columbite–tantalite concentrates. USGS estimated it accounted for about 51% of world tantalum output in 2024.",
        "source": ("USGS niobium and tantalum information", USGS_TANTALUM),
        "icon": ":material/memory:",
        "image": "https://upload.wikimedia.org/wikipedia/commons/d/d3/Can10.jpg",
        "image_caption": "Coltan mine · Masisi Territory, DRC",
        "image_credit": ("Dit33 · CC BY-SA 3.0", "https://commons.wikimedia.org/wiki/File:Can10.jpg"),
    },
}


OBJECTS = {
    "Smartphone": {
        "Copper": "Carries electrical signals and power in wiring and electronic parts.",
        "Cobalt": "May be part of the battery chemistry; some phones use battery designs with less cobalt or none.",
        "Coltan → tantalum and niobium": "Tantalum capacitors are used in some electronic equipment. A phone's exact materials depend on its design.",
    },
    "Electric car": {
        "Copper": "Used in wiring, motors, and charging equipment.",
        "Cobalt": "Some lithium-ion battery chemistries use cobalt; others reduce or avoid it.",
        "Coltan → tantalum and niobium": "Tantalum capacitors can be used in electronic components, though the exact mix varies by vehicle.",
    },
    "Power grid": {
        "Copper": "Carries electricity in cables, transformers, and building wiring.",
        "Cobalt": "Cobalt is not the main conductor in grid wires; it is used in other products such as some batteries and alloys.",
        "Coltan → tantalum and niobium": "Tantalum may be used in specialized electronic components that help control equipment.",
    },
    "Jet engine": {
        "Copper": "Copper wiring can carry power and signals in aircraft systems.",
        "Cobalt": "Cobalt-containing superalloys can withstand high temperatures in some engine applications.",
        "Coltan → tantalum and niobium": "Tantalum has specialized industrial uses; it is not the main material in a jet engine's hot section.",
    },
}


CHAIN_STAGES = {
    "1 · Rock and ore": (
        "A mineral deposit contains useful minerals mixed with other rock. "
        "The ore has to be located and studied before it can be mined."
    ),
    "2 · Sort and concentrate": (
        "Processing separates valuable mineral material from some of the surrounding "
        "rock. The methods depend on the ore and the mine."
    ),
    "3 · Refine or process": (
        "Further processing makes a metal or chemical product that manufacturers can "
        "use. Copper, cobalt, and tantalum each follow different routes."
    ),
    "4 · Make components": (
        "Materials may travel to another facility or country to become wires, battery "
        "materials, capacitors, or other components."
    ),
    "5 · Build, reuse, recycle": (
        "Factories put components into products. Repair and recycling can recover "
        "materials and reduce the need for some new mining."
    ),
}


CAREER_PATHS = {
    "I like rocks, maps, and discovering places": {
        "roles": "Geologist · GIS mapping specialist · exploration technician",
        "subjects": "Earth science, geography, mathematics, and mapping",
        "what": "These roles study rocks and maps to understand where resources may be found.",
    },
    "I like building, fixing, and solving engineering problems": {
        "roles": "Mining engineer · electrical engineer · processing technician",
        "subjects": "Mathematics, physics, design, and engineering",
        "what": "These roles design and maintain equipment and processes, with safety in mind.",
    },
    "I care about clean water, land, and wildlife": {
        "roles": "Environmental scientist · water-quality technician · restoration specialist",
        "subjects": "Biology, chemistry, earth science, and environmental studies",
        "what": "These roles measure environmental conditions and help plan ways to prevent or repair harm.",
    },
    "I enjoy chemistry and experiments": {
        "roles": "Metallurgist · laboratory technician · materials scientist",
        "subjects": "Chemistry, physics, mathematics, and laboratory skills",
        "what": "These roles test materials and find ways to process or reuse them.",
    },
    "I like computers, patterns, and data": {
        "roles": "Data analyst · software developer · remote-sensing specialist",
        "subjects": "Mathematics, computer science, statistics, and geography",
        "what": "These roles use data and technology to map sites, monitor safety, and follow materials.",
    },
    "I want to help people and communities": {
        "roles": "Teacher · public-health worker · community-development specialist",
        "subjects": "Communication, science, languages, civics, and public health",
        "what": "Many people help communities understand choices, improve safety, and share information.",
    },
}


CAREER_AREAS = [
    {
        "title": "🪨 Earth, geology & maps",
        "roles": "Geologist · exploration technician · GIS and mapping specialist · mine surveyor",
        "focus": "Study rocks, map land, and help teams understand where resources may be found.",
        "subjects": "Earth science, geography, mathematics, and computing",
    },
    {
        "title": "⚙️ Engineering & mineral processing",
        "roles": "Mining engineer · geotechnical engineer · metallurgist · laboratory technician",
        "focus": "Plan safer operations, design equipment, and test or process mineral materials.",
        "subjects": "Mathematics, physics, chemistry, design, and engineering",
    },
    {
        "title": "🌿 Environment, water & safety",
        "roles": "Environmental scientist · water-quality technician · occupational safety specialist · restoration officer",
        "focus": "Monitor water and land, protect workers, and plan for responsible mine closure.",
        "subjects": "Biology, chemistry, earth science, health, and environmental studies",
    },
    {
        "title": "📊 Data, business & communities",
        "roles": "Data analyst · supply-chain specialist · economist · teacher · community-development worker",
        "focus": "Use data and communication to understand trade, jobs, public revenue, and community priorities.",
        "subjects": "Mathematics, statistics, computer science, economics, languages, and civics",
    },
]


DRC_UNIVERSITY_OPTIONS = [
    {
        "name": "University of Lubumbashi (UNILU)",
        "city": "Lubumbashi · Haut-Katanga",
        "programs": "Mining engineering, geology, metallurgy, industrial chemistry",
        "fit": "Exploration, mine planning, mineral processing, laboratory work",
        "url": "https://www.unilu.ac.cd/facultes-et-enseignement/",
    },
    {
        "name": "University of Kolwezi (UNIKOL)",
        "city": "Kolwezi · Lualaba",
        "programs": "Mining geology and geotechnical engineering",
        "fit": "Rocks, mineral deposits, field observations, ground and slope safety",
        "url": "https://unikol.ac.cd/programs/",
    },
    {
        "name": "University of Kinshasa (UNIKIN)",
        "city": "Kinshasa",
        "programs": "Geosciences (geology and geomatics), chemistry, mathematics, statistics, computing, environmental science",
        "fit": "Geology, maps and GIS, data, chemistry, environmental monitoring",
        "url": "https://minesursi.gouv.cd/images/Maquette%20Faculte%20des%20sciences%20et%20technologie%20Chimie%20Geosciences%20Mathematiques%20Statistique%20et%20Informatique%20Physique%20Sciences%20de%20la%20vie%20Sciences%20et%20gestion%20environnement.pdf",
    },
    {
        "name": "Université Mapon",
        "city": "Kindu · Maniema",
        "programs": "Mining, electrical, computer and mechanical engineering",
        "fit": "Engineering, equipment, technology, maintenance and problem-solving",
        "url": "https://universitemapon.ac.cd/en/facultes/polytechnique/",
    },
]


INTERNATIONAL_UNIVERSITY_OPTIONS = [
    {
        "name": "University of Zambia · School of Mines",
        "city": "Lusaka · Zambia",
        "programs": "Mining engineering, geology, geotechnical engineering, metallurgy, occupational safety and environment",
        "fit": "A nearby regional option for mining, geology, processing, and safety careers",
        "url": "https://www.mines.unza.zm/mines/undergraduates",
    },
    {
        "name": "University of the Witwatersrand (Wits)",
        "city": "Johannesburg · South Africa",
        "programs": "Mining engineering",
        "fit": "Mine design, mineral resources, engineering, environment, and safety",
        "url": "https://www.wits.ac.za/course-finder/undergraduate/ebe/mining-engineering/",
    },
    {
        "name": "University of British Columbia (UBC)",
        "city": "Vancouver · Canada",
        "programs": "Geological engineering, with geotechnical, environmental, and natural-resources areas",
        "fit": "Geology, mine-related ground conditions, water, and environmental work",
        "url": "https://engineering.ubc.ca/programs/undergraduate/geological-engineering",
    },
    {
        "name": "University of Arizona",
        "city": "Tucson · United States",
        "programs": "Mining engineering",
        "fit": "Mine planning, operations, equipment, data, and mineral economics",
        "url": "https://environment.arizona.edu/major/mining-engineering",
    },
]


MINE_MAPS = {
    "Kamoa–Kakula copper complex": {
        "area": "About 25 km west of Kolwezi, Lualaba",
        "url": "https://maps.google.com/maps?q=Kamoa-Kakula%20Copper%20Mine%2C%20DRC&t=k&z=11&output=embed",
        "source": "https://www.kamoacopper.com/en/operations/",
    },
    "Tenke Fungurume mine": {
        "area": "Tenke–Fungurume area, Lualaba",
        "url": "https://maps.google.com/maps?q=Tenke%20Fungurume%20Mine%2C%20DRC&t=k&z=11&output=embed",
        "source": "https://ctcpm.cd/datawarehouse.ctcpm.cd/public/activite/mine/mine",
    },
    "Mutanda mining area": {
        "area": "About 40 km east of Kolwezi, Lualaba",
        "url": "https://maps.google.com/maps?q=Mutanda%20Mining%2C%20Kolwezi%2C%20DRC&t=k&z=11&output=embed",
        "source": "https://www.glencore.com/.rest/api/v1/documents/11478542d134a3cc42f91597385eca03/2024%2BMutanda%2BMining%2BResponsible%2BSupply%2BChain%2BDue%2BDiligence%2BReport.pdf",
    },
}


STUDENT_FAQ = [
    (
        "What is the difference between a mineral and an ore?",
        "A mineral is a naturally occurring material with a particular composition. An ore is rock that contains minerals people can usefully recover. Coltan is an ore name; tantalum and niobium are metals that can be recovered from some coltan ores.",
    ),
    (
        "Does every phone or battery contain cobalt or tantalum?",
        "No. Products are designed differently. Some batteries use cobalt and some use less or none. Tantalum capacitors are used in some electronics, but a product's exact materials vary by model.",
    ),
    (
        "Does mining production tell us how much money communities receive?",
        "No. Production measures material output. It does not tell us by itself how much revenue becomes wages, public services, taxes, or local investment. Those questions need other evidence too.",
    ),
    (
        "Can I work in the minerals sector without working underground?",
        "Yes. People also work in geology and mapping, laboratories, engineering, water and environmental monitoring, health and safety, transport, data, teaching, law, and community development.",
    ),
    (
        "What subjects should I focus on at school?",
        "Mathematics and science are useful starting points. Add geography and computing for mapping and data, chemistry for laboratories and processing, and biology or environmental science for water, land, and wildlife work.",
    ),
]


def render_start_here() -> None:
    with st.container(border=True):
        st.badge("DISCOVER THE DRC", color="orange")
        st.title("A world of wonder beneath our feet")
        st.write(
            "Meet the minerals found in the Democratic Republic of the Congo, discover "
            "how they connect to everyday life, and imagine what curious minds can do next."
        )
        st.caption("Explore at your own pace · Follow the clues · Ask big questions")

    facts = [
        ("Cobalt · global mine output", "~75%", "DRC estimate · 2024"),
        ("Tantalum · global mine output", "~51%", "DRC estimate · 2024"),
        ("Copper · global mined output", "13%", "DRC share · 2024"),
        ("Materials to explore", "3", "Copper · cobalt · coltan"),
    ]
    fact_columns = st.columns(4)
    for column, (label, value, note) in zip(fact_columns, facts):
        with column:
            st.metric(label, value, border=True)
            st.caption(note)
    st.caption(
        "USGS 2024 estimates describe mine output—not trade value or how much income reaches communities."
    )

    st.space("small")
    left, right = st.columns([1.35, 1], gap="medium")
    with left:
        with st.container(border=True):
            st.subheader("📱 Minerals in everyday technology")
            chosen_object = st.selectbox(
                "Choose an object to investigate",
                list(OBJECTS),
                format_func=lambda item: f"{OBJECT_EMOJIS[item]}  {item}",
                key="overview_object",
            )
            for mineral, explanation in OBJECTS[chosen_object].items():
                st.markdown(f"**{mineral}:** {explanation}")
            st.caption(
                "A product's exact materials vary by model. These are examples of possible uses, not a parts list."
            )

    with right:
        with st.container(border=True):
            st.subheader("🔎 Key insights")
            st.markdown("**⚡ Copper** carries electricity in wires, cables, and many electronic products.")
            st.markdown("**🔋 Cobalt** is used in some battery chemistries; other designs use less or none.")
            st.markdown("**📱 Tantalum** from coltan ore is used in some small electronic capacitors.")
            st.caption(
                "Sources: "
                f"[USGS copper]({USGS_COPPER}) · "
                f"[USGS cobalt]({USGS_COBALT}) · "
                f"[USGS tantalum]({USGS_TANTALUM})"
            )

    st.header("Meet the materials", icon=":material/diamond:")
    st.write("Each one has its own story—from the rocks where it forms to the things people make.")
    mineral_columns = st.columns(3, gap="medium")
    for column, (name, mineral) in zip(mineral_columns, MINERALS.items()):
        with column:
            with st.container(border=True):
                st.image(mineral["image"], caption=mineral["image_caption"], width="stretch")
                st.caption(f"Photo: [{mineral['image_credit'][0]}]({mineral['image_credit'][1]})")
                st.subheader(name)
                st.caption(f"Material clue · {mineral['symbol']}")
                st.write(mineral["what"])
                st.markdown("**Where it shows up**")
                st.write(mineral["uses"])
                st.markdown(f"[Learn more: {mineral['source'][0]}]({mineral['source'][1]})")

    st.header("Follow a mineral’s journey", icon=":material/route:")
    st.write("From a deposit in the ground to a useful material—and, sometimes, a product you recognize.")
    journey_columns = st.columns(5)
    journey_symbols = ["🪨", "🧺", "⚗️", "🔧", "♻️"]
    stage_names = list(CHAIN_STAGES)
    for number, (column, stage_name, symbol) in enumerate(
        zip(journey_columns, stage_names, journey_symbols), start=1
    ):
        with column:
            with st.container(border=True, height="stretch"):
                st.markdown(f"### {symbol} {number}")
                st.markdown(f"**{stage_name.split(' · ', 1)[1]}**")
                st.caption(CHAIN_STAGES[stage_name])

    journey_left, journey_right = st.columns([1.35, 1], gap="medium")
    with journey_left:
        with st.container(border=True):
            stage_names = list(CHAIN_STAGES)
            selected_stage = st.selectbox(
                "Choose a step from ore to product",
                stage_names,
                key="overview_chain_stage",
                format_func=lambda stage: f"🪨 {stage}",
            )
            stage_number = stage_names.index(selected_stage) + 1
            st.progress(stage_number / len(stage_names), text=f"Step {stage_number} of {len(stage_names)}")
            st.write(CHAIN_STAGES[selected_stage])
            st.caption(
                "Different minerals follow different routes. This learning path does not trace one shipment."
            )

    with journey_right:
        with st.container(border=True):
            st.subheader("🌱 Ask bigger questions")
            st.write("Who benefits when mineral wealth creates jobs and public revenue?")
            st.write("How can workers, communities, water, and land be protected?")
            st.write("What details do trade records show—and what details are still missing?")
            st.caption(
                f"Explore transparency information from [DRC EITI]({EITI_DRC})."
            )


def render_mineral_lab() -> None:
    st.caption("🧪 MINERAL LAB")
    st.title("💎 Meet the materials")
    st.write(
        "Select a mineral or ore to explore what it is, where it is used, and how it connects to the DRC."
    )
    selected_name = st.selectbox("Choose a material", list(MINERALS), format_func=lambda item: f"{MINERAL_EMOJIS[item]}  {item}")
    mineral = MINERALS[selected_name]

    with st.container(border=True):
        art, details = st.columns([0.8, 1.4], vertical_alignment="center")
        with art:
            st.image(mineral["image"], caption=mineral["image_caption"], width="stretch")
            st.caption(f"Photo: [{mineral['image_credit'][0]}]({mineral['image_credit'][1]})")
        with details:
            st.subheader(f"{MINERAL_EMOJIS[selected_name]} {selected_name}")
            st.markdown(f"**Material clue:** {mineral['symbol']}")
            st.write(mineral["what"])
        st.markdown(f"**Symbol or material name:** {mineral['symbol']}")
        st.write(mineral["what"])
        st.markdown("**Where it is used**")
        st.write(mineral["uses"])
        st.markdown("**How it helps**")
        st.write(mineral["connection"])
        st.markdown("**DRC connection**")
        st.write(mineral["drc"])
        st.markdown(f"Source: [{mineral['source'][0]}]({mineral['source'][1]})")

    if selected_name.startswith("Coltan"):
        st.info(
            "💡 Remember: coltan is an ore name. Tantalum and niobium are the metals "
            "that can be recovered from it."
        )

    st.header("🛰️ Explore the Copperbelt from above")
    st.write(
        "Choose a well-known mine area to explore the landscape in Google Maps satellite view."
    )
    selected_mine = st.selectbox("Choose a mine area", list(MINE_MAPS), key="mineral_lab_mine_map")
    mine = MINE_MAPS[selected_mine]
    st.caption(f"Approximate area: {mine['area']}")
    st.iframe(mine["url"], height=430)
    st.link_button(
        "Open this satellite view in Google Maps",
        mine["url"].replace("&output=embed", ""),
    )
    st.caption(
        f"Location reference: [mine information]({mine['source']}). Satellite imagery dates vary; "
        "this map is for learning and does not show verified mine boundaries or site access."
    )


def render_everyday_technology() -> None:
    st.caption("🪨 FROM THE GROUND TO THE THINGS WE USE")
    st.title("🧭 Follow a mineral through its journey")
    st.write(
        "Mining is only one step. Materials can be processed, refined, manufactured, "
        "and recycled—sometimes in different places."
    )

    stage = st.selectbox("Explore a stage", list(CHAIN_STAGES), key="journey_stage_detail")
    stage_number = list(CHAIN_STAGES).index(stage) + 1
    st.progress(stage_number / len(CHAIN_STAGES), text=f"Journey stop {stage_number} of {len(CHAIN_STAGES)}")
    with st.container(border=True):
        st.subheader(stage)
        st.write(CHAIN_STAGES[stage])

    st.subheader("🔗 Make a connection")
    selected_object = st.selectbox(
        "Which product would you like to connect to minerals?",
        list(OBJECTS),
        format_func=lambda item: f"{OBJECT_EMOJIS[item]}  {item}",
        key="journey_object",
    )
    with st.container(border=True):
        for mineral, explanation in OBJECTS[selected_object].items():
            st.markdown(f"**{mineral}:** {explanation}")

    st.caption(
        "This is a learning diagram, not a trace of one specific shipment. A product's "
        "route and material mix depend on its source and manufacturer."
    )
    with st.expander("Explore the sources"):
        st.markdown(
            f"[USGS copper information]({USGS_COPPER}) · "
            f"[USGS cobalt summary]({USGS_COBALT}) · "
            f"[USGS tantalum information]({USGS_TANTALUM})"
        )


def render_careers_and_quiz() -> None:
    st.caption("CAREERS & STUDY · FIND YOUR NEXT STEP")
    st.title("Many ways to shape the minerals future")
    st.write(
        "A minerals career can involve rocks, engineering, clean water, business, data, "
        "or helping communities. Explore the kinds of work, then compare places to study."
    )

    st.header("1 · Explore career areas", icon=":material/work:")
    for index, area in enumerate(CAREER_AREAS):
        with st.expander(area["title"], expanded=index == 0):
            st.write(area["focus"])
            st.markdown(f"**Career options:** {area['roles']}")
            st.markdown(f"**Useful subjects:** {area['subjects']}")

    st.header("2 · Find a starting path", icon=":material/explore:")
    interest = st.selectbox(
        "What do you enjoy? Choose the statement that sounds most like you",
        list(CAREER_PATHS),
        key="career_interest_path",
    )
    path = CAREER_PATHS[interest]
    with st.container(border=True):
        st.subheader("A path that may fit you")
        st.write(path["what"])
        st.markdown(f"**Career options:** {path['roles']}")
        st.markdown(f"**School subjects to try:** {path['subjects']}")
    st.caption(
        "These are ideas to explore, not limits. Many people in the minerals sector work "
        "in manufacturing, recycling, government, universities, and community organizations."
    )

    st.header("3 · Compare universities", icon=":material/school:")
    st.write(
        "Start with options in the DRC, or explore programmes in other countries. "
        "Each link goes to an official university page."
    )

    def show_university_cards(options: list[dict[str, str]]) -> None:
        university_columns = st.columns(2, gap="medium")
        for index, university in enumerate(options):
            with university_columns[index % 2]:
                with st.container(border=True):
                    st.markdown(f"### {university['name']}")
                    st.caption(university["city"])
                    st.markdown(f"**Programmes to explore:** {university['programs']}")
                    st.write(f"**Related career areas:** {university['fit']}.")
                    st.link_button(
                        "View official programme information",
                        university["url"],
                        width="stretch",
                    )

    drc_tab, international_tab = st.tabs(["In the DRC", "🌍 Outside the DRC"])
    with drc_tab:
        show_university_cards(DRC_UNIVERSITY_OPTIONS)
    with international_tab:
        show_university_cards(INTERNATIONAL_UNIVERSITY_OPTIONS)
    st.caption(
        "Course listings and admissions can change. For study outside the DRC, check each "
        "school's international entry rules, language requirements, costs, visas, and funding."
    )

    st.header("4 · Quick mineral quiz", icon=":material/quiz:")
    with st.form("mineral_learning_quiz"):
        answer_copper = st.selectbox(
            "1. ⚡ Which metal is widely used in electrical wiring?",
            ["Choose an answer", "Copper", "Cobalt", "Tantalum"],
        )
        answer_coltan = st.selectbox(
            "2. 🪨 What does the word coltan describe?",
            [
                "Choose an answer",
                "A finished phone battery",
                "An ore that can contain tantalum and niobium minerals",
                "A type of copper wire",
            ],
        )
        answer_cobalt = st.selectbox(
            "3. 🔋 Which statement about cobalt in batteries is most accurate?",
            [
                "Choose an answer",
                "Every rechargeable battery contains cobalt",
                "Some battery chemistries use cobalt, while others use less or none",
                "Cobalt is used only in phone screens",
            ],
        )
        submitted = st.form_submit_button("✨ Check my answers", type="primary")

    if submitted:
        answer_reviews = [
            (
                "Copper and electrical wiring",
                answer_copper,
                "Copper",
                "Copper conducts electricity well, which makes it useful in wiring and cables.",
            ),
            (
                "What coltan describes",
                answer_coltan,
                "An ore that can contain tantalum and niobium minerals",
                "Coltan is an ore name. Tantalum and niobium are metals that can be recovered from it.",
            ),
            (
                "Cobalt in batteries",
                answer_cobalt,
                "Some battery chemistries use cobalt, while others use less or none",
                "Battery designs differ, so cobalt is used in some rechargeable batteries, not all of them.",
            ),
        ]
        correct_count = sum(answer == correct for _, answer, correct, _ in answer_reviews)
        st.session_state["mineral_quiz_score"] = correct_count

        if correct_count == len(answer_reviews):
            st.success("🎉 3 out of 3—excellent work. You connected the materials to their uses.")
            st.balloons()
        else:
            st.info(f"🌟 You got {correct_count} out of 3. Review the answers below, then try again.")

        with st.container(border=True):
            st.subheader("Review your answers")
            for question, answer, correct, explanation in answer_reviews:
                if answer == correct:
                    st.markdown(f"✅ **{question}**")
                    st.write(explanation)
                else:
                    st.markdown(f"↺ **{question}**")
                    if answer == "Choose an answer":
                        st.write(f"You skipped this one. Correct answer: **{correct}**.")
                    else:
                        st.write(f"Your answer: **{answer}**. Correct answer: **{correct}**.")
                    st.caption(explanation)

    with st.expander("Check the facts"):
        st.markdown(
            f"[USGS copper information]({USGS_COPPER}) · "
            f"[USGS cobalt summary]({USGS_COBALT}) · "
            f"[USGS tantalum information]({USGS_TANTALUM})"
        )

    st.header("5 · Q&A: questions learners ask", icon=":material/forum:")
    st.write("Curiosity is a great place to start. Choose a question to explore the answer.")
    for question, answer in STUDENT_FAQ:
        with st.expander(question):
            st.write(answer)
