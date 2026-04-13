"""
Max-Revenue-Strategy: Airbnb Data Analysis
------------------------------------------
This script analyzes Airbnb listing data to uncover actionable insights for maximizing revenue.
By combining Pandas for data manipulation, SQLite for structured data extraction, and 
Matplotlib for data visualization, we explore 4 key pillars of revenue optimization:
1. Property Capacity (Bedrooms & Accommodates)
2. Listing Setup (Room Types)
3. Geographical Targeting (Continents & Cities)
4. Customer Service (Guest Favourite Status & Reply Speeds)
"""

import os
import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

# ==========================================
# 1. DATA PREPARATION
# ==========================================

def load_and_prepare_data(file_path: str) -> pd.DataFrame:
    """Loads the Airbnb dataset and engineers the core business metric: Revenue."""
    try:
        df = pd.read_csv(file_path)
        df['revenue'] = df['price'] * df['sales']
        print(f"Successfully loaded {len(df)} listings and calculated revenue metrics.")
        return df
    except FileNotFoundError:
        print(f"Error: The file '{file_path}' was not found. Please check the path.")
        return None

# ==========================================
# 2. DATA EXTRACTION (SQL)
# ==========================================

def extract_insights(df: pd.DataFrame) -> dict:
    """Executes SQL queries to extract KPIs across all four business pillars."""
    conn = sqlite3.connect(':memory:')
    df.to_sql('airbnb', conn, index=False)
    
    queries = {
        # Pillar 1: Capacity
        'bedrooms': "SELECT bedrooms, AVG(revenue) as avg_rev, AVG(sales) as avg_sales FROM airbnb GROUP BY bedrooms HAVING COUNT(*) > 50 AND bedrooms <= 6 ORDER BY bedrooms",
        'accommodates': "SELECT accommodates, AVG(revenue) as avg_rev, AVG(sales) as avg_sales FROM airbnb GROUP BY accommodates HAVING COUNT(*) > 50 AND accommodates <= 10 ORDER BY accommodates",
        
        # Pillar 2: Room Type
        'room_type': "SELECT room_type, AVG(revenue) as avg_rev FROM airbnb GROUP BY room_type ORDER BY room_type",
        
        # Pillar 3: Geography
        'area': "SELECT area, AVG(revenue) as avg_rev, AVG(sales) as avg_sales FROM airbnb GROUP BY area ORDER BY avg_rev DESC",
        'city': "SELECT city, AVG(revenue) as avg_rev FROM airbnb GROUP BY city ORDER BY avg_rev DESC LIMIT 10",
        
        # Pillar 4: Customer Service
        'guest_fav': "SELECT CASE WHEN guest_favourite = 1 THEN 'Guest Favourite' ELSE 'Standard Listing' END as status, AVG(revenue) as avg_rev FROM airbnb GROUP BY guest_favourite ORDER BY avg_rev ASC",
        'reply_time': "SELECT CASE WHEN reply_time = 1.0 THEN 'Fast Reply (1.0)' ELSE 'Slow Reply (0.0)' END as status, AVG(revenue) as avg_rev FROM airbnb GROUP BY reply_time ORDER BY avg_rev ASC"
    }
    
    # Store results in a dictionary of DataFrames
    results = {name: pd.read_sql_query(query, conn) for name, query in queries.items()}
    conn.close()
    return results

# ==========================================
# 3. VISUALIZATION MODULES
# ==========================================

def plot_dual_axis(data: pd.DataFrame, x_col: str, title: str, filename: str, bar_color: str, line_color: str):
    """Helper function to plot Revenue (Bar) vs Sales Volume (Line)."""
    fig, ax1 = plt.subplots(figsize=(8, 5))
    ax2 = ax1.twinx()
    
    # Revenue Bar Chart
    bars = ax1.bar(data[x_col].astype(str), data['avg_rev'], color=bar_color, alpha=0.7, width=0.5)
    ax1.set_ylabel('Average Revenue ($)', color=bar_color, fontsize=12, fontweight='bold')
    
    # Sales Line Chart
    ax2.plot(data[x_col].astype(str), data['avg_sales'], color=line_color, marker='o', linewidth=3, markersize=8)
    ax2.set_ylabel('Average Sales Volume (Bookings)', color=line_color, fontsize=12, fontweight='bold')
    
    plt.title(title, fontsize=14, fontweight='bold')
    fig.tight_layout()
    plt.savefig(os.path.join('visualizations', filename))
    plt.close()

