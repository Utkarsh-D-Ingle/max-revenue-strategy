# 📊 Airbnb Data Analysis: Revenue & Pricing Insights

An end-to-end data analysis project using **SQL, Python, Pandas, Matplotlib, and Excel** to analyze Airbnb revenue, pricing, sales, property characteristics, and location-based trends.

The project combines technical data analysis with business-oriented reporting through an interactive Excel dashboard.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458)
![SQL](https://img.shields.io/badge/SQL-Data_Querying-003B57)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-red)
![Excel](https://img.shields.io/badge/Excel-Interactive_Dashboard-217346)

---

## 📌 Project Snapshot

- **Dataset:** Airbnb listings dataset (~10,000+ records)
- **Tools Used:** SQL, Python (Pandas), Matplotlib, Excel
- **SQL:** Data querying, aggregation, filtering, and KPI analysis
- **Python/Pandas:** Data cleaning, transformation, and analysis
- **Matplotlib:** Analytical visualization and trend exploration
- **Excel:** Interactive dashboard and KPI reporting
- **Skills Demonstrated:** Data Cleaning, SQL Analysis, Exploratory Data Analysis, KPI Reporting, Data Visualization, Dashboard Development
- **Objective:** Analyze factors affecting Airbnb revenue and identify key pricing, sales, and demand trends

---

## 🎯 Problem Statement

Many Airbnb hosts focus primarily on increasing bookings.

However, revenue can also be influenced by factors such as:

- Location
- Property type
- Room type
- Number of bedrooms
- Property capacity
- Customer experience
- Response time

This project analyzes these factors to identify patterns in revenue and sales and provide insights that can support better pricing and listing strategies.

---

## Key KPIs Analyzed

- Average Revenue per Listing  
- Booking Volume (Sales)  
- Revenue by Location  
- Revenue by Room Type  
- Impact of Customer Ratings on Revenue  

---

## Key Insights

### 1. Capacity vs Revenue
- Larger properties generate **significantly higher revenue** despite similar or slightly lower booking volume  
- Increasing property capacity leads to better pricing opportunities  

---

### 2. Room Type Impact
- Entire homes/apartments generate up to **4x more revenue** than private rooms  
- Property type is a major driver of earnings  

---

### 3. Location-Based Trends
- North America generates the **highest revenue**, despite fewer bookings compared to Europe  
- Cities like **Sydney and Amsterdam** show the highest average revenue  

---

### 4. Customer Experience Impact
- Listings with “Guest Favourite” status earn **~22% higher revenue**  
- Faster response times lead to **~18% increase in revenue**  

---

## SQL Analysis

The following SQL queries were used to extract key insights from the dataset.  
They demonstrate the use of **aggregations, grouping, filtering, and conditional logic** to analyze business KPIs.

---

### 1. Capacity Analysis (Bedrooms)

```sql
-- Analyze impact of number of bedrooms on revenue and bookings
SELECT 
    bedrooms, 
    AVG(revenue) AS avg_revenue, 
    AVG(sales) AS avg_sales
FROM airbnb
GROUP BY bedrooms
HAVING COUNT(*) > 50 AND bedrooms <= 6
ORDER BY bedrooms;
```

### 2. 2. Capacity Analysis (Accommodates)

```sql
-- Analyze how property capacity affects revenue and booking volume
SELECT 
    accommodates, 
    AVG(revenue) AS avg_revenue, 
    AVG(sales) AS avg_sales
FROM airbnb
GROUP BY accommodates
HAVING COUNT(*) > 50 AND accommodates <= 10
ORDER BY accommodates;
```

### 3. Revenue by Room Type

```sql
-- Compare average revenue across different room types
SELECT 
    room_type, 
    AVG(revenue) AS avg_revenue
FROM airbnb
GROUP BY room_type
ORDER BY room_type;
```

### 4. Revenue by Area

```sql
-- Identify high-revenue geographical regions
SELECT 
    area, 
    AVG(revenue) AS avg_revenue, 
    AVG(sales) AS avg_sales
FROM airbnb
GROUP BY area
ORDER BY avg_revenue DESC;
```

### 5. Top Cities by Revenue

```sql
-- Top 10 cities with highest average revenue
SELECT 
    city, 
    AVG(revenue) AS avg_revenue
FROM airbnb
GROUP BY city
ORDER BY avg_revenue DESC
LIMIT 10;
```

### 6. Impact of Guest Favourite Status

```sql
-- Compare revenue between guest favourite and standard listings
SELECT 
    CASE 
        WHEN guest_favourite = 1 THEN 'Guest Favourite' 
        ELSE 'Standard Listing' 
    END AS status, 
    AVG(revenue) AS avg_revenue
FROM airbnb
GROUP BY guest_favourite
ORDER BY avg_revenue ASC;
```
### 7. Impact of Response Time

```sql
-- Analyze how response speed affects revenue
SELECT 
    CASE 
        WHEN reply_time = 1.0 THEN 'Fast Reply' 
        ELSE 'Slow Reply' 
    END AS response_speed, 
    AVG(revenue) AS avg_revenue
FROM airbnb
GROUP BY reply_time
ORDER BY avg_revenue ASC;
```

---

# Python & Pandas Analysis

Python was used as the primary analytical environment for preparing and exploring the dataset.

## Data Cleaning

Using Pandas, the dataset was prepared by:
 * Handling missing values
 * Removing duplicates
 * Managing inconsistent data
 * Preparing fields for analysis
 
## Data Analysis

Python was then used to:
 * Calculate KPIs
 * Explore relationships between variables
 * Analyze revenue patterns
 * Compare different property characteristics
 * Investigate location-based trends

# 📊 Interactive Excel Dashboard

To complement the Python and Matplotlib analysis, an interactive Excel dashboard was created as a business-facing reporting layer.
Rather than simply recreating the Python charts, the dashboard focuses on allowing users to interactively explore the analyzed data through KPIs, filters, and business-oriented visualizations.

## Dashboard Features

### KPI Cards
Provides an at-a-glance view of:
 * Total Sales
 * Total Revenue
 * Average Sale
 * Average Price
### Interactive Filters
Users can filter the dashboard by:
 * City
 * Area
 * Room Type
### Dashboard Visualizations
The dashboard includes:
 * Revenue by City
 * Sales by City
 * Revenue by Room Type
 * Revenue by Bedroom Count
 * Revenue by Bathroom Count
 * Regional Revenue Distribution
 
## Dashboard Purpose

The Excel dashboard is designed for interactive KPI monitoring and business reporting.
While Python and Matplotlib were used for analytical exploration and visualization, Excel serves as an accessible reporting interface—allowing business stakeholders to filter data and evaluate revenue and sales patterns without needing to query the underlying dataset directly.

# 📊 Outcome

The analysis identified key factors associated with **20–30% differences in revenue** and demonstrated an end-to-end approach to data analysis.
The project demonstrates the ability to:
 * Clean and prepare a large dataset
 * Write SQL queries for business analysis
 * Perform exploratory analysis using Python and Pandas
 * Create analytical visualizations with Matplotlib
 * Calculate and communicate business KPIs
 * Build an interactive Excel dashboard
 * Translate analytical findings into business-oriented reporting

 
