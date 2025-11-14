import streamlit as st
import pandas as pd
import numpy as np

# Set page config
st.set_page_config(
    page_title="MTB Trails Germany",
    page_icon="🚵",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .trail-card {
        background-color: #f0f2f6;
        padding: 15px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .difficulty-easy { color: #2ecc71; font-weight: bold; }
    .difficulty-intermediate { color: #f39c12; font-weight: bold; }
    .difficulty-hard { color: #e74c3c; font-weight: bold; }
    .difficulty-expert { color: #8b0000; font-weight: bold; }
    </style>
""", unsafe_allow_html=True)

# Title and description
st.title("🚵 MTB Trails Germany Guide")
st.markdown("Explore the best mountain bike trails across Germany")

# Sidebar navigation
with st.sidebar:
    st.header("📍 Navigation")
    page = st.radio("Choose a section:", [
        "🏠 Home",
        "🗺️ Trail Explorer",
        "📊 Statistics",
        "🔗 Resources",
        "💬 Community"
    ])

# Sample data for MTB trails
trails_data = {
    "Trail Name": [
        "Wildbad DH Track",
        "Chiemsee Round",
        "Schulerloch Trail",
        "Spitzingsee Loop",
        "Geierlay Trail",
        "Großglockner Route",
        "Schwarzwald Classic",
        "Harz Bike Park"
    ],
    "Region": [
        "Black Forest",
        "Bavaria",
        "Eifel",
        "Bavaria",
        "Eifel",
        "Bavarian Alps",
        "Black Forest",
        "Harz"
    ],
    "Difficulty": [
        "Black",
        "Blue",
        "Red",
        "Blue",
        "Red",
        "Black",
        "Red",
        "Red"
    ],
    "Length (km)": [8, 42, 15, 28, 12, 35, 22, 18],
    "Elevation Gain (m)": [520, 850, 480, 620, 350, 1200, 750, 590],
    "Type": ["Downhill", "XC", "Trail", "XC", "Trail", "Alpine", "XC", "Enduro"],
    "Website": [
        "https://www.wildbad.de",
        "https://www.trailforks.com",
        "https://www.komoot.com",
        "https://www.spitzingsee.de",
        "https://www.trailforks.com",
        "https://www.komoot.com",
        "https://www.schwarzwald.de",
        "https://www.trailforks.com"
    ]
}

df_trails = pd.DataFrame(trails_data)

# Page content
if page == "🏠 Home":
    st.header("Welcome to MTB Trails Germany!")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Trails", len(df_trails), "in database")
    with col2:
        st.metric("Regions Covered", df_trails["Region"].nunique(), "active regions")
    with col3:
        avg_length = df_trails["Length (km)"].mean()
        st.metric("Avg Trail Length", f"{avg_length:.1f} km", "across Germany")
    
    st.markdown("---")
    
    st.subheader("🌟 Top Regions for MTB")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("""
        ### Black Forest (Schwarzwald)
        - 1000+ km of interconnected trails
        - Perfect for XC and enduro
        - Scenic forest landscapes
        - **Best Season:** April-October
        """)
    
    with col2:
        st.write("""
        ### Bavarian Alps
        - Alpine terrain and challenging descents
        - Stunning mountain views
        - DH parks and trail centers
        - **Best Season:** June-September
        """)
    
    st.markdown("---")
    
    st.subheader("📚 Quick Links")
    links = {
        "🌍 Trailforks": "https://www.trailforks.com",
        "🗺️ Komoot": "https://www.komoot.com",
        "📱 Bikemap": "https://www.bikemap.de",
        "🏢 Mountainbike-Club Deutschland": "https://www.mountainbike.de"
    }
    
    col1, col2 = st.columns(2)
    for idx, (name, url) in enumerate(links.items()):
        if idx % 2 == 0:
            col1.markdown(f"[{name}]({url})")
        else:
            col2.markdown(f"[{name}]({url})")

elif page == "🗺️ Trail Explorer":
    st.header("Trail Explorer")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        selected_region = st.multiselect(
            "🗺️ Select Region(s):",
            df_trails["Region"].unique(),
            default=df_trails["Region"].unique()
        )
    
    with col2:
        selected_difficulty = st.multiselect(
            "📊 Difficulty Level:",
            ["Green", "Blue", "Red", "Black"],
            default=["Green", "Blue", "Red", "Black"]
        )
    
    with col3:
        selected_type = st.multiselect(
            "🚴 Trail Type:",
            df_trails["Type"].unique(),
            default=df_trails["Type"].unique()
        )
    
    # Filter data
    filtered_df = df_trails[
        (df_trails["Region"].isin(selected_region)) &
        (df_trails["Difficulty"].isin(selected_difficulty)) &
        (df_trails["Type"].isin(selected_type))
    ]
    
    st.markdown("---")
    
    if len(filtered_df) > 0:
        st.subheader(f"Found {len(filtered_df)} trails")
        
        for idx, trail in filtered_df.iterrows():
            difficulty_class = f"difficulty-{trail['Difficulty'].lower()}"
            st.markdown(f"""
            <div class="trail-card">
                <h4>{trail['Trail Name']}</h4>
                <p><strong>Region:</strong> {trail['Region']} | 
                   <strong>Type:</strong> {trail['Type']} |
                   <strong>Difficulty:</strong> <span class="{difficulty_class}">{trail['Difficulty']}</span></p>
                <p><strong>Length:</strong> {trail['Length (km)']} km | 
                   <strong>Elevation:</strong> {trail['Elevation Gain (m)']} m gain</p>
                <p><a href="{trail['Website']}" target="_blank">🔗 View on Trailforks</a></p>
            </div>
            """, unsafe_allow_html=True)
    else:
        st.warning("No trails match your selection. Try adjusting filters!")
    
    # Download data
    csv = filtered_df.to_csv(index=False)
    st.download_button(
        label="📥 Download filtered trails as CSV",
        data=csv,
        file_name="mtb_trails.csv",
        mime="text/csv"
    )

elif page == "📊 Statistics":
    st.header("MTB Trails Statistics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Trails by Region")
        region_counts = df_trails["Region"].value_counts()
        st.bar_chart(region_counts)
    
    with col2:
        st.subheader("Trails by Difficulty")
        difficulty_counts = df_trails["Difficulty"].value_counts()
        st.bar_chart(difficulty_counts)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Trail Length Distribution")
        st.area_chart(df_trails["Length (km)"].sort_values())
    
    with col2:
        st.subheader("Average Elevation by Region")
        avg_elevation = df_trails.groupby("Region")["Elevation Gain (m)"].mean()
        st.bar_chart(avg_elevation)

elif page == "🔗 Resources":
    st.header("📚 MTB Resources & Websites")
    
    resources = {
        "🌍 International Trail Databases": [
            ("Trailforks", "https://www.trailforks.com", "Largest trail database worldwide"),
            ("Singletracks", "https://www.singletracks.com", "Trail reviews and guides"),
            ("MTBProject", "https://www.mtbproject.com", "Comprehensive trail tracking"),
        ],
        "🇩🇪 German MTB Sites": [
            ("Mountainbike-Club Deutschland", "https://www.mountainbike.de", "German MTB federation"),
            ("MTB-Magazin", "https://www.mtb-magazin.de", "German MTB magazine"),
            ("Freeride.de", "https://www.freeride.de", "Freeride and DH trails"),
            ("Bikemap", "https://www.bikemap.de", "German bike trail community"),
        ],
        "🗺️ Route Planning": [
            ("Komoot", "https://www.komoot.com", "Route planning with MTB trails"),
            ("AllTrails", "https://www.alltrails.com", "Trail recommendations"),
        ],
        "🏢 Regional Sites": [
            ("Schwarzwald Tourism", "https://www.schwarzwald.de", "Black Forest info"),
            ("Spitzingsee", "https://www.spitzingsee.de", "Bavaria trail info"),
        ]
    }
    
    for category, links in resources.items():
        st.subheader(category)
        for name, url, description in links:
            st.markdown(f"🔗 **[{name}]({url})**\n{description}")
        st.markdown("---")

elif page == "💬 Community":
    st.header("MTB Community")
    
    st.markdown("""
    ### Connect with German MTB Community
    
    **Popular Forums & Communities:**
    - [MTB-News Forum](https://www.mtb-news.de) - Germany's largest MTB forum
    - [Reddit r/MTB](https://www.reddit.com/r/MTB) - Global MTB community
    - [Pinkbike](https://www.pinkbike.com) - International MTB community
    
    **Social Media:**
    - Follow #MTBGermany on Instagram
    - Join local MTB clubs on Facebook
    - Connect with riders on Strava
    
    **Events:**
    - German MTB championships
    - Local trail building events
    - Group rides and club events
    """)
    
    st.markdown("---")
    
    st.subheader("Share Your Favorite Trail")
    trail_name = st.text_input("Trail Name:")
    trail_region = st.selectbox("Region:", df_trails["Region"].unique())
    trail_review = st.text_area("Your Review:")
    
    if st.button("Submit Review"):
        if trail_name and trail_review:
            st.success("✅ Thanks for sharing! Your review has been noted.")
        else:
            st.warning("Please fill in all fields.")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #888; font-size: 12px;">
    <p>🚵 MTB Trails Germany Guide | Made with Streamlit</p>
    <p>Always wear protective gear and follow local trail rules</p>
</div>
""", unsafe_allow_html=True)