def plot_room_type(df: pd.DataFrame):
    """Visualizes Pillar 2: The massive premium of Room Types 3 & 4."""
    plt.figure(figsize=(8, 6))
    colors = ['lightgray', 'silver', 'seagreen', 'mediumseagreen']
    bars = plt.bar(df['room_type'].astype(str), df['avg_rev'], color=colors, edgecolor='black', width=0.6)
    
    plt.ylabel('Average Revenue ($)', fontsize=12, fontweight='bold')
    plt.title('Average Revenue by Room Type\n(Highlighting Suite/Entire Property Premium)', fontsize=14, fontweight='bold')
    
    # Annotations
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 800, f'${yval:,.0f}', ha='center', va='bottom', fontweight='bold')
        
    # Baseline comparison
    room_1_avg = df[df['room_type'] == 1]['avg_rev'].values[0]
    plt.axhline(y=room_1_avg, color='red', linestyle='--', alpha=0.6)
    
    plt.tight_layout()
    plt.savefig(os.path.join('visualizations', 'room_type_insight.png'))
    plt.close()

def plot_top_cities(df: pd.DataFrame):
    """Visualizes Pillar 3: Top Revenue generating cities."""
    plt.figure(figsize=(10, 6))
    colors = ['gold', 'orange'] + ['lightgray'] * (len(df) - 2)
    bars = plt.bar(df['city'], df['avg_rev'], color=colors, edgecolor='black')
    
    plt.ylabel('Average Revenue ($)', fontsize=12, fontweight='bold')
    plt.title('Top Cities by Average Revenue\n(Highlighting Premium Markets: Sydney & Amsterdam)', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45, ha='right')
    
    for bar in bars:
        yval = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2, yval + 1000, f'${yval:,.0f}', ha='center', va='bottom', fontsize=10)
        
    plt.tight_layout()
    plt.savefig(os.path.join('visualizations', 'top_cities_insight.png'))
    plt.close()

def plot_customer_service(df: pd.DataFrame, title: str, filename: str, palette: list):
    """Visualizes Pillar 4: The % growth gained from excellent customer service."""
    fig, ax = plt.subplots(figsize=(7, 6))
    bars = ax.bar(df['status'], df['avg_rev'], color=palette, edgecolor='black', width=0.5)
    
    ax.set_ylabel('Average Revenue ($)', fontsize=12, fontweight='bold')
    ax.set_ylim(0, df['avg_rev'].max() * 1.25)
    
    base_val = df['avg_rev'].iloc[0]
    for i, bar in enumerate(bars):
        yval = bar.get_height()
        text = f"${yval:,.0f}"
        if i > 0:
            pct_diff = ((yval - base_val) / base_val) * 100
            text += f"\n(+{pct_diff:.1f}%)"
        ax.text(bar.get_x() + bar.get_width()/2, yval + 1000, text, ha='center', va='bottom', fontweight='bold')
                 
    plt.title(title, fontsize=14, fontweight='bold')
    plt.tight_layout()
    plt.savefig(os.path.join('visualizations', filename))
    plt.close()

# ==========================================
# 4. MAIN EXECUTION PIPELINE
# ==========================================

def main():
    """Orchestrates the data pipeline and generates the full visualization suite."""
    print("Starting Max-Revenue-Strategy Analysis...\n")
    os.makedirs('visualizations', exist_ok=True)
    
    # Load Data
    dataset_path = 'Airbnb_data_cleaned.csv'
    df = load_and_prepare_data(dataset_path)
    
    if df is not None:
        # Extract SQL Insights
        print("Extracting business KPIs via SQL...")
        data_dict = extract_insights(df)
        
        # Generate Visualizations
        print("Generating visual reports...")
        
        # Pillar 1: Capacity
        plot_dual_axis(data_dict['bedrooms'], 'bedrooms', 'Impact of Bedrooms on Revenue vs. Sales', 'capacity_bedrooms.png', 'teal', 'darkorange')
        plot_dual_axis(data_dict['accommodates'], 'accommodates', 'Impact of Capacity on Revenue vs. Sales', 'capacity_accommodates.png', 'teal', 'darkorange')
        
        # Pillar 2: Room Type
        plot_room_type(data_dict['room_type'])
        
        # Pillar 3: Geography
        plot_dual_axis(data_dict['area'], 'area', 'The "North America Premium" (Area vs Revenue)', 'geography_area.png', '#1f77b4', 'darkred')
        plot_top_cities(data_dict['city'])
        
        # Pillar 4: Customer Service
        plot_customer_service(data_dict['guest_fav'], 'Impact of "Guest Favourite" Status', 'service_guest_favourite.png', ['lightcoral', 'firebrick'])
        plot_customer_service(data_dict['reply_time'], 'Impact of Fast Reply Speeds', 'service_reply_time.png', ['lightskyblue', 'royalblue'])
        
        print("\nSUCCESS! All 7 visualizations have been saved to the '/visualizations' directory.")

if __name__ == "__main__":
    main()
