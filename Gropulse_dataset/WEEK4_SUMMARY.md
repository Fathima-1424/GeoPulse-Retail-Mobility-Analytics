# WEEK 4 – GEO PULSE: HYPER-LOCAL RETAIL MOBILITY ANALYTICS

## 1. Project Overview

GeoPulse is a retail mobility analytics project that focuses on analysing GPS-based device movement patterns and location activity. The project aims to understand how devices move across different observed locations and generate useful insights for retail location analysis.

During Week 4, the main focus was on developing device mobility analytics, location-level activity analysis, retail mobility insights, and business documentation using Python, SQL, dbt, and Snowflake.

## 2. Objectives

The primary objectives of Week 4 were:

- To analyse device mobility patterns using GPS data.
- To identify single-location and multi-location devices.
- To calculate device activity duration.
- To analyse location-wise device activity.
- To identify locations with higher GPS activity.
- To develop analytical models using dbt and SQL.
- To prepare business insights to support retail location analysis.

## 3. Dataset Description

The project uses a GPS mobility dataset containing device location observations.

**Dataset details:**

- Total GPS records: 100,000
- Total unique devices: 1,000
- File format: CSV

**Important dataset columns:**

| Column | Description |
|---|---|
| DeviceID | Unique device identifier |
| Latitude | Geographic latitude |
| Longitude | Geographic longitude |
| Timestamp | Date and time of GPS observation |

The dataset was used to analyse device activity, observed locations, and movement patterns.

## 4. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | GPS data processing and hotspot analysis |
| SQL | Data querying and analytical calculations |
| dbt | Data transformation and model development |
| Snowflake | Data storage and query execution |
| Git | Version control |
| GitHub | Project collaboration and code management |

## 5. Work Completed During Week 4

### 5.1 Device Mobility Summary

Developed the `mart_device_mobility_summary.sql` model to analyse device-level mobility information.

The model includes:

- Device identification.
- Total GPS ping calculation.
- First observed timestamp.
- Last observed timestamp.
- Number of distinct observed locations.
- Device activity duration in minutes.
- Classification of devices into single-location and multi-location categories.

**Key output columns:**

- `device_id`
- `total_gps_pings`
- `first_seen_timestamp`
- `last_seen_timestamp`
- `distinct_observed_locations`
- `active_duration_minutes`
- `mobility_category`

This model provides a structured overview of individual device mobility patterns.

### 5.2 Location Mobility Overview

Developed the `mart_location_mobility_overview.sql` model to analyse GPS activity across different observed locations.

The model includes:

- Location-wise unique device counts.
- Total GPS pings for each location.
- Average GPS pings per device.
- Grouping and aggregation of location-level information.

**Key output columns:**

- `observed_location`
- `unique_devices`
- `total_gps_pings`
- `avg_pings_per_device`

This model helps compare activity levels across different observed locations.

### 5.3 Retail Mobility Insights

Developed the `mart_retail_mobility_insights.sql` model to generate aggregated mobility insights.

The model analyses:

- Device distribution by mobility category.
- Total GPS activity by category.
- Average device activity duration.
- Average number of observed locations.

This model combines device-level mobility information into a summarized format for further business analysis.

### 5.4 GPS Hotspot Analysis

Worked on the Python script `gps_hotspot_analysis.py` for analysing GPS activity concentrations.

The analysis focuses on:

- Examining GPS location observations.
- Identifying areas with higher GPS activity.
- Understanding location-based activity patterns.
- Preparing information that can support retail location analysis.

The script requires final execution and validation before its results can be considered complete.

### 5.5 Business Insights Documentation

Created the `INSIGHTS.md` documentation file to record the business applications of the mobility analysis.

The documentation covers:

1. Single-location and multi-location device distribution.
2. Average device activity duration.
3. GPS ping distribution.
4. Observed location diversity.
5. Identification of locations with higher observed device activity.
6. Analysis of potential device overlap between locations.
7. The use of mobility insights to support retail store placement decisions.

This documentation explains how the analytical outputs can support future retail business decisions.

### 5.6 dbt Model Development

Created and updated the following dbt analytical models:

- `mart_device_mobility_summary.sql`
- `mart_location_mobility_overview.sql`
- `mart_retail_mobility_insights.sql`

Also updated the `schema.yml` file to define model descriptions and column-level tests.

The models use dbt references to connect with existing intermediate models and organise the transformation workflow.

### 5.7 GitHub Version Control

Updated the project repository with the developed SQL models and business insights documentation.

**Repository:**  
https://github.com/Fathima-1424/GeoPulse-Retail-Mobility-Analytics

**Working branch:**  
`Fathima-geopulse-analytics`

The following changes were committed and pushed:

| Commit ID | Commit Message |
|---|---|
| `9a6e1d8` | Add retail mobility analytics models |
| `bc315d4` | Add retail mobility business insights |

The changes were pushed to the project repository for version control and collaboration.

## 6. SQL Concepts Applied

The following SQL concepts were used in the analytical models:

- **SELECT:** To retrieve required columns.
- **COUNT(DISTINCT):** To calculate the number of unique devices.
- **SUM:** To calculate total GPS activity.
- **AVG:** To calculate average values.
- **ROUND:** To format numerical results.
- **GROUP BY:** To aggregate information by location and mobility category.
- **CASE WHEN:** To classify devices based on observed locations.
- **DATEDIFF:** To calculate the duration between timestamps.
- **dbt ref():** To reference existing dbt models.

## 7. Business Applications

The developed analytical models can support retail mobility analysis in several ways:

1. Identify locations with higher observed device activity.
2. Understand device movement across multiple locations.
3. Analyse potential overlap between retail locations.
4. Compare location-level GPS activity.
5. Support future retail store placement decisions.
6. Provide structured analytical data for dashboard development.

These insights can support business analysis, although GPS device observations alone do not confirm actual customer visits or purchasing behaviour.

## 8. GitHub Project Updates

The following project updates were committed:

**Commit 1 – Retail Mobility Analytics Models**

- Added device mobility summary model.
- Added location mobility overview model.
- Added retail mobility insights model.
- Added dbt schema definitions.

**Commit 2 – Retail Mobility Business Insights**

- Added business insights documentation.
- Documented the main mobility analysis areas.
- Included potential business applications and recommendations.

## 9. Pending Validation and Improvements

The following activities require further verification:

1. Resolve the remaining dbt schema test errors related to incorrect column references.
2. Verify that all three analytical models execute successfully.
3. Run dbt tests and confirm the final test results.
4. Verify that the location mobility model references the correct source columns.
5. Execute and validate the GPS hotspot analysis script.
6. Review the final Git status and commit the remaining required project files.
7. Continue with dashboard integration and final output validation.

## 10. Week 4 Outcome

During Week 4, three retail mobility analytical models were developed using SQL and dbt. These models focus on device-level mobility, location-level activity, and aggregated retail mobility insights.

Python-based GPS hotspot analysis was also developed, and business insights were documented to explain the potential applications of the analytical results.

The completed work provides a foundation for understanding GPS-based device mobility patterns and supports further development of the GeoPulse retail mobility analytics project.

## 11. Conclusion

Week 4 focused on transforming GPS mobility data into structured analytical information. Device mobility classification, location activity aggregation, and retail mobility insights were organised into separate dbt models.

