"""
Houseparty Discovery - Streamlit App
Eine Plattform zum Finden und Hosten von lokalen Parties
"""

import streamlit as st
import streamlit.components.v1 as components
from datetime import datetime, timedelta
import json

# ==================== SEITENKONFIGURATION ====================
st.set_page_config(
    page_title="Houseparty Discovery",
    page_icon="🎉",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ==================== CUSTOM CSS ====================
st.markdown("""
<style>
    .stApp {
        max-width: 100%;
    }
    .party-card {
        background: white;
        padding: 1.5rem;
        border-radius: 0.5rem;
        border: 1px solid #e5e7eb;
        margin-bottom: 1rem;
        transition: all 0.2s;
    }
    .party-card:hover {
        border-color: #3b82f6;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
    }
    .party-title {
        font-size: 1.25rem;
        font-weight: 600;
        color: #111827;
        margin-bottom: 0.5rem;
    }
    .party-info {
        color: #6b7280;
        font-size: 0.875rem;
        margin-bottom: 0.25rem;
    }
    .badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 9999px;
        font-size: 0.75rem;
        font-weight: 500;
        margin-right: 0.5rem;
    }
    .badge-blue {
        background-color: #dbeafe;
        color: #1e40af;
    }
    .badge-green {
        background-color: #d1fae5;
        color: #065f46;
    }
    .badge-yellow {
        background-color: #fef3c7;
        color: #92400e;
    }
    div[data-testid="stExpander"] {
        border: 2px solid #3b82f6;
        border-radius: 0.5rem;
    }
</style>
""", unsafe_allow_html=True)

# ==================== SESSION STATE INITIALISIERUNG ====================
if 'parties' not in st.session_state:
    st.session_state.parties = [
        {
            "id": 1,
            "title": "Rooftop Summer Vibes",
            "date": "2026-02-07",
            "time": "20:00",
            "attendees": 12,
            "capacity": 25,
            "distance": "0.8 km",
            "hostName": "Sarah M.",
            "description": "Chill rooftop session with drinks & good music",
            "lat": 48.8,
            "lng": 11.1,
            "tags": ["Musik", "Drinks", "Rooftop"]
        },
        {
            "id": 2,
            "title": "90s Throwback Night",
            "date": "2026-02-08",
            "time": "21:30",
            "attendees": 18,
            "capacity": 30,
            "distance": "1.2 km",
            "hostName": "Alex K.",
            "description": "Nostalgic vibes, retro playlist, BYOB",
            "lat": 48.81,
            "lng": 11.09,
            "tags": ["90s", "Musik", "BYOB"]
        },
        {
            "id": 3,
            "title": "Game Night & Pizza",
            "date": "2026-02-09",
            "time": "19:00",
            "attendees": 8,
            "capacity": 15,
            "distance": "2.1 km",
            "hostName": "Mike T.",
            "description": "Board games, video games, pizza provided",
            "lat": 48.79,
            "lng": 11.12,
            "tags": ["Games", "Pizza", "Chill"]
        }
    ]

if 'show_host_form' not in st.session_state:
    st.session_state.show_host_form = False

if 'saved_parties' not in st.session_state:
    st.session_state.saved_parties = set()

# ==================== HEADER ====================
col1, col2 = st.columns([3, 1])
with col1:
    st.title("🎉 Houseparty Discovery")
    st.caption("Finde lokale Parties in deiner Nähe oder hoste deine eigene!")
with col2:
    if st.button("➕ Host a Party", use_container_width=True, type="primary"):
        st.session_state.show_host_form = not st.session_state.show_host_form

# ==================== HOST PARTY FORM ====================
if st.session_state.show_host_form:
    with st.expander("🎈 Erstelle deine Party", expanded=True):
        with st.form("host_party_form", clear_on_submit=True):
            st.subheader("Party Details")
            
            party_title = st.text_input(
                "Party Titel *", 
                placeholder="z.B. Summer Rooftop Vibes",
                help="Ein catchy Titel für deine Party"
            )
            
            party_description = st.text_area(
                "Beschreibung *", 
                placeholder="Erzähl den Leuten, was sie erwartet...",
                help="Was macht deine Party besonders?"
            )
            
            col1, col2 = st.columns(2)
            with col1:
                party_date = st.date_input(
                    "Datum *", 
                    min_value=datetime.today(),
                    value=datetime.today() + timedelta(days=7)
                )
            with col2:
                party_time = st.time_input(
                    "Uhrzeit *",
                    value=datetime.strptime("20:00", "%H:%M").time()
                )
            
            party_capacity = st.number_input(
                "Maximale Kapazität *", 
                min_value=5, 
                max_value=100, 
                value=20,
                help="Wie viele Gäste können maximal kommen?"
            )
            
            party_address = st.text_input(
                "Adresse *", 
                placeholder="Wird nur zugelassenen Gästen angezeigt",
                help="Die genaue Adresse wird erst nach Genehmigung geteilt"
            )
            
            party_tags = st.multiselect(
                "Tags (optional)",
                options=["Musik", "Drinks", "Games", "Rooftop", "BYOB", "Pizza", "Chill", "Dance", "BBQ"],
                help="Wähle passende Tags für deine Party"
            )
            
            st.info("📋 **Host Guidelines:** Du überprüfst und genehmigst alle Beitrittsanfragen. Die genaue Adresse wird erst nach Genehmigung geteilt.")
            
            col1, col2 = st.columns(2)
            with col1:
                cancel_btn = st.form_submit_button(
                    "Abbrechen", 
                    use_container_width=True
                )
                if cancel_btn:
                    st.session_state.show_host_form = False
                    st.rerun()
                    
            with col2:
                submit_btn = st.form_submit_button(
                    "Party erstellen", 
                    type="primary", 
                    use_container_width=True
                )
                if submit_btn:
                    if party_title and party_description and party_address:
                        new_party = {
                            "id": len(st.session_state.parties) + 1,
                            "title": party_title,
                            "date": party_date.strftime("%Y-%m-%d"),
                            "time": party_time.strftime("%H:%M"),
                            "attendees": 0,
                            "capacity": party_capacity,
                            "distance": "0.0 km",
                            "hostName": "Du",
                            "description": party_description,
                            "lat": 48.8,
                            "lng": 11.1,
                            "tags": party_tags
                        }
                        st.session_state.parties.insert(0, new_party)
                        st.session_state.show_host_form = False
                        st.success("🎉 Party erfolgreich erstellt!")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("❌ Bitte fülle alle Pflichtfelder (*) aus!")

st.divider()

# ==================== VIEW TOGGLE ====================
view_mode = st.radio(
    "Ansicht wählen",
    ["🗺️ Kartenansicht", "📋 Listenansicht"],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()

# ==================== MAP VIEW ====================
if view_mode == "🗺️ Kartenansicht":
    st.subheader(f"🗺️ {len(st.session_state.parties)} Parties in deiner Nähe")
    
    # Interaktive Karte
    map_html = f"""
    <div style="width: 100%; height: 600px; background: linear-gradient(135deg, #f3f4f6 0%, #e5e7eb 100%); border-radius: 0.5rem; position: relative; overflow: hidden; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1);">
        <!-- Search Bar -->
        <div style="position: absolute; top: 1rem; left: 1rem; right: 1rem; background: white; border-radius: 0.5rem; padding: 0.75rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); z-index: 10;">
            <input type="text" placeholder="🔍 Suche Standort..." style="width: 100%; border: none; outline: none; font-size: 0.875rem;">
        </div>
        
        <!-- Grid Background -->
        <div style="position: absolute; inset: 0; opacity: 0.1; background-image: repeating-linear-gradient(0deg, #000 0px, #000 1px, transparent 1px, transparent 40px), repeating-linear-gradient(90deg, #000 0px, #000 1px, transparent 1px, transparent 40px);"></div>
        
        <!-- Map Markers -->
        {''.join([f'''
        <div style="position: absolute; left: {30 + idx * 15}%; top: {35 + idx * 12}%; width: 50px; height: 50px; background: #3b82f6; border: 4px solid white; border-radius: 50%; display: flex; align-items: center; justify-content: center; color: white; font-weight: bold; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.2); cursor: pointer; transition: all 0.2s; font-size: 0.875rem;" 
            onmouseover="this.style.transform='scale(1.2)'; this.style.background='#2563eb';" 
            onmouseout="this.style.transform='scale(1)'; this.style.background='#3b82f6';"
            title="{party['title']}">
            {party['attendees']}
        </div>
        ''' for idx, party in enumerate(st.session_state.parties)])}
        
        <!-- Legend -->
        <div style="position: absolute; top: 1rem; right: 1rem; background: white; border-radius: 0.5rem; padding: 0.75rem; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); z-index: 10;">
            <div style="font-weight: 600; font-size: 0.75rem; margin-bottom: 0.5rem;">Legende</div>
            <div style="font-size: 0.75rem; color: #6b7280;">
                🔵 = Anzahl Teilnehmer<br>
                📍 = Hover für Details
            </div>
        </div>
        
        <!-- Bottom Sheet -->
        <div style="position: absolute; bottom: 0; left: 0; right: 0; background: white; border-radius: 1rem 1rem 0 0; padding: 1.5rem; max-height: 280px; overflow-y: auto; box-shadow: 0 -4px 6px -1px rgba(0,0,0,0.1);">
            <div style="width: 48px; height: 4px; background: #d1d5db; border-radius: 9999px; margin: 0 auto 1rem;"></div>
            <h3 style="font-weight: 600; margin-bottom: 1rem; color: #111827;">Parties in der Nähe</h3>
            {''.join([f'''
            <div style="background: #f9fafb; border: 1px solid #e5e7eb; border-radius: 0.5rem; padding: 1rem; margin-bottom: 0.75rem; transition: all 0.2s; cursor: pointer;" 
                onmouseover="this.style.borderColor='#3b82f6'; this.style.background='white';" 
                onmouseout="this.style.borderColor='#e5e7eb'; this.style.background='#f9fafb';">
                <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem; align-items: center;">
                    <strong style="color: #111827;">{party['title']}</strong>
                    <span style="background: #dbeafe; color: #1e40af; padding: 0.125rem 0.5rem; border-radius: 9999px; font-size: 0.75rem; font-weight: 500;">{party['distance']}</span>
                </div>
                <div style="color: #6b7280; font-size: 0.875rem; line-height: 1.5;">
                    📅 {party['date']} • {party['time']}<br>
                    👥 {party['attendees']}/{party['capacity']} going<br>
                    👤 Hosted by {party['hostName']}
                </div>
            </div>
            ''' for party in st.session_state.parties])}
        </div>
    </div>
    """
    components.html(map_html, height=600)

# ==================== LIST VIEW ====================
else:
    col1, col2 = st.columns([3, 1])
    with col1:
        st.subheader(f"📋 Alle Parties ({len(st.session_state.parties)})")
    with col2:
        sort_by = st.selectbox(
            "Sortieren",
            ["Datum", "Entfernung", "Beliebtheit"],
            label_visibility="collapsed"
        )
    
    search = st.text_input(
        "🔍 Parties durchsuchen...", 
        placeholder="Suche nach Titel, Beschreibung oder Tags"
    )
    
    # Filter parties
    filtered_parties = st.session_state.parties
    if search:
        search_lower = search.lower()
        filtered_parties = [
            p for p in st.session_state.parties 
            if search_lower in p['title'].lower() 
            or search_lower in p['description'].lower()
            or any(search_lower in tag.lower() for tag in p.get('tags', []))
        ]
    
    # Sort parties
    if sort_by == "Entfernung":
        filtered_parties = sorted(filtered_parties, key=lambda x: float(x['distance'].split()[0]))
    elif sort_by == "Beliebtheit":
        filtered_parties = sorted(filtered_parties, key=lambda x: x['attendees'], reverse=True)
    
    if not filtered_parties:
        st.info("🔍 Keine Parties gefunden. Versuche eine andere Suche oder erstelle deine eigene Party!")
    
    # Display parties
    for party in filtered_parties:
        with st.container():
            st.markdown(f"""
            <div class="party-card">
                <div style="display: flex; justify-content: space-between; align-items: start;">
                    <div class="party-title">{party['title']}</div>
                    <span style="color: #6b7280; font-size: 0.875rem; font-weight: 500;">📍 {party['distance']}</span>
                </div>
                <div class="party-info">📅 {party['date']} • ⏰ {party['time']}</div>
                <div class="party-info">👥 {party['attendees']}/{party['capacity']} Teilnehmer</div>
                <div class="party-info">📌 Standort wird nach Genehmigung angezeigt</div>
                <div style="margin-top: 0.75rem; margin-bottom: 0.75rem;">
                    <span class="badge badge-blue">👤 {party['hostName']}</span>
                    {''.join([f'<span class="badge badge-yellow">{tag}</span>' for tag in party.get('tags', [])])}
                </div>
                <p style="color: #4b5563; font-size: 0.875rem; line-height: 1.6;">{party['description']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                if st.button(f"👁️ Details anzeigen", key=f"view_{party['id']}", use_container_width=True):
                    with st.expander(f"🎉 {party['title']}", expanded=True):
                        st.markdown(f"**Gastgeber:** {party['hostName']}")
                        st.markdown(f"**Datum & Zeit:** {party['date']} um {party['time']}")
                        st.markdown(f"**Kapazität:** {party['attendees']}/{party['capacity']} Teilnehmer")
                        st.markdown(f"**Beschreibung:** {party['description']}")
                        
                        if party.get('tags'):
                            st.markdown(f"**Tags:** {', '.join(party['tags'])}")
                        
                        st.warning("⚠️ **Altersverifikation erforderlich** - Du musst bestätigen, dass du 18+ bist, bevor du beitreten kannst.")
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            if st.button("✅ Beitrittsanfrage senden", key=f"join_{party['id']}", type="primary", use_container_width=True):
                                st.success(f"✅ Anfrage gesendet! {party['hostName']} wird deine Anfrage prüfen.")
                        with col_b:
                            if st.button("🔗 Teilen", key=f"share_detail_{party['id']}", use_container_width=True):
                                st.info("🔗 Share-Link in die Zwischenablage kopiert!")
                                
            with col2:
                is_saved = party['id'] in st.session_state.saved_parties
                if st.button(
                    f"{'⭐' if is_saved else '☆'} {'Gespeichert' if is_saved else 'Speichern'}", 
                    key=f"save_{party['id']}", 
                    use_container_width=True
                ):
                    if is_saved:
                        st.session_state.saved_parties.remove(party['id'])
                        st.info("Party entfernt")
                    else:
                        st.session_state.saved_parties.add(party['id'])
                        st.success("Party gespeichert!")
                    st.rerun()
                    
            with col3:
                if st.button(f"🔗 Teilen", key=f"share_quick_{party['id']}", use_container_width=True):
                    st.toast("🔗 Link kopiert!", icon="✅")
            
            st.divider()

# ==================== FOOTER ====================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #6b7280; font-size: 0.875rem; padding: 2rem 0 1rem 0;">
    <p style="font-size: 1rem; font-weight: 600; color: #111827; margin-bottom: 0.5rem;">🎉 Houseparty Discovery</p>
    <p>Finde und hoste lokale Parties sicher und einfach</p>
    <p style="font-size: 0.75rem; margin-top: 1rem; color: #9ca3af;">Demo Version • Alle Daten sind simuliert • Made with ❤️ using Streamlit</p>
</div>
""", unsafe_allow_html=True)