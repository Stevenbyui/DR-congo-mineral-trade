import streamlit as st


def render_routes() -> None:
    st.caption("TRADE IS A JOURNEY, NOT A SINGLE LINE ON A MAP")
    st.title("Follow the route—and spot the missing information")
    st.write(
        "A mineral may pass through several steps between a mine and a finished product. "
        "The route can differ by mineral, company, and year."
    )

    st.header("Two mining regions, two different stories")
    region = st.selectbox(
        "Choose a region to explore",
        ["Eastern DRC", "Southern DRC"],
        key="trade_route_region",
    )
    region_details = {
        "Eastern DRC": (
            "Artisanal and small-scale mining is an important part of the story in "
            "eastern DRC. IPIS maps sites and examines how minerals move to local "
            "trading points and onward. This describes a regional pattern; it does "
            "not mean every mine or mineral in the east is artisanal or linked to conflict.",
            "Commonly discussed minerals include gold and the 3T minerals: tin, "
            "tantalum (often from coltan ore), and tungsten.",
        ),
        "Southern DRC": (
            "The south, especially Lualaba and Haut-Katanga, is known for large-scale "
            "copper and cobalt mining. Industrial mines, processing plants, and "
            "cross-border trade are important parts of this regional picture.",
            "This is a broad pattern, not a description of every mine or community "
            "in southern DRC.",
        ),
    }
    regional_summary, regional_note = region_details[region]
    with st.container(border=True):
        st.subheader(region)
        st.write(regional_summary)
        st.caption(regional_note)
    st.caption(
        "These are different regional patterns, not two rules that describe every mine. "
        "A mine's location, mineral, scale, and trading path all matter."
    )
    st.markdown(
        "Sources: [IPIS map of artisanal mining in eastern DRC]"
        "(https://ipisresearch.be/home/maps-data/maps-of-drc/interactive-map-of-artisanal-and-small-scale-mining-exploitation-in-eastern-drc/) · "
        "[USGS DRC mineral summary]"
        "(https://www.usgs.gov/centers/national-minerals-information-center/congo-kinshasa)"
    )

    journey = {
        "At the mine": (
            "Rock is extracted and sorted. A production record can tell us what was "
            "produced in a country or region, depending on the source."
        ),
        "At a processor": (
            "Ore may be crushed, concentrated, or chemically processed. The product "
            "can change form before it is sold."
        ),
        "At the border": (
            "A customs record may identify a product category, year, trade partner, "
            "and value. It may not identify every processor or the final user."
        ),
        "At a factory": (
            "A manufacturer may turn refined materials into wires, battery materials, "
            "capacitors, or other components."
        ),
        "In a product": (
            "A component can be assembled into a phone, vehicle, building system, or "
            "another product. A single product can contain materials from many places."
        ),
    }

    step = st.selectbox("Choose a point in the journey", list(journey))
    with st.container(border=True):
        st.subheader(step)
        st.write(journey[step])

    st.subheader("What can a trade record tell you?")
    answer = st.radio(
        "Choose the strongest answer",
        [
            "It always traces a mineral from one mine to one finished product.",
            "It can report a product category and trade details, but may not show the whole journey.",
        ],
        index=None,
    )
    if answer:
        if answer.startswith("It can report"):
            st.success(
                "Right. A trade record is useful evidence, but it is only one part of the story."
            )
        else:
            st.info(
                "Not quite. A customs record can show reported trade details, but it usually "
                "does not trace every step from a mine to a finished product."
            )

    with st.container(border=True):
        st.markdown("### What our current data can show")
        st.write(
            "The Trade & exports page shows reported partner totals and the overall export "
            "product mix for 2023, plus selected mineral-product export values by year. "
            "Those sources do not connect each product to a specific destination or give "
            "mine, processor, or shipment-route details. This page therefore explains the "
            "journey without drawing a route map or inventing a product-to-country link."
        )

    with st.expander("Why do product definitions matter?"):
        st.write(
            "Copper ore is not the same product as refined copper. Cobalt ore is not the "
            "same as every cobalt chemical or metal product. Coltan is an ore category "
            "associated with tantalum and niobium. To compare trade fairly, record the "
            "product definition and HS code alongside the value."
        )
        st.markdown(
            "Sources: [UN Comtrade](https://comtradeplus.un.org/) · "
            "[USGS DRC mineral summary]"
            "(https://www.usgs.gov/centers/national-minerals-information-center/congo-kinshasa)"
        )
