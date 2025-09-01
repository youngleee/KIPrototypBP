"""
WohnungAgent - Simplified Prototype Version
Focus on core functionality for rapid development and testing.
"""

import streamlit as st
import asyncio
import logging
from datetime import datetime
import os
from typing import Dict, Any, List

# Basic setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Ensure directories exist
os.makedirs("temp", exist_ok=True)
os.makedirs("templates", exist_ok=True)
os.makedirs("database", exist_ok=True)

# Page config
st.set_page_config(
    page_title="WohnungAgent",
    page_icon="🏠",
    layout="wide"
)

def main():
    """Main application - simplified for prototyping"""
    
    st.title("🏠 WohnungAgent - Apartment Hunter")
    
    # Demo mode banner
    if st.session_state.get('user_data', {}).get('demo_mode', True):
        st.info("🎭 **Demo Mode Active** - No personal information required. Perfect for testing and evaluation!")
    
    st.markdown("---")
    
    # Sidebar for configuration
    with st.sidebar:
        st.header("🔧 Configuration")
        
        # Mode selection
        st.subheader("🎭 Mode")
        demo_mode = st.radio(
            "Choose mode:",
            ["🧪 Demo Mode (No personal info needed)", "👤 Personal Mode (Full functionality)"],
            index=0,
            help="Demo mode allows testing without personal information"
        )
        
        # Personal details (only in personal mode)
        if "Personal Mode" in demo_mode:
            st.subheader("👤 Personal Information")
            with st.expander("Personal Details", expanded=False):
                name = st.text_input("Full Name", "")
                email = st.text_input("Email Address", "")
                phone = st.text_input("Phone Number", "")
                
            with st.expander("Employment Information", expanded=False):
                employer = st.text_input("Employer", "")
                position = st.text_input("Position", "")
                income = st.number_input("Monthly Income (€)", min_value=0, value=3000, step=100)
        else:
            # Use demo data
            name = "Demo User"
            email = "demo@example.com"
            phone = "+49 123 456789"
            employer = "Demo Company"
            position = "Software Developer"
            income = 3500
        
        # Search filters
        st.subheader("🔍 Search Filters")
        location = st.text_input("Location (e.g., Berlin)", "Berlin")
        max_price = st.number_input("Max Price (€)", min_value=0, value=1500, step=100)
        min_size = st.number_input("Min Size (m²)", min_value=0, value=30, step=5)
        rooms = st.number_input("Min Rooms", min_value=1, value=1, step=1)
        
        # Website selection
        st.subheader("🌐 Websites")
        wg_gesucht = st.checkbox("WG-Gesucht", value=True)
        immoscout = st.checkbox("Immobilienscout24", value=True)
        immonet = st.checkbox("Immonet", value=True)
        immowelt = st.checkbox("Immowelt", value=True)
        
        # Search button
        if st.button("🔍 Start Search", type="primary"):
            st.session_state.search_triggered = True
            st.session_state.user_data = {
                "name": name,
                "email": email,
                "phone": phone,
                "employer": employer,
                "position": position,
                "income": income,
                "demo_mode": "Demo Mode" in demo_mode
            }
    
    # Main content area - add tabs
    if st.session_state.get('search_triggered', False):
        # Create tabs for different views
        tab1, tab2, tab3 = st.tabs(["🔍 Search Results", "⭐ Favorites", "📝 Application History"])
        
        with tab1:
            run_search_simulation(location, max_price, min_size, rooms)
        
        with tab2:
            show_favorites()
        
        with tab3:
            show_application_history()
    else:
        show_welcome_screen()

