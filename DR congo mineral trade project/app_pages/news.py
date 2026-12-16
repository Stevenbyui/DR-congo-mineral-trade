import streamlit as st


NEWS_AND_REPORTS = [
    {
        "kind": "News reporting",
        "date": "March 5, 2026",
        "title": "Miners digging for world tech material are dying in Congo. Here's why",
        "publisher": "Associated Press",
        "summary": (
            "On-the-ground reporting about deaths and safety risks at the Rubaya coltan mine "
            "in eastern DRC, and the limits of tracking fatalities in an insecure artisanal-mining area."
        ),
        "url": "https://apnews.com/article/e32aaa904c1e6e1185b4f1d62195d857",
    },
    {
        "kind": "News investigation",
        "date": "August 13, 2025",
        "title": "Inside the mine that feeds the tech world — and funds Congo's rebels",
        "publisher": "Reuters (republished by Mining Weekly)",
        "summary": (
            "A Reuters field report from Rubaya on coltan mining, reported child labour, "
            "mineral trading, and taxation under armed-group control."
        ),
        "url": "https://www.miningweekly.com/article/inside-the-mine-that-feeds-the-tech-world---and-funds-congos-rebels-2025-08-13",
    },
    {
        "kind": "Workers' rights investigation",
        "date": "June 2025",
        "title": "No excuse for poverty pay: mine workers' rights in Kolwezi and Fungurume",
        "publisher": "RAID and CAJJ",
        "summary": (
            "Follow-up field research at six large industrial copper and cobalt mine sites. "
            "The organizations report concerns involving subcontracting, pay, safety, healthcare, "
            "working hours, and workers' ability to organize."
        ),
        "url": "https://raid-uk.org/drc-kolwezi-living-wage-mine-workers-rights-2025/",
    },
    {
        "kind": "Human rights investigation",
        "date": "September 2026",
        "title": "M23 fighters abused miners and trafficked gold and coltan to Rwanda",
        "publisher": "Amnesty International",
        "summary": (
            "An investigation focused on alleged abuses against artisanal miners at sites in "
            "North and South Kivu and cross-border gold and coltan trafficking."
        ),
        "url": "https://www.amnesty.org/en/latest/news/2026/09/drc-m23-fighters-abused-miners-and-trafficked-gold-and-coltan-to-rwanda/",
    },
    {
        "kind": "Child-labour program",
        "date": "November 20, 2024",
        "title": "ILO launches project to address child labour in artisanal cobalt mining",
        "publisher": "International Labour Organization",
        "summary": (
            "An overview of an ILO and U.S. Department of Labor project focused on child labour "
            "in the DRC's artisanal cobalt-mining sector."
        ),
        "url": "https://www.ilo.org/resource/news/ilo-launches-galab-project-democratic-republic-congo-address-child-labour",
    },
    {
        "kind": "Research and mine-site mapping",
        "date": "Ongoing resource",
        "title": "Interactive map of artisanal and small-scale mining in eastern DRC",
        "publisher": "IPIS (International Peace Information Service)",
        "summary": (
            "Research maps mine sites and local context in eastern DRC. Use it to explore locations; "
            "a mapped site does not by itself establish current conditions or responsibility for abuses."
        ),
        "url": "https://ipisresearch.be/home/maps-data/maps-of-drc/interactive-map-of-artisanal-and-small-scale-mining-exploitation-in-eastern-drc/",
    },
]


def render_mineral_news() -> None:
    st.caption("MINING · WORKERS · COMMUNITIES")
    st.title("Mineral news from the DRC")
    st.write(
        "Read recent reporting and research about mine sites, mining communities, and the people who work there. "
        "The links open at their publishers, where you can check the full story, evidence, and updates."
    )
    st.info(
        "This is a curated reading page, not a live news feed. Dates refer to the linked story or report; "
        "conditions can change, so check the publisher for newer coverage."
    )

    for start in range(0, len(NEWS_AND_REPORTS), 2):
        columns = st.columns(2, gap="medium")
        for column, item in zip(columns, NEWS_AND_REPORTS[start : start + 2]):
            with column:
                with st.container(border=True):
                    st.badge(item["kind"], color="orange")
                    st.subheader(item["title"])
                    st.caption(f"{item['publisher']} · {item['date']}")
                    st.write(item["summary"])
                    st.link_button("Read at the source", item["url"], width="stretch")

    st.divider()
    st.header("Read critically")
    st.write(
        "Artisanal and industrial mines are different settings, and conditions vary by site, "
        "worker, and time. News reports, NGO investigations, and official programs use different "
        "methods. Check who gathered the evidence, when it was gathered, which mine or workers "
        "it covers, and whether the report includes responses from the companies or authorities named."
    )
