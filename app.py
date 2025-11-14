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

# Comprehensive sample data for 40+ MTB trails in Germany
trails_data = {
    "Trail Name": [
        # Black Forest
        "Wildbad DH Track",
        "Schwarzwald Classic",
        "Forbach Trail",
        "Triberg Waterfall Loop",
        "Schonachbach Trail",
        "Hornisgrinde Loop",
        "Todtnau Downhill",
        "Feldberg Alpine Circuit",
        # Bavaria
        "Spitzingsee Loop",
        "Chiemsee Round",
        "Großglockner Route",
        "Tegernsee Trail",
        "Berchtesgaden XC",
        "Brauneck Downhill",
        "Lenggries Classic",
        "Mittenwald Border Trail",
        # Harz Mountains
        "Harz Bike Park",
        "Wernigerode DH",
        "Goslar Ring Trail",
        "Torfhaus XC Loop",
        "Oderbrück Classic",
        "Clausthal-Zellerfeld Trail",
        # Eifel Region
        "Geierlay Trail",
        "Adenauer Forst Loop",
        "Nürburg Ring Trail",
        "Daun Crater Loop",
        "Manderscheid Twin Castle Trail",
        "Prüm Valley Trail",
        # Sauerland
        "Winterberg Bike Park",
        "Wilnsdorf Trail Center",
        "Lennestein Loop",
        "Siegerland Classic",
        "Haigerseelbach Trail",
        # Pfälzerwald
        "Pfälzer Waldpfad",
        "Kaiserslautern Ring",
        "Glan Valley Trail",
        "Mosel Valley Scenic",
        "Bad Dürkheim Loop",
        # Other Regions
        "Saxon Switzerland Trail",
        "Hainich Forest Loop",
        "Odenwald Traverse",
        "Taunus Ridge Trail",
        "Schwäbische Alb Classic"
    ],
    "Region": [
        # Black Forest (8 trails)
        "Black Forest", "Black Forest", "Black Forest", "Black Forest",
        "Black Forest", "Black Forest", "Black Forest", "Black Forest",
        # Bavaria (8 trails)
        "Bavaria", "Bavaria", "Bavaria", "Bavaria",
        "Bavaria", "Bavaria", "Bavaria", "Bavaria",
        # Harz (6 trails)
        "Harz", "Harz", "Harz", "Harz", "Harz", "Harz",
        # Eifel (6 trails)
        "Eifel", "Eifel", "Eifel", "Eifel", "Eifel", "Eifel",
        # Sauerland (5 trails)
        "Sauerland", "Sauerland", "Sauerland", "Sauerland", "Sauerland",
        # Pfälzerwald (5 trails)
        "Pfälzerwald", "Pfälzerwald", "Pfälzerwald", "Pfälzerwald", "Pfälzerwald",
        # Other (7 trails)
        "Saxon Switzerland", "Hainich", "Odenwald", "Taunus", "Swabian Alb"
    ],
    "Difficulty": [
        "Black", "Red", "Blue", "Blue", "Red", "Red", "Black", "Red",
        "Blue", "Blue", "Black", "Red", "Red", "Black", "Blue", "Red",
        "Red", "Black", "Blue", "Blue", "Red", "Blue",
        "Red", "Red", "Red", "Blue", "Red", "Blue",
        "Red", "Red", "Blue", "Red", "Blue",
        "Red", "Red", "Blue", "Red", "Blue",
        "Red", "Blue", "Blue", "Red", "Red"
    ],
    "Length (km)": [
        8, 22, 18, 14, 16, 24, 12, 28,
        28, 42, 35, 32, 26, 15, 34, 22,
        18, 10, 25, 20, 16, 19,
        12, 20, 18, 22, 15, 17,
        16, 21, 19, 23, 14,
        24, 28, 16, 20, 18,
        21, 19, 25, 23, 27
    ],
    "Elevation Gain (m)": [
        520, 750, 480, 320, 590, 680, 450, 720,
        620, 850, 1200, 780, 920, 650, 890, 560,
        590, 420, 680, 550, 480, 520,
        350, 640, 480, 590, 420, 510,
        580, 720, 650, 850, 480,
        880, 920, 580, 720, 650,
        750, 620, 1000, 850, 920
    ],
    "Type": [
        "Downhill", "XC", "Trail", "XC", "Trail", "XC", "Downhill", "Enduro",
        "XC", "XC", "Alpine", "Trail", "Enduro", "Downhill", "XC", "Trail",
        "Enduro", "Downhill", "XC", "XC", "Trail", "Trail",
        "Trail", "Trail", "Trail", "XC", "Trail", "XC",
        "Trail", "Enduro", "XC", "Trail", "XC",
        "Trail", "Enduro", "XC", "Trail", "XC",
        "Trail", "XC", "XC", "Enduro", "Trail"
    ],
    "Website": [
        "https://www.wildbad.de", "https://www.schwarzwald.de", "https://www.komoot.com", "https://www.trailforks.com",
        "https://www.mountainbike.de", "https://www.komoot.com", "https://www.todtnau.de", "https://www.feldberg.de",
        "https://www.spitzingsee.de", "https://www.chiemsee.de", "https://www.komoot.com", "https://www.tegernsee.de",
        "https://www.berchtesgaden.de", "https://www.brauneck.de", "https://www.trailforks.com", "https://www.mittenwald.de",
        "https://www.trailforks.com", "https://www.wernigerode.de", "https://www.goslar.de", "https://www.komoot.com",
        "https://www.mountainbike.de", "https://www.clausthal.de",
        "https://www.eifel.de", "https://www.adenauer.de", "https://www.nuerburgring.de", "https://www.daun.de",
        "https://www.manderscheid.de", "https://www.pruem.de",
        "https://www.winterberg.de", "https://www.wilnsdorf.de", "https://www.lennestein.de", "https://www.siegen.de",
        "https://www.trailforks.com",
        "https://www.pfalz.de", "https://www.kaiserslautern.de", "https://www.trailforks.com", "https://www.mosel.de",
        "https://www.bad-duerkheim.de",
        "https://www.sachsen-schweiz.de", "https://www.hainich.de", "https://www.odenwald.de", "https://www.taunus.de",
        "https://www.schwaebische-alb.de"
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
    
    # Region tabs with images
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🏔️ Black Forest",
        "🗻 Bavaria",
        "⛰️ Harz",
        "🌲 Eifel",
        "🚴 Sauerland"
    ])
    
    with tab1:
        st.write("""
        ### Black Forest (Schwarzwald)
        **The MTB Paradise of Germany**
        
        - 1000+ km of interconnected trails
        - Perfect for XC and enduro riding
        - Scenic forest landscapes with streams
        - Ancient forest ecosystem
        - **Trail Centers:** Wildbad, Triberg, Todtnau
        - **Best Season:** April-October
        - **Difficulty Range:** Green to Black
        - **Highlights:** Waterfall trails, ridge routes, technical descents
        """)
        st.image("https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=500", 
                caption="Black Forest mountain biking terrain", use_container_width=True)
    
    with tab2:
        st.write("""
        ### Bavarian Alps
        **Alpine Terrain & Mountain Views**
        
        - Alpine terrain and challenging descents
        - Stunning Bavarian mountain views
        - Modern DH parks and trail centers
        - International-level facilities
        - **Trail Centers:** Brauneck, Berchtesgaden, Lenggries
        - **Best Season:** June-September
        - **Difficulty Range:** Blue to Black
        - **Highlights:** Alpine descents, valley loops, scenic vistas
        """)
        st.image("https://images.unsplash.com/photo-1516426122078-c23e76319801?w=500", 
                caption="Bavarian Alps mountain biking", use_container_width=True)
    
    with tab3:
        st.write("""
        ### Harz Mountains
        **Legendary Trails & DH Parks**
        
        - Legendary DH and XC trails
        - Historic mining regions with character
        - Modern bike parks (Wernigerode, Goslar)
        - Mixed terrain - forest, meadows, technical
        - **Trail Centers:** Winterberg, Wernigerode, Goslar
        - **Best Season:** May-October
        - **Difficulty Range:** Green to Black
        - **Highlights:** DH lines, XC loops, forest singletracks
        """)
        st.image("https://images.unsplash.com/photo-1571902943202-507ec2618e8f?w=500", 
                caption="Harz mountain biking", use_container_width=True)
    
    with tab4:
        st.write("""
        ### Eifel Region
        **Volcanic Terrain & Trail Centers**
        
        - Volcanic landscape with unique features
        - Crater lakes and scenic valleys
        - Growing modern trail centers
        - Accessible terrain for all levels
        - **Trail Centers:** Geierlay, Nürburg, Daun
        - **Best Season:** April-October
        - **Difficulty Range:** Green to Red
        - **Highlights:** Volcanic trails, lake loops, valley singletracks
        """)
        st.image("https://images.unsplash.com/photo-1519904981063-b0cf448d479e?w=500", 
                caption="Eifel region trails", use_container_width=True)
    
    with tab5:
        st.write("""
        ### Sauerland
        **XC Paradise with Modern Trail Centers**
        
        - Premier XC destination
        - State-of-the-art trail centers
        - Flowing, well-maintained trails
        - Perfect for all skill levels
        - **Trail Centers:** Winterberg, Wilnsdorf, Lennestein
        - **Best Season:** April-October
        - **Difficulty Range:** Green to Red
        - **Highlights:** Flow trails, jump lines, XC loops
        """)
        st.image("https://images.unsplash.com/photo-1489749798305-4fea3ba63d60?w=500", 
                caption="Sauerland XC trails", use_container_width=True)
    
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
        
        # Display as cards with images
        cols_per_row = 2
        for idx, trail in filtered_df.iterrows():
            if idx % cols_per_row == 0:
                cols = st.columns(cols_per_row)
            
            with cols[idx % cols_per_row]:
                difficulty_class = f"difficulty-{trail['Difficulty'].lower()}"
                
                # Trail image based on region and type
                if "Downhill" in trail["Type"] or trail["Difficulty"] == "Black":
                    trail_image = "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400"
                elif trail["Type"] == "XC":
                    trail_image = "https://images.unsplash.com/photo-1516426122078-c23e76319801?w=400"
                elif "Alpine" in trail["Type"]:
                    trail_image = "https://images.unsplash.com/photo-1571902943202-507ec2618e8f?w=400"
                else:
                    trail_image = "https://images.unsplash.com/photo-1519904981063-b0cf448d479e?w=400"
                
                st.image(trail_image, use_container_width=True)
                
                st.markdown(f"""
                <div class="trail-card">
                    <h4>{trail['Trail Name']}</h4>
                    <p><strong>Region:</strong> {trail['Region']}</p>
                    <p><strong>Type:</strong> {trail['Type']}</p>
                    <p><strong>Difficulty:</strong> <span class="{difficulty_class}">{trail['Difficulty']}</span></p>
                    <p>📏 <strong>{trail['Length (km)']} km</strong> | 📈 <strong>{trail['Elevation Gain (m)']} m gain</strong></p>
                    <p><a href="{trail['Website']}" target="_blank">🔗 View Details</a></p>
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
    st.header("📊 MTB Trails Statistics")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Trails", len(df_trails), "in database")
    with col2:
        st.metric("Regions", df_trails["Region"].nunique(), "covered")
    with col3:
        st.metric("Avg Length", f"{df_trails['Length (km)'].mean():.1f} km")
    with col4:
        st.metric("Avg Elevation", f"{df_trails['Elevation Gain (m)'].mean():.0f} m")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🗺️ Trails by Region")
        region_counts = df_trails["Region"].value_counts().sort_values(ascending=False)
        st.bar_chart(region_counts)
    
    with col2:
        st.subheader("📈 Trails by Difficulty")
        difficulty_order = {"Green": 1, "Blue": 2, "Red": 3, "Black": 4}
        difficulty_counts = df_trails["Difficulty"].value_counts()
        difficulty_counts = difficulty_counts.reindex(['Green', 'Blue', 'Red', 'Black'], fill_value=0)
        st.bar_chart(difficulty_counts)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("🚴 Trails by Type")
        type_counts = df_trails["Type"].value_counts()
        st.bar_chart(type_counts)
    
    with col2:
        st.subheader("⛰️ Average Elevation by Region")
        avg_elevation = df_trails.groupby("Region")["Elevation Gain (m)"].mean().sort_values(ascending=False)
        st.bar_chart(avg_elevation)
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📏 Trail Length Distribution")
        st.line_chart(df_trails["Length (km)"].sort_values().reset_index(drop=True))
    
    with col2:
        st.subheader("🏔️ Average Trail Length by Region")
        avg_length = df_trails.groupby("Region")["Length (km)"].mean().sort_values(ascending=False)
        st.bar_chart(avg_length)
    
    st.markdown("---")
    
    st.subheader("📋 Difficulty Distribution by Region")
    pivot_data = pd.crosstab(df_trails["Region"], df_trails["Difficulty"])
    st.bar_chart(pivot_data)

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