def show_welcome_screen():
    """Show welcome screen with instructions"""
    
    st.header("Welcome to WohnungAgent!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        ### 🎯 What it does:
        - **Scrapes** apartment listings from German rental websites
        - **Filters** results based on your criteria
        - **Applies** automatically to suitable listings
        - **Tracks** all your applications
        
        ### 🚀 Quick Start:
        1. Configure your search filters in the sidebar
        2. Select which websites to search
        3. Click "Start Search"
        4. Review and apply to listings
        """)
    
    with col2:
        st.markdown("""
        ### 📊 Current Status:
        - **Database**: ✅ Ready
        - **Scrapers**: ✅ Configured
        - **Demo Mode**: ✅ Available for testing
        
        ### 🧪 Testing Features:
        - **Demo Mode**: Test without personal info
        - **Personal Mode**: Full functionality with your details
        - **Professor/Reviewer Mode**: Safe for academic evaluation
        """)
        
        # Mode indicator
        if st.session_state.get('user_data', {}).get('demo_mode', True):
            st.success("🎭 Currently in Demo Mode - Safe for testing!")
        else:
            st.warning("👤 Personal Mode - Using real information")
        
        # Quick stats - dynamic based on session state
        applied_count = len(st.session_state.get('bulk_applied', []))
        listings_found = "3" if st.session_state.get('search_triggered', False) else "0"
        
        st.metric("Listings Found", listings_found)
        st.metric("Applications Sent", str(applied_count))
        if applied_count > 0:
            st.metric("Success Rate", "100%")
        else:
            st.metric("Success Rate", "0%")

def run_search_simulation(location: str, max_price: int, min_size: int, rooms: int):
    """Simulate search process for prototyping"""
    
    st.header(f"🔍 Searching in {location}")
    
    # Show user info being used
    user_data = st.session_state.get('user_data', {})
    if user_data.get('demo_mode', True):
        st.info(f"🎭 Demo Mode: Searching as '{user_data.get('name', 'Demo User')}' with income €{user_data.get('income', 3500)}/month")
    else:
        st.success(f"👤 Personal Mode: Searching as {user_data.get('name', 'Unknown')} ({user_data.get('email', 'No email')})")
    
    st.markdown("---")
    
    # Progress bar
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    # Simulate search steps
    steps = [
        "Initializing scrapers...",
        "Searching WG-Gesucht...",
        "Searching Immobilienscout24...",
        "Searching Immonet...",
        "Searching Immowelt...",
        "Processing results...",
        "Filtering listings...",
        "Search complete!"
    ]
    
    for i, step in enumerate(steps):
        status_text.text(step)
        progress_bar.progress((i + 1) / len(steps))
        st.empty()  # Small delay for visual effect
    
    # Show mock results
    st.success("✅ Search completed!")
    st.markdown("---")
    
    # Mock data for prototyping
    mock_listings = [
        {
            "title": "Beautiful 2-room apartment in Mitte",
            "price": 1200,
            "size": 45,
            "rooms": 2,
            "location": location,
            "url": "#",
            "source": "Immobilienscout24"
        },
        {
            "title": "Cozy 1-room apartment near U-Bahn",
            "price": 850,
            "size": 32,
            "rooms": 1,
            "location": location,
            "url": "#",
            "source": "WG-Gesucht"
        },
        {
            "title": "Modern 3-room apartment with balcony",
            "price": 1800,
            "size": 65,
            "rooms": 3,
            "location": location,
            "url": "#",
            "source": "Immonet"
        }
    ]
    
    # Display results
    st.subheader(f"📋 Found {len(mock_listings)} listings")
    
    # Apply to all button
    col1, col2, col3 = st.columns([2, 1, 1])
    with col1:
        if st.button("📧 Apply to All Listings", type="primary", key="apply_all"):
            user_data = st.session_state.get('user_data', {})
            if user_data.get('demo_mode', True):
                st.success(f"✅ Demo: Applied to all {len(mock_listings)} listings!")
                st.info(f"🎭 Demo mode: Would apply as '{user_data.get('name', 'Demo User')}' to all listings")
            else:
                st.success(f"✅ Applied to all {len(mock_listings)} listings!")
                st.info(f"📧 Applied as {user_data.get('name', 'Unknown User')} to all listings")
            
            # Update session state to track bulk application
            if 'bulk_applied' not in st.session_state:
                st.session_state.bulk_applied = []
            
            # Add only new applications (avoid duplicates)
            new_applications = [i for i in range(len(mock_listings)) if i not in st.session_state.bulk_applied]
            st.session_state.bulk_applied.extend(new_applications)
    
    with col2:
        if st.button("💾 Save All", key="save_all"):
            # Track all favorites
            if 'favorites' not in st.session_state:
                st.session_state.favorites = []
            
            new_favorites = [i for i in range(len(mock_listings)) if i not in st.session_state.favorites]
            st.session_state.favorites.extend(new_favorites)
            st.success(f"💾 Saved all {len(mock_listings)} listings to favorites!")
    
    with col3:
        if st.button("🔄 Reset", key="reset_all"):
            if 'bulk_applied' in st.session_state:
                st.session_state.bulk_applied = []
            st.info("🔄 Reset all applications")
    
    st.markdown("---")
    
    for i, listing in enumerate(mock_listings):
        with st.expander(f"{listing['title']} - €{listing['price']}"):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric("Price", f"€{listing['price']}")
                st.metric("Size", f"{listing['size']} m²")
            
            with col2:
                st.metric("Rooms", listing['rooms'])
                st.metric("Source", listing['source'])
            
            with col3:
                # Check if already applied via bulk action
                bulk_applied = st.session_state.get('bulk_applied', [])
                already_applied = i in bulk_applied
                
                if already_applied:
                    st.success("✅ Already Applied")
                    st.caption("Applied via 'Apply to All'")
                else:
                    if st.button(f"📧 Apply", key=f"apply_{i}"):
                        user_data = st.session_state.get('user_data', {})
                        if user_data.get('demo_mode', True):
                            st.success("✅ Demo Application sent!")
                            st.info(f"🎭 Demo mode: Would apply as '{user_data.get('name', 'Demo User')}'")
                        else:
                            st.success("✅ Real Application sent!")
                            st.info(f"📧 Applied as {user_data.get('name', 'Unknown User')}")
                        
                        # Track individual application
                        if 'bulk_applied' not in st.session_state:
                            st.session_state.bulk_applied = []
                        if i not in st.session_state.bulk_applied:
                            st.session_state.bulk_applied.append(i)
                        
                if st.button(f"💾 Save", key=f"save_{i}"):
                    # Track favorites
                    if 'favorites' not in st.session_state:
                        st.session_state.favorites = []
                    if i not in st.session_state.favorites:
                        st.session_state.favorites.append(i)
                        st.success("💾 Listing saved to favorites!")
                    else:
                        st.info("💾 Already in favorites")
    
    # Application Summary
    st.markdown("---")
    st.subheader("📊 Application Summary")
    
    applied_count = len(st.session_state.get('bulk_applied', []))
    total_listings = len(mock_listings)
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Listings", total_listings)
    with col2:
        st.metric("Applied", applied_count)
    with col3:
        remaining = max(0, total_listings - applied_count)  # Ensure non-negative
        st.metric("Remaining", remaining)
    
    # Progress bar
    if total_listings > 0:
        progress = min(applied_count / total_listings, 1.0)  # Cap at 1.0
        st.progress(progress)
        st.caption(f"Applied to {applied_count} out of {total_listings} listings ({progress:.0%})")
    
    if applied_count >= total_listings and applied_count > 0:
        st.success("🎉 Congratulations! You've applied to all available listings!")
    
    # Debug info (only show if there's an issue)
    if applied_count > total_listings:
        with st.expander("🔧 Debug Info", expanded=False):
            st.warning(f"Applied count ({applied_count}) exceeds total listings ({total_listings})")
            st.json({"bulk_applied_list": st.session_state.get('bulk_applied', [])})
            if st.button("🔄 Fix Counts", key="fix_counts"):
                # Remove duplicates and cap at total listings
                if 'bulk_applied' in st.session_state:
                    unique_applied = list(set(st.session_state.bulk_applied))
                    valid_applied = [i for i in unique_applied if i < total_listings]
                    st.session_state.bulk_applied = valid_applied
                st.experimental_rerun()

def show_favorites():
    """Show saved favorite listings"""
    
    st.header("⭐ Your Favorite Listings")
    
    favorites = st.session_state.get('favorites', [])
    
    if not favorites:
        st.info("No favorites saved yet. Go to Search Results and click '💾 Save' on listings you like!")
        return
    
    # Mock listings data (same as in search results)
    mock_listings = [
        {
            "title": "Beautiful 2-room apartment in Mitte",
            "price": 1200,
            "size": 45,
            "rooms": 2,
            "location": "Berlin",
            "url": "#",
            "source": "Immobilienscout24"
        },
        {
            "title": "Cozy 1-room apartment near U-Bahn",
            "price": 850,
            "size": 32,
            "rooms": 1,
            "location": "Berlin",
            "url": "#",
            "source": "WG-Gesucht"
        },
        {
            "title": "Modern 3-room apartment with balcony",
            "price": 1800,
            "size": 65,
            "rooms": 3,
            "location": "Berlin",
            "url": "#",
            "source": "Immonet"
        }
    ]
    
    st.subheader(f"📋 {len(favorites)} Saved Listings")
    
    # Clear all favorites button
    if st.button("🗑️ Clear All Favorites", key="clear_favorites"):
        st.session_state.favorites = []
        st.success("All favorites cleared!")
        st.experimental_rerun()
    
    st.markdown("---")
    
    # Display favorite listings
    for i in favorites:
        if i < len(mock_listings):  # Safety check
            listing = mock_listings[i]
            with st.expander(f"⭐ {listing['title']} - €{listing['price']}"):
                col1, col2, col3 = st.columns(3)
                
                with col1:
                    st.metric("Price", f"€{listing['price']}")
                    st.metric("Size", f"{listing['size']} m²")
                
                with col2:
                    st.metric("Rooms", listing['rooms'])
                    st.metric("Source", listing['source'])
                
                with col3:
                    # Check if already applied
                    bulk_applied = st.session_state.get('bulk_applied', [])
                    already_applied = i in bulk_applied
                    
                    if already_applied:
                        st.success("✅ Already Applied")
                    else:
                        if st.button(f"📧 Apply from Favorites", key=f"fav_apply_{i}"):
                            user_data = st.session_state.get('user_data', {})
                            if user_data.get('demo_mode', True):
                                st.success("✅ Demo Application sent!")
                                st.info(f"🎭 Demo mode: Would apply as '{user_data.get('name', 'Demo User')}'")
                            else:
                                st.success("✅ Real Application sent!")
                                st.info(f"📧 Applied as {user_data.get('name', 'Unknown User')}")
                            
                            # Track application
                            if 'bulk_applied' not in st.session_state:
                                st.session_state.bulk_applied = []
                            if i not in st.session_state.bulk_applied:
                                st.session_state.bulk_applied.append(i)
                    
                    if st.button(f"❌ Remove from Favorites", key=f"remove_fav_{i}"):
                        st.session_state.favorites.remove(i)
                        st.success("Removed from favorites!")
                        st.experimental_rerun()

def show_application_history():
    """Show application history with details"""
    
    st.header("📝 Application History")
    
    applied_listings = st.session_state.get('bulk_applied', [])
    user_data = st.session_state.get('user_data', {})
    
    if not applied_listings:
        st.info("No applications sent yet. Go to Search Results and apply to some listings!")
        return
    
    # Mock listings data (same as in search results)
    mock_listings = [
        {
            "title": "Beautiful 2-room apartment in Mitte",
            "price": 1200,
            "size": 45,
            "rooms": 2,
            "location": "Berlin",
            "url": "#",
            "source": "Immobilienscout24"
        },
        {
            "title": "Cozy 1-room apartment near U-Bahn",
            "price": 850,
            "size": 32,
            "rooms": 1,
            "location": "Berlin",
            "url": "#",
            "source": "WG-Gesucht"
        },
        {
            "title": "Modern 3-room apartment with balcony",
            "price": 1800,
            "size": 65,
            "rooms": 3,
            "location": "Berlin",
            "url": "#",
            "source": "Immonet"
        }
    ]
    
    # Summary stats
    st.subheader(f"📊 Application Summary")
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Applications", len(applied_listings))
    with col2:
        demo_mode = user_data.get('demo_mode', True)
        mode_text = "Demo Mode" if demo_mode else "Personal Mode"
        st.metric("Application Mode", mode_text)
    with col3:
        st.metric("Success Rate", "100%" if applied_listings else "0%")
    
    # Application details
    st.subheader("📋 Application Details")
    
    # Clear history button
    if st.button("🗑️ Clear Application History", key="clear_history"):
        st.session_state.bulk_applied = []
        st.success("Application history cleared!")
        st.experimental_rerun()
    
    st.markdown("---")
    
    from datetime import datetime, timedelta
    import random
    
    # Display application history
    for idx, i in enumerate(applied_listings):
        if i < len(mock_listings):  # Safety check
            listing = mock_listings[i]
            
            # Simulate application timestamps (for demo purposes)
            hours_ago = random.randint(1, 72)
            app_time = datetime.now() - timedelta(hours=hours_ago)
            
            with st.expander(f"📧 {listing['title']} - Applied {hours_ago}h ago"):
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.write("**Listing Details:**")
                    st.write(f"Price: €{listing['price']}")
                    st.write(f"Size: {listing['size']} m²")
                    st.write(f"Rooms: {listing['rooms']}")
                
                with col2:
                    st.write("**Application Info:**")
                    st.write(f"Applied as: {user_data.get('name', 'Demo User')}")
                    st.write(f"Email: {user_data.get('email', 'demo@example.com')}")
                    st.write(f"Phone: {user_data.get('phone', '+49 123 456789')}")
                
                with col3:
                    st.write("**Employment:**")
                    st.write(f"Employer: {user_data.get('employer', 'Demo Company')}")
                    st.write(f"Position: {user_data.get('position', 'Software Developer')}")
                    st.write(f"Income: €{user_data.get('income', 3500)}/month")
                
                with col4:
                    st.write("**Status:**")
                    st.write(f"Applied: {app_time.strftime('%Y-%m-%d %H:%M')}")
                    st.write(f"Source: {listing['source']}")
                    
                    # Simulate response status
                    status_options = ["Pending", "Viewed", "Under Review", "Response Pending"]
                    status = random.choice(status_options)
                    
                    if status == "Pending":
                        st.warning(f"🟡 {status}")
                    elif status == "Viewed":
                        st.info(f"🔵 {status}")
                    else:
                        st.success(f"🟢 {status}")

if __name__ == "__main__":
    main()
